"""
PREPARAÇÃO FÁBRICA · CORTE INTELIGENTE — dentro da aba do sistema.
Lógica do app original (apps/Corte_Inteligente/corte/processador.py e nucleo/banco_dados.py), sem alteração.
O processador espera a tela por QEventLoop/QTimer (pausa da visualização): aqui a pausa é um sleep na linha de
execução do processamento, e o desenho das partes é feito no navegador. Diagnóstico e Arquivos Processados leem o
mesmo banco (pcp_projeart.db, tabelas corte_*).
V304 (código do app da rede): peça vertical girada (respeita arco/contra-flecha), "Edições especiais" (padrão geral + regras
por peça, arquivo corte_regras.json na pasta de dados) e aproveitamento de chapas (planeja os cortes de todas as peças
juntas a partir da espessura). Padrão PPCPM: o Plano de chapas (.xlsx) vai para a pasta Downloads.
V336 (código do app da rede de 02/12, corte/edicao_peca.py): aba "Editar peça" — corte manual de peça avulsa.
"""
from __future__ import annotations

import threading
import time

from . import fabrica_apps as FA

PASTA = "Corte_Inteligente"
MODS = ["nucleo.banco_dados", "corte.processador", "corte.regras", "corte.plano_xlsx"]
_S = {"pasta": "", "rodando": False, "log": [], "status": "Aguardando processamento…", "progresso": 0,
      "historico": [], "fim": None, "id": 0, "vis": True, "vel": 2000}
CORES = ["rgba(11,61,145,.82)", "rgba(30,158,74,.82)", "rgba(234,88,12,.82)", "rgba(124,58,237,.82)", "rgba(198,40,40,.82)"]


def _m():
    m = FA.carregar(PASTA, MODS)
    p = m["corte.processador"]
    if not getattr(p, "_ppcpm_sem_qt", False):
        espera = [0]

        class _Loop:
            def quit(self):
                pass

            def exec_(self):
                time.sleep(max(0, espera[0]) / 1000)

        class _Timer:
            @staticmethod
            def singleShot(ms, _fn=None):
                espera[0] = ms

        p.QEventLoop, p.QTimer = _Loop, _Timer
        p._ppcpm_sem_qt = True
        px = m["corte.plano_xlsx"]
        if not getattr(px, "_ppcpm_downloads", False):     # V304: Plano de chapas vai para a pasta Downloads (padrão PPCPM)
            original = px.gerar

            def gerar(*a, **k):
                import os
                import shutil
                cam = original(*a, **k)
                try:
                    from .caminhos import pasta_downloads
                    dl = pasta_downloads()
                    os.makedirs(dl, exist_ok=True)
                    novo = os.path.join(dl, os.path.basename(cam))
                    shutil.move(cam, novo)
                    return novo
                except Exception:  # noqa: BLE001
                    return cam
            px.gerar = gerar
            px._ppcpm_downloads = True
    return m


def _banco():
    return _m()["nucleo.banco_dados"].BancoDados()


class _Tela:
    def atualizar_progresso(self, atual, total):
        _S["progresso"] = int(atual / total * 100) if total else 0

    def atualizar_status(self, msg):
        _S["status"] = msg

    def adicionar_log(self, msg):
        _S["log"].extend(str(msg).split("\n"))

    def visualizacao_habilitada(self):
        return _S["vis"]

    def velocidade_visualizacao(self):
        return _S["vel"]

    def mostrar_visualizacao(self, dimensoes, partes, furos, nome, estrategia, eficiencia, perda):
        _S["historico"].append({"dimensoes": list(dimensoes), "partes": [list(p) for p in partes],
                                "furos": [{"center": list(f["center"]), "radius": f["radius"]} for f in furos],
                                "nome": nome, "estrategia": estrategia, "eficiencia": eficiencia, "perda": perda})
        _S["id"] += 1


def estado(desde: int = 0) -> dict:
    lg = _S["log"]
    desde = max(0, min(desde, len(lg)))
    return FA.limpo({"ok": True, "pasta": _S["pasta"], "rodando": _S["rodando"], "log": lg[desde:], "n": len(lg),
                     "status": _S["status"], "progresso": _S["progresso"], "n_hist": len(_S["historico"]),
                     "fim": _S["fim"], "id": _S["id"], "cores": CORES})


