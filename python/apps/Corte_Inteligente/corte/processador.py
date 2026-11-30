# -*- coding: utf-8 -*-
"""
Motor de processamento da aba Corte Inteligente: divide ordens de
fabricacao (pecas compridas) em partes cortaveis, respeitando tamanhos
padrao de barra e evitando cortar em cima de furos.

Sem nenhuma dependencia de PyQt5 diretamente -- so QEventLoop/QTimer pra
dar um respiro visual entre arquivos durante o processamento. Toda a
interacao com a tela acontece por callback (o parametro `visualizador`
precisa expor: atualizar_progresso, atualizar_status, adicionar_log,
mostrar_visualizacao, visualizacao_habilitada, velocidade_visualizacao --
e' exatamente o que corte/aba.py::AbaCorte implementa).
"""
import os
import ezdxf
from PyQt5.QtCore import QEventLoop, QTimer

from nucleo.logging_config import logger
from corte import geometria as geo
from corte import regras as regras_corte
from corte import planejamento
import re


class ProcessadorDXF:
    # Valores de fábrica; o que vale de verdade vem de corte/regras.py (padrão geral + "Edições
    # especiais") e fica em `self.cfg` para cada arquivo.
    TAMANHOS_CORTE = [6000, 5590, 5500]
    MARGEM_FURO    = 30
    PARTE_MINIMA   = 500

    def __init__(self, visualizador, banco_dados):
        self.visualizador = visualizador
        self.banco_dados  = banco_dados
        self.cfg          = regras_corte.Config()
        self._dados_regras = None

    # ── entrada ──────────────────────────────────────────────────────────────

    def processar_pasta(self, caminho_pasta, espessura=None):
        self.ultimo_plano = None     # {'caminho': xlsx, 'resumo': {...}} do aproveitamento, se houve
        try:
            arquivos_dxf = [f for f in os.listdir(caminho_pasta) if f.lower().endswith('.dxf')]
            if not arquivos_dxf:
                raise ValueError("Nenhum arquivo DXF encontrado na pasta")

            total = len(arquivos_dxf)
            proc_id = self.banco_dados.registrar_processamento(caminho_pasta, total)
            self._dados_regras = regras_corte.carregar()   # lê as "Edições especiais" uma vez por processamento

            # Aproveitamento de chapas: lê TODAS as peças antes e planeja os cortes juntas (só p/ chapa em estoque)
            preps = self._planejar_pasta(caminho_pasta, arquivos_dxf, espessura)

            for idx, nome in enumerate(arquivos_dxf, 1):
                self.visualizador.atualizar_progresso(idx, total)
                self.visualizador.atualizar_status(f"Processando {idx}/{total}: {nome}")
                try:
                    prep = preps.get(nome)
                    if isinstance(prep, Exception):
                        raise prep
                    if prep is not None:
                        res = self._concluir(prep)
                    else:
                        res = self._processar_arquivo(os.path.join(caminho_pasta, nome))
                    arq_id = self.banco_dados.registrar_arquivo(
                        proc_id, nome, res['estrategia'], res['eficiencia'], res['perda_mm'])
                    for p in res['partes_geradas']:
                        self.banco_dados.registrar_parte(arq_id, p['nome'], p['comprimento'], p['furos'])
                    for ev in res['eventos']:
                        self.banco_dados.registrar_evento(
                            proc_id, arq_id, nome, ev['tipo'], ev['detalhe'],
                            ev.get('posicao_x'), ev.get('comprimento_mm'))

                    if self.visualizador.visualizacao_habilitada():
                        self.visualizador.mostrar_visualizacao(
                            res['dimensoes_originais'], res['partes'], res['furos'],
                            nome, res['estrategia'], res['eficiencia'], res['perda_mm'])
                        loop = QEventLoop()
                        QTimer.singleShot(self.visualizador.velocidade_visualizacao(), loop.quit)
                        loop.exec_()
                except Exception as e:
                    logger.error(f"Erro ao processar {nome}: {e}")
                    self.visualizador.adicionar_log(f"❌ ERRO: {nome} — {e}")
                    self.banco_dados.registrar_evento(
                        proc_id, None, nome, 'erro', str(e))

            return True
        except Exception as e:
            logger.error(f"Erro no processamento: {e}")
            self.visualizador.adicionar_log(f"❌ ERRO GERAL: {e}")
            return False


    # ── um arquivo ───────────────────────────────────────────────────────────

    def _processar_arquivo(self, caminho):
        return self._concluir(self._preparar(caminho))

    def _preparar(self, caminho):
        """Lê o DXF, gira se estiver na vertical e calcula o corte "de sempre" (sem planejamento global)."""
        nome = os.path.basename(caminho)
        self.cfg = regras_corte.config_para(nome, self._dados_regras)
        cfg = self.cfg
        eventos = []

        doc = ezdxf.readfile(caminho)
        prim = geo.primitivas_do_modelspace(doc.modelspace())
        if not prim:
            raise ValueError("nenhuma linha, arco, círculo ou polilinha encontrada no desenho")

        if cfg.regra_texto:
            msg = f"Regra especial: {cfg.regra_texto}" + (f" — {cfg.obs}" if cfg.obs else "")
            self.visualizador.adicionar_log(f"🧩 {nome}: {msg}")
            eventos.append({'tipo': 'regra_aplicada', 'detalhe': msg, 'posicao_x': None, 'comprimento_mm': None})

        # Peça na vertical (mais alta que comprida): gira 90° para ficar deitada e corta normalmente.
        # A altura já considera os arcos (contra-flecha de viga), não só as pontas das retas.
        xmin, ymin, xmax, ymax = geo.caixa(prim)
        girou = False
        if cfg.girar != "nao" and (ymax - ymin) > (xmax - xmin) + 1e-6:
            horario = cfg.girar == "horario"
            prim = geo.girar_90(prim, sentido_horario=horario)
            xmin, ymin, xmax, ymax = geo.caixa(prim)
            prim = geo.transladar(prim, -xmin, -ymin)      # deitada, com o canto inferior esquerdo na origem
            xmin, ymin, xmax, ymax = 0.0, 0.0, xmax - xmin, ymax - ymin
            girou = True
            sent = "horário" if horario else "anti-horário"
            msg = f"peça estava na vertical — girada 90° ({sent}) antes de cortar"
            self.visualizador.adicionar_log(f"↻ {nome}: {msg}")
            eventos.append({'tipo': 'peca_girada', 'detalhe': msg, 'posicao_x': None, 'comprimento_mm': None})

        x_inicio, x_fim, altura = xmin, xmax, ymax - ymin
        furos = [{'center': (p[1], p[2]), 'radius': p[3]} for p in prim if p[0] == 'C']
        partes, estrategia, eficiencia, perda, evs = self._aplicar_estrategia_corte(x_inicio, x_fim, furos)
        m = re.search(r"-\s*Q(\d+)", nome.upper()) or re.search(r"Q(\d+)", nome.upper())
        return {
            'caminho': caminho, 'nome': nome, 'cfg': cfg, 'prim': prim, 'girou': girou,
            'x_inicio': x_inicio, 'x_fim': x_fim, 'altura': altura, 'furos': furos,
            'partes': partes, 'estrategia': estrategia, 'eficiencia': eficiencia, 'perda': perda,
            'eventos': eventos, 'eventos_corte': evs, 'qtd': int(m.group(1)) if m else 1,
            'cortes_otimizados': None,
        }

    def _concluir(self, prep):
        """Gera as partes. Se o planejamento global definiu outros cortes para esta peça, usa esses."""
        self.cfg = prep['cfg']
        nome, prim, furos = prep['nome'], prep['prim'], prep['furos']
        x_inicio, x_fim, altura = prep['x_inicio'], prep['x_fim'], prep['altura']
        eventos = list(prep['eventos'])
        partes, estrategia = prep['partes'], prep['estrategia']
        cortes = prep.get('cortes_otimizados')
        if cortes is not None:
            pos = [x_inicio] + [x_inicio + c for c in sorted(cortes)] + [x_fim]
            partes = [(pos[i], pos[i + 1]) for i in range(len(pos) - 1)]
            tam = " + ".join(f"{b - a:.0f}" for a, b in partes)
            estrategia = f"{len(partes)} partes [{tam}] mm (aproveitamento de chapas)"
            antes = " + ".join(f"{b - a:.0f}" for a, b in prep['partes'])
            msg = f"corte planejado para aproveitar chapas: {tam} (corte de sempre seria {antes})"
            self.visualizador.adicionar_log(f"♻ {nome}: {msg}")
            eventos.append({'tipo': 'corte_otimizado', 'detalhe': msg, 'posicao_x': None, 'comprimento_mm': None})
        else:
            eventos.extend(prep['eventos_corte'])

        partes_geradas = self._gerar_arquivos_partes(prep['caminho'], partes, prim, furos, x_inicio, x_fim)
        return {
            'dimensoes_originais': (x_fim - x_inicio, altura),
            'partes':        partes,
            'furos':         furos,
            'estrategia':    estrategia,
            'eficiencia':    prep['eficiencia'],
            'perda_mm':      prep['perda'],
            'partes_geradas': partes_geradas,
            'eventos':       eventos,
            'girou':         prep['girou'],
        }

    # ── aproveitamento de chapas (planejamento global) ──────────────────────

    @staticmethod
    def _num(x):
        return f"{x:g}".replace(".", ",")

    def _planejar_pasta(self, caminho_pasta, arquivos, espessura=None):
        """Lê todos os DXFs, planeja os cortes juntos e devolve {nome: prep | Exception}. Devolve {} (nada a
        planejar) se o aproveitamento estiver desligado ou a espessura não for de chapa em estoque."""
        ap = regras_corte.aproveitamento(self._dados_regras)
        if not ap['aproveitar']:
            return {}
        esp = espessura if espessura else regras_corte.detectar_espessura(caminho_pasta)
        if esp is None:
            self.visualizador.adicionar_log(
                "ℹ Aproveitamento de chapas: não achei a espessura no nome da pasta — informe em "
                "'Espessura (mm)'. Cortando peça a peça, como sempre.")
            return {}
        if esp < ap['esp_min'] - 1e-9:
            self.visualizador.adicionar_log(
                f"ℹ Espessura {self._num(esp)} mm: chapa sob demanda (estoque só a partir de "
                f"{self._num(ap['esp_min'])} mm) — sem aproveitamento de chapas.")
            return {}

        S = ap['comp_chapa']
        self.visualizador.adicionar_log(
            f"♻ Aproveitamento de chapas: espessura {self._num(esp)} mm, chapa de {S:.0f} mm — lendo as {len(arquivos)} peças…")
        preps = {}
        for nome in arquivos:
            try:
                preps[nome] = self._preparar(os.path.join(caminho_pasta, nome))
            except Exception as e:
                preps[nome] = e

        pecas, inteiras, mapa = [], [], {}
        for nome, prep in preps.items():
            if isinstance(prep, Exception):
                continue
            comp = prep['x_fim'] - prep['x_inicio']
            cfg = prep['cfg']
            rel = lambda f: (f['center'][0] - prep['x_inicio'], max(cfg.folga_furo, f['radius'] + 5))
            if comp <= S + 1e-6:
                if ap['usar_inteiras']:
                    inteiras.append((os.path.splitext(nome)[0], comp, prep['qtd']))
                continue
            otimizavel = cfg.acao == "normal" and not cfg.tamanhos_proprios
            pc = planejamento.PecaPlano(
                nome=os.path.splitext(nome)[0], qtd=prep['qtd'], comprimento=comp,
                furos=[rel(f) for f in prep['furos']], parte_minima=cfg.parte_minima,
                cortes_padrao=[b - prep['x_inicio'] for a, b in prep['partes'][:-1]], otimizavel=otimizavel)
            mapa[nome] = (pc, prep)
            pecas.append(pc)
        if not pecas:
            self.visualizador.adicionar_log("ℹ Nenhuma peça maior que a chapa — nada a planejar.")
            return preps

        res = planejamento.planejar(pecas, S, gap=ap['folga_partes'], permitir_extra=ap['emenda_extra'],
                                    inteiras=inteiras)
        for nome, (pc, prep) in mapa.items():
            if pc.otimizavel and sorted(pc.cortes) != sorted(pc.cortes_padrao):
                prep['cortes_otimizados'] = list(pc.cortes)
        o, p = res['otimizado'], res['padrao']
        emendas0 = sum(len(pc.cortes_padrao) * pc.qtd for pc in pecas)
        emendas1 = sum(len(pc.cortes) * pc.qtd for pc in pecas)
        self.visualizador.adicionar_log(
            f"♻ Plano: {o['n_chapas']} chapa(s) (corte de sempre: {p['n_chapas']}) · sobra {o['sobra_total']/1000:.1f} m "
            f"(antes {p['sobra_total']/1000:.1f} m) · emendas {emendas1} (antes {emendas0})")
        try:
            from corte import plano_xlsx
            caminho_xlsx = plano_xlsx.gerar(caminho_pasta, esp, S, ap, pecas, res, inteiras, emendas0, emendas1)
            self.visualizador.adicionar_log(f"📑 Plano de chapas gravado em: {caminho_xlsx}")
            self.ultimo_plano = {'caminho': caminho_xlsx, 'n_chapas': o['n_chapas'], 'n_chapas_padrao': p['n_chapas']}
        except Exception as e:
            logger.error(f"Erro ao gravar plano de chapas: {e}")
            self.visualizador.adicionar_log(f"⚠ Não consegui gravar a planilha do plano: {e}")
        return preps

    # ── estratégia de corte ───────────────────────────────────────────────────

    def _tamanhos(self):
        return [t for t in (self.cfg.tamanhos or self.TAMANHOS_CORTE) if t > 0]

    def _furo_na_posicao(self, pos, furos):
        """A posição de corte passa por algum furo? (folga em volta do furo = a maior entre a folga
        configurada e o raio + 5 mm — furo grande não pode ser cortado ao meio.)"""
        folga = self.cfg.folga_furo
        return any(abs(f['center'][0] - pos) < max(folga, f['radius'] + 5) for f in furos)

    def _tentar_corte(self, x_inicio, x_fim, tamanho, furos):
        comp = x_fim - x_inicio
        for pos in [x_inicio + tamanho, x_fim - tamanho]:
            resto = comp - tamanho
            if resto < self.cfg.parte_minima:
                continue
            if pos <= x_inicio or pos >= x_fim:
                continue
            if not self._furo_na_posicao(pos, furos):
                return pos
        return None

    def _corte_forcado(self, x_inicio, x_fim, furos):
        comp = x_fim - x_inicio
        pm = self.cfg.parte_minima
        for base in [x_inicio + (comp - pm), x_inicio + pm]:
            if not self._furo_na_posicao(base, furos):
                return base
            for delta in [-self.cfg.folga_furo, +self.cfg.folga_furo]:
                pos = base + delta
                menor = min(pos - x_inicio, x_fim - pos)
                if menor >= pm and not self._furo_na_posicao(pos, furos):
                    return pos
        return None

    def _dividir_segmento(self, x_inicio, x_fim, furos):
        for tamanho in self._tamanhos():
            pos = self._tentar_corte(x_inicio, x_fim, tamanho, furos)
            if pos is not None:
                return pos, tamanho, f"{tamanho:.0f}mm"
        pos = self._corte_forcado(x_inicio, x_fim, furos)
        if pos is not None:
            return pos, None, f"forçado ({pos-x_inicio:.0f}+{x_fim-pos:.0f})"
        return None

    def _afastar_do_furo(self, pos, furos, x_inicio, x_fim):
        """Para 'partes iguais': se a posição cair em furo, anda de 5 em 5 mm (até 250) para o lado livre."""
        if not self._furo_na_posicao(pos, furos):
            return pos
        for passo in range(5, 255, 5):
            for cand in (pos - passo, pos + passo):
                if x_inicio < cand < x_fim and not self._furo_na_posicao(cand, furos):
                    return cand
        return pos

    def _aplicar_estrategia_corte(self, x_inicio, x_fim, furos):
        cfg = self.cfg
        eventos = []
        cortes, descricoes = [], []
        comp_total = x_fim - x_inicio

        if cfg.acao == "nao_cortar":
            return [(x_inicio, x_fim)], "Sem corte (regra especial: não cortar)", 100.0, 0.0, eventos

        if cfg.acao == "posicoes":
            for p in cfg.posicoes:
                pos = x_inicio + p
                if not (x_inicio + 1e-6 < pos < x_fim - 1e-6):
                    msg = f"posição {p:.0f}mm está fora da peça ({comp_total:.0f}mm) — ignorada"
                    self.visualizador.adicionar_log(f"⚠ {msg}")
                    continue
                if self._furo_na_posicao(pos, furos):
                    msg = f"corte em {p:.0f}mm passa por um furo (regra manual mantida)"
                    self.visualizador.adicionar_log(f"⚠ {msg}")
                    eventos.append({'tipo': 'corte_forcado', 'detalhe': msg, 'posicao_x': pos, 'comprimento_mm': None})
                cortes.append(pos)
        elif cfg.acao == "partes_iguais" and cfg.n_partes > 1:
            n = cfg.n_partes
            for k in range(1, n):
                pos = self._afastar_do_furo(x_inicio + comp_total * k / n, furos, x_inicio, x_fim)
                cortes.append(pos)
        else:
            pendentes = [(x_inicio, x_fim)]
            maximo = max(self._tamanhos())
            while pendentes:
                si, sf = pendentes.pop(0)
                if sf - si <= maximo:
                    continue
                res = self._dividir_segmento(si, sf, furos)
                if res is None:
                    msg = f"Segmento {sf-si:.0f}mm não pôde ser dividido (furo bloqueando)"
                    self.visualizador.adicionar_log(f"⚠ {msg}")
                    eventos.append({'tipo': 'segmento_bloqueado', 'detalhe': msg,
                                    'posicao_x': si, 'comprimento_mm': sf - si})
                    continue
                pos, tamanho, desc = res
                cortes.append(pos); descricoes.append(desc)
                if tamanho is None:   # corte forçado (nenhum tamanho padrão coube)
                    eventos.append({'tipo': 'corte_forcado', 'detalhe': desc,
                                    'posicao_x': pos, 'comprimento_mm': None})
                for novo in [(si, pos), (pos, sf)]:
                    if novo[1] - novo[0] > maximo:
                        pendentes.append(novo)

        posicoes = [x_inicio] + sorted(set(cortes)) + [x_fim]
        partes   = [(posicoes[i], posicoes[i+1]) for i in range(len(posicoes)-1)]
        n = len(partes)
        if n == 1:
            estrategia = "Sem corte (peça inteira)"
        else:
            tam_str    = " + ".join(f"{p[1]-p[0]:.0f}" for p in partes)
            estrategia = f"{n} partes [{tam_str}] mm"
        return partes, estrategia, 100.0, 0.0, eventos

    # ── geração dos arquivos DXF preservando geometria original ──────────────

    def _gerar_arquivos_partes(self, caminho_original, partes, prim, furos, x_inicio, x_fim):
        base, ext    = os.path.splitext(caminho_original)
        nome_arquivo = os.path.basename(base)
        partes_nome  = nome_arquivo.split(' - ')
        partes_geradas = []

        for i, (xa, xb) in enumerate(partes):
            letra = chr(65 + i)

            if len(partes_nome) > 1:
                prefixo    = partes_nome[0]
                sufixo     = ' - '.join(partes_nome[1:])
                nome_parte = f"{prefixo}[{letra}] - {sufixo}{ext}"
            else:
                nome_parte = f"{nome_arquivo}[{letra}]{ext}"

            caminho_parte = os.path.join(os.path.dirname(caminho_original), nome_parte)

            doc = ezdxf.new()
            msp = doc.modelspace()

            # 1. geometria da faixa [xa, xb] (retas aparadas, arcos aparados, furos inteiros)
            for p in geo.recortar_primitivas(prim, xa, xb):
                if p[0] == 'L':
                    msp.add_line(p[1], p[2])
                elif p[0] == 'C':
                    msp.add_circle((p[1], p[2]), p[3])
                else:
                    msp.add_arc((p[1], p[2]), p[3], p[4] % 360.0, p[5] % 360.0)

            # 2/3. bordas de corte (lado esquerdo/direito), se não for a ponta original da peça
            for xc, e_ponta in ((xa, abs(xa - x_inicio) <= 1e-6), (xb, abs(xb - x_fim) <= 1e-6)):
                if e_ponta:
                    continue
                ys = geo.y_na_posicao(prim, xc)
                if ys and max(ys) - min(ys) > 1e-9:
                    msp.add_line((xc, min(ys)), (xc, max(ys)))

            doc.saveas(caminho_parte)

            qtd_furos = sum(1 for f in furos if xa <= f['center'][0] <= xb)
            partes_geradas.append({
                'nome':        nome_parte,
                'comprimento': xb - xa,
                'furos':       qtd_furos,
            })

        return partes_geradas
