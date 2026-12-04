# -*- coding: utf-8 -*-
"""
Motor da aba Espelhar: le cada DXF da pasta, espelha, reancora em (0,0) e
salva na subpasta ESPELHADAS mantendo o nome original.
"""
import os
import shutil
import ezdxf
from PyQt5.QtCore import QEventLoop, QTimer

from nucleo.logging_config import logger
from dxf_util.preview import extrair_preview_dxf
from espelhar.mirror import SUBPASTA_ESPELHADAS, espelhar_documento
from espelhar import verificador


class ProcessadorEspelhamento:
    """Motor da aba Espelhar: le cada DXF da pasta, espelha, reancora em
    (0,0) e salva na subpasta ESPELHADAS mantendo o nome original. Chama de
    volta a aba (self.aba) pra atualizar progresso/log/preview visual."""

    def __init__(self, aba):
        self.aba = aba

    def processar_pasta(self, caminho_pasta, pasta_desenhos=None, face_xadrez=False, espelhar_sem_desenho=False):
        """Sem `pasta_desenhos`: espelha TODOS os DXF (comportamento antigo). Com `pasta_desenhos`: para cada DXF acha o desenho (PDF, depois
        DWG), confere se já está espelhado e só espelha o que precisa; os certos são copiados sem mudança para ESPELHADAS (a pasta fica
        completa). Devolve True/False (sem desenhos) ou um dicionário-resumo (com desenhos)."""
        verificar = bool(pasta_desenhos)
        resumo = {"certos": [], "editados": [], "simetricos": [], "sem_desenho": [], "nao_comparou": [], "erros": []}
        try:
            arquivos = sorted(f for f in os.listdir(caminho_pasta) if f.lower().endswith('.dxf'))
            if not arquivos:
                raise ValueError("Nenhum arquivo DXF encontrado na pasta")

            pasta_saida = os.path.join(caminho_pasta, SUBPASTA_ESPELHADAS)
            os.makedirs(pasta_saida, exist_ok=True)

            total = len(arquivos)
            ok_total = 0
            erro_total = 0
            idx_desenhos = None
            if verificar:
                self.aba.atualizar_status("Lendo a lista de desenhos (PDF/DWG)…")
                idx_desenhos = verificador.indexar_desenhos(pasta_desenhos)
                self.aba.adicionar_log(f"🗂 Desenhos: {len(idx_desenhos['pdf'])} PDF e {len(idx_desenhos['dwg'])} DWG em {pasta_desenhos}")
                if not idx_desenhos["pdf"] and not idx_desenhos["dwg"]:
                    raise ValueError("Nenhum PDF ou DWG encontrado na pasta dos desenhos")

            for idx, nome in enumerate(arquivos, 1):
                self.aba.atualizar_progresso(idx, total)
                self.aba.atualizar_status(f"Espelhando {idx}/{total}: {nome}")
                caminho_arquivo = os.path.join(caminho_pasta, nome)
                avisos = []
                try:
                    doc = ezdxf.readfile(caminho_arquivo)
                    msp = doc.modelspace()
                    # retrato ANTES: precisa ser extraido AGORA, antes do mirror
                    # mutar as entidades (senao vira referencia pro estado espelhado)
                    preview_antes = extrair_preview_dxf(list(msp))

                    decisao = None
                    if verificar:
                        decisao = verificador.verificar(doc, nome, idx_desenhos, desenho_mostra_face_xadrez=face_xadrez)
                        st = decisao["status"]
                        ref = os.path.basename(decisao["desenho"]) if decisao.get("desenho") else ""
                        destino = os.path.join(pasta_saida, nome)
                        if st in ("ja_espelhado", "simetrica"):
                            shutil.copy2(caminho_arquivo, destino)          # já está certo: vai igual para a pasta final
                            resumo["certos" if st == "ja_espelhado" else "simetricos"].append(nome)
                            self.aba.adicionar_log(("✅ " if st == "ja_espelhado" else "➖ ") + f"{nome} — "
                                                   + ("CERTO: já está espelhado em relação ao desenho " if st == "ja_espelhado" else "simétrica: não precisa ")
                                                   + f"({ref}; {decisao['detalhe']})")
                            ok_total += 1
                            continue
                        if st in ("sem_desenho", "nao_comparou") and not espelhar_sem_desenho:
                            shutil.copy2(caminho_arquivo, destino)          # sem como conferir: não mexe, copia igual e avisa
                            resumo["sem_desenho" if st == "sem_desenho" else "nao_comparou"].append(nome)
                            self.aba.adicionar_log(f"⚠ {nome} — NÃO VERIFICADO, copiado sem alterar: {decisao['detalhe']}"
                                                   + (f" [{ref}]" if ref else ""))
                            ok_total += 1
                            continue
                    espelhar_documento(doc, avisos)

                    preview_depois = extrair_preview_dxf(list(msp))
                    destino = os.path.join(pasta_saida, nome)
                    doc.saveas(destino)

                    if self.aba.visualizacao_habilitada():
                        self.aba.mostrar_resultado(preview_antes, preview_depois, nome, avisos)
                        loop = QEventLoop()
                        QTimer.singleShot(self.aba.velocidade_visualizacao(), loop.quit)
                        loop.exec_()

                    msg = f"✅ {nome}"
                    if decisao is not None:
                        resumo["editados"].append(nome)
                        ref = os.path.basename(decisao["desenho"]) if decisao.get("desenho") else "sem desenho"
                        msg = f"🪞 {nome} — EDITADO: espelhado ({ref}; {decisao['detalhe']})"
                    if avisos:
                        msg += f"   ⚠ nao espelhado: {', '.join(sorted(set(avisos)))}"
                    self.aba.adicionar_log(msg)
                    ok_total += 1
                except Exception as e:
                    logger.error(f"Erro ao espelhar {nome}: {e}")
                    self.aba.adicionar_log(f"❌ ERRO: {nome} — {e}")
                    resumo["erros"].append(nome)
                    erro_total += 1

            self.aba.adicionar_log(f"\nConcluido: {ok_total} " + ("processado(s)" if verificar else "espelhado(s)") + f", {erro_total} com erro.")
            self.aba.adicionar_log(f"Salvos em: {pasta_saida}")
            if verificar:
                self.aba.adicionar_log(
                    f"\n===== RESUMO DA VERIFICAÇÃO =====\n✅ Certos (já espelhados): {len(resumo['certos'])}   ➖ Simétricos: {len(resumo['simetricos'])}\n"
                    f"🪞 Editados (espelhados agora): {len(resumo['editados'])}   ⚠ Sem desenho: {len(resumo['sem_desenho'])}   "
                    f"⚠ Não deu para comparar: {len(resumo['nao_comparou'])}   ❌ Erros: {len(resumo['erros'])}")
                resumo["pasta_saida"] = pasta_saida
                return resumo
            return erro_total == 0
        except Exception as e:
            logger.error(f"Erro no processamento: {e}")
            self.aba.adicionar_log(f"❌ ERRO GERAL: {e}")
            return False