def visual(i: int) -> dict:
    h = _S["historico"]
    if not h:
        return {"ok": True, "vazio": True}
    i = max(0, min(i, len(h) - 1))
    return FA.limpo({"ok": True, "i": i, "total": len(h), **h[i]})


def processar(caminho: str, vis: bool, vel: int, espessura=None) -> dict:
    if _S["rodando"]:
        return {"ok": False, "erro": "Já tem um processamento em andamento."}
    c = FA.pasta_ok(caminho)
    if not c:
        return {"ok": False, "titulo": "Caminho inválido", "erro": "Por favor, informe um caminho de pasta válido."}
    m = _m()
    try:
        vel = max(100, min(10000, int(vel)))
    except (TypeError, ValueError):
        vel = 2000
    _S["plano"] = None
    _S.update(pasta=c, rodando=True, log=[f"📁 Pasta: {c}"], historico=[], progresso=0, fim=None, vis=bool(vis), vel=vel,
              status="Processando…")
    _S["id"] += 1

    def trabalho():
        ok = False
        try:
            banco = m["nucleo.banco_dados"].BancoDados()       # conexão SQLite criada nesta linha de execução
            try:
                esp = float(str(espessura).replace(",", ".")) if espessura not in (None, "") else None
            except ValueError:
                esp = None
            proc = m["corte.processador"].ProcessadorDXF(_Tela(), banco)
            ok = proc.processar_pasta(c, espessura=esp or None)
            _S["plano"] = getattr(proc, "ultimo_plano", None)
            try:
                banco.conn.close()
            except Exception:  # noqa: BLE001
                pass
        except Exception as e:  # noqa: BLE001
            _S["log"].append(f"❌ ERRO GERAL: {e}")
        finally:
            _S["log"].append("✅ Processamento concluído!" if ok else "⚠ Concluído com erros. Verifique o log.")
            _S.update(rodando=False, progresso=100, fim={"ok": bool(ok), "plano": _S.get("plano")})
            _S["id"] += 1

    threading.Thread(target=trabalho, daemon=True).start()
    return estado()


def limpar() -> dict:
    if _S["rodando"]:
        return {"ok": False, "erro": "Aguarde o processamento terminar."}
    _S.update(pasta="", log=[], status="Aguardando processamento…", progresso=0, historico=[], fim=None)
    _S["id"] += 1
    return estado()


def diagnostico(tipo: str, arquivo: str, desde: str) -> dict:
    try:
        b = _banco()
        linhas = b.buscar_eventos(tipo=tipo or "Todos", nome_arquivo=(arquivo or "").strip() or None,
                                  data_desde=(desde or "").strip() or None)
        b.conn.close()
    except Exception as e:  # noqa: BLE001
        return {"ok": False, "titulo": "Erro na consulta", "erro": f"Não foi possível consultar o banco:\n{e}"}
    return FA.limpo({"ok": True, "linhas": [list(l) for l in linhas]})


def processados(originais: bool, filtro: str) -> dict:
    try:
        b = _banco()
        f = (filtro or "").strip() or None
        linhas = b.buscar_arquivos_originais(nome_arquivo=f) if originais else b.buscar_partes_editadas(nome_arquivo=f)
        b.conn.close()
    except Exception as e:  # noqa: BLE001
        return {"ok": False, "titulo": "Erro na consulta", "erro": f"Não foi possível consultar o banco:\n{e}"}
    return FA.limpo({"ok": True, "originais": bool(originais), "linhas": [list(l) for l in linhas]})


# ------------------------------------------------------------------ V304: Edições especiais (regras do corte)
def regras() -> dict:
    R = _m()["corte.regras"]
    d = R.carregar()
    return FA.limpo({"ok": True, "dados": d, "aproveitamento": R.aproveitamento(d), "acoes": R.ACOES, "girar": R.GIRAR,
                     "caminho": R.CAMINHO_REGRAS})


def regras_salvar(dados: dict) -> dict:
    R = _m()["corte.regras"]
    pad_in = dict((dados or {}).get("padrao") or {})
    tam = R._numeros(pad_in.get("tamanhos", ""))

    def n(v, pad):
        try:
            return float(str(v).replace(",", "."))
        except (TypeError, ValueError):
            return pad
    padrao = {"tamanhos": [int(x) if float(x).is_integer() else x for x in tam] or list(R.PADRAO_INICIAL["tamanhos"]),
              "parte_minima": n(pad_in.get("parte_minima"), 500), "folga_furo": n(pad_in.get("folga_furo"), 30),
              "girar": pad_in.get("girar") if pad_in.get("girar") in R.GIRAR else "auto",
              "aproveitar": bool(pad_in.get("aproveitar", True)), "esp_min": n(pad_in.get("esp_min"), 9.5),
              "comp_chapa": n(pad_in.get("comp_chapa"), 6000), "folga_partes": n(pad_in.get("folga_partes"), 0),
              "emenda_extra": bool(pad_in.get("emenda_extra")), "usar_inteiras": bool(pad_in.get("usar_inteiras"))}
    lista = []
    for i, r in enumerate((dados or {}).get("regras") or [], 1):       # mesma conferência da tela do app da rede
        r = {"ativa": bool(r.get("ativa", True)), "nome_tem": str(r.get("nome_tem") or "").strip(),
             "acao": r.get("acao") if r.get("acao") in R.ACOES else "normal", "valor": str(r.get("valor") or "").strip(),
             "parte_minima": str(r.get("parte_minima") or "").strip(), "folga_furo": str(r.get("folga_furo") or "").strip(),
             "girar": r.get("girar") if r.get("girar") in R.GIRAR else "", "obs": str(r.get("obs") or "").strip()}
        if not r["nome_tem"]:
            return {"ok": False, "titulo": "Confira a regra", "erro": f"Regra {i}: preencha o texto que deve aparecer no nome do DXF."}
        v = R._numeros(r["valor"])
        if r["acao"] == "posicoes" and not v:
            return {"ok": False, "titulo": "Confira a regra", "erro": f"Regra {i}: informe as posições de corte em mm (ex.: 2500; 5500)."}
        if r["acao"] == "partes_iguais" and (not v or v[0] < 2):
            return {"ok": False, "titulo": "Confira a regra", "erro": f"Regra {i}: informe em quantas partes dividir (2 ou mais)."}
        for campo in ("parte_minima", "folga_furo"):
            if r[campo] and R._opcional(r[campo]) is None:
                return {"ok": False, "titulo": "Confira a regra", "erro": f"Regra {i}: '{campo.replace('_', ' ')}' precisa ser um número."}
        lista.append(r)
    try:
        R.salvar({"padrao": padrao, "regras": lista})
    except Exception as e:  # noqa: BLE001
        return {"ok": False, "titulo": "Erro ao salvar", "erro": f"Não consegui gravar as regras:\n{e}"}
    return {**regras(), "salvo": True}


def espessura_da_pasta(caminho: str) -> dict:
    c = FA.pasta_ok(caminho)
    esp = _m()["corte.regras"].detectar_espessura(c) if c else None
    return {"ok": True, "espessura": esp}


# ------------------------------------------------------------------ app da rede 02/12: aba "Editar peça" (corte MANUAL de peça avulsa)
# Mesma lógica do corte/edicao_peca.py do app da rede: lê o DXF como o corte automático (gira a peça vertical), o usuário diz onde
# cortar (tamanho das partes, posições, N partes iguais ou clique na peça) e as partes são gravadas AO LADO do DXF original,
# com o nome de sempre (nome[A] - …dxf). O desenho e o cálculo dos cortes ficam no navegador; a gravação usa o código do app.
_ED: dict = {}


def _ed():
    return FA.carregar(PASTA, MODS + ["corte.edicao_peca"])["corte.edicao_peca"]


def _ed_desenho(p: dict) -> dict:
    """Contorno da peça em mm a partir do canto (x0, y0): linhas, círculos e arcos (arco vira pontos, como na tela do app)."""
    import math
    x0, y0 = p["x0"], p["y0"]
    L, C = [], []
    for pr in p["prim"]:
        if pr[0] == "L":
            L.append([round(pr[1][0] - x0, 2), round(pr[1][1] - y0, 2), round(pr[2][0] - x0, 2), round(pr[2][1] - y0, 2)])
        elif pr[0] == "C":
            C.append([round(pr[1] - x0, 2), round(pr[2] - y0, 2), round(pr[3], 2)])
        else:
            _, cx, cy, r, a1, a2 = pr
            n = max(8, int((a2 - a1) / 3))
            pts = [(cx + r * math.cos(math.radians(a1 + (a2 - a1) * k / n)), cy + r * math.sin(math.radians(a1 + (a2 - a1) * k / n)))
                   for k in range(n + 1)]
            L += [[round(a[0] - x0, 2), round(a[1] - y0, 2), round(b[0] - x0, 2), round(b[1] - y0, 2)] for a, b in zip(pts, pts[1:])]
    return {"linhas": L, "circulos": C}


def _ed_peca(p: dict) -> dict:
    return {"caminho": p["caminho"], "nome": p["nome"], "comp": round(p["x1"] - p["x0"], 3), "altura": round(p["altura"], 3),
            "girou": p["girou"], "furos": [[round(f["center"][0] - p["x0"], 2), round(f["radius"], 2)] for f in p["furos"]],
            "folga_furo": _ed().FOLGA_FURO, **_ed_desenho(p)}


def ed_abrir(caminhos, girar: bool = True) -> dict:
    import os
    E = _ed()
    todos = []
    for c in caminhos or []:
        c = str(c or "").strip().strip('"')
        if not c:
            continue
        if os.path.isdir(c):
            todos += [os.path.join(c, f) for f in sorted(os.listdir(c)) if f.lower().endswith(".dxf")]
        elif c.lower().endswith(".dxf") and os.path.isfile(c):
            todos.append(c)
        else:
            todos.append(c)                                # vai para a lista de erros abaixo
    pecas, erros = [], []
    for c in todos:
        if not (c.lower().endswith(".dxf") and os.path.isfile(c)):
            erros.append(f"{os.path.basename(c) or c}: não é um DXF ou não foi encontrado")
            continue
        try:
            p = E.carregar_peca(c, girar=bool(girar))
        except Exception as e:  # noqa: BLE001
            erros.append(f"{os.path.basename(c)}: {e}")
            continue
        _ED[(c, bool(girar))] = p
        pecas.append(_ed_peca(p))
    if not pecas and not erros:
        erros.append("Nenhum DXF encontrado.")
    return FA.limpo({"ok": True, "pecas": pecas, "erros": erros})


def ed_gerar(lista) -> dict:
    import os
    E = _ed()
    feitos, erros = [], []
    for item in lista or []:
        c = str((item or {}).get("caminho") or "")
        try:
            g = bool((item or {}).get("girar", True))
            p = _ED.get((c, g)) or E.carregar_peca(c, girar=g)
            comp = p["x1"] - p["x0"]
            cortes = sorted({round(float(v), 3) for v in ((item or {}).get("cortes") or []) if 1e-6 < float(v) < comp - 1e-6})
            if not cortes:
                continue
            p = dict(p, cortes=cortes)
            feitos += [x["nome"] for x in E.gerar_partes(p)]
        except Exception as e:  # noqa: BLE001
            erros.append(f"{os.path.basename(c)}: {e}")
    return {"ok": True, "feitos": feitos, "erros": erros}


def get(acao: str, q: dict) -> dict:
    if acao == "disponivel":
        return FA.disponivel("pg18", PASTA, MODS)
    if acao == "estado":
        d = str(q.get("desde") or "0")
        return estado(int(d) if d.isdigit() else 0)
    if acao == "regras":
        return regras()
    if acao == "espessura":
        return espessura_da_pasta(str(q.get("caminho") or ""))
    if acao == "visual":
        i = str(q.get("i") or "0")
        return visual(int(i) if i.isdigit() else 0)
    return {"ok": False, "erro": "Ação desconhecida."}


def post(acao: str, d: dict) -> dict:
    if acao == "processar":
        return processar(str(d.get("caminho") or ""), bool(d.get("vis", True)), d.get("vel", 2000), d.get("espessura"))
    if acao == "regras_salvar":
        return regras_salvar(d.get("dados") or {})
    if acao == "limpar":
        return limpar()
    if acao == "ed_abrir":
        return ed_abrir(d.get("caminhos") or [], bool(d.get("girar", True)))
    if acao == "ed_gerar":
        return ed_gerar(d.get("pecas") or [])
    if acao == "diagnostico":
        return diagnostico(str(d.get("tipo") or "Todos"), str(d.get("arquivo") or ""), str(d.get("desde") or ""))
    if acao == "processados":
        return processados(bool(d.get("originais")), str(d.get("filtro") or ""))
    return {"ok": False, "erro": "Ação desconhecida."}


# V287: devolve o trabalho que estava aberto antes do sistema reiniciar com a versão nova
try:
    from .sessao import devolver_fabrica as _devolver
    _devolver("cor", _S)
except Exception:  # noqa: BLE001
    pass
