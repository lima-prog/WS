"""
PREPARAÇÃO FÁBRICA · CONVERSOR CAM → DXF (modo CORTE) — dentro da aba do sistema.
Lógica do app original (apps/Conversor_CAM_DXF/conversor/processador.py e utilitarios.py), sem alteração.
V302 (código do app da rede de 27/11): Cancelar a leitura/conversão, conferência de cada DXF gerado (medida x cabeçalho do CAM),
dados a mais do cabeçalho (perfil, peso, descrição) e desenho do CAM para as abas Visualizador CAM e Filtrar / Pesquisar.
"""
from __future__ import annotations

import os
import threading

from . import fabrica_apps as FA

PASTA = "Conversor_CAM_DXF"
MODS = ["conversor.utilitarios", "conversor.processador"]
_S = {"pasta": "", "dados": {}, "status": "Aguardando...", "erros_leitura": 0, "rodando": False, "resultado": None, "id": 0,
      "lendo": False, "cancelar": False}


def _m():
    return FA.carregar(PASTA, MODS)


class _Tela:
    """O processador do app chama aba.atualizar_status(msg) durante a leitura/conversão."""

    def atualizar_status(self, msg):
        _S["status"] = msg

    @property
    def cancelado(self):            # o processador do app para no meio quando o usuário clica em Cancelar
        return bool(_S.get("cancelar"))


def _obra(d):
    manual = (d.get("obra_manual") or "").strip()
    return manual if manual else _m()["conversor.utilitarios"].normalizar_obra(d.get("obra", ""))


def estado() -> dict:
    u = _m()["conversor.utilitarios"]
    linhas = []
    for arq, d in _S["dados"].items():
        linhas.append({"arquivo": arq, "posicao": d.get("posicao", ""), "comprimento": d.get("comprimento", ""),
                       "largura": d.get("largura", ""), "espessura": d.get("espessura", ""), "material": d.get("material", ""),
                       "quantidade": d.get("quantidade", ""), "obra": _obra(d), "obra_manual": bool((d.get("obra_manual") or "").strip()),
                       "tipo_cam": d.get("tipo_cam", "DESCONHECIDO"), "nome_dxf": u.nome_dxf(d),
                       "perfil": d.get("perfil", ""), "peso": d.get("peso", ""), "descricao": d.get("descricao", "")})
    return FA.limpo({"ok": True, "pasta": _S["pasta"], "linhas": linhas, "status": _S["status"], "rodando": _S["rodando"],
                     "lendo": _S["lendo"],
                     "erros_leitura": _S["erros_leitura"], "resultado": _S["resultado"], "id": _S["id"]})


def abrir(caminho: str) -> dict:
    c = FA.pasta_ok(caminho)
    if not c:
        return {"ok": False, "titulo": "Pasta não encontrada", "erro": f"Não encontrei essa pasta:\n\n{(caminho or '').strip()}"}
    try:                                   # V302: caminho colado sem .cam mas com a subpasta CAM -> usa a subpasta (igual ao app da rede)
        if not any(a.lower().endswith(".cam") for a in os.listdir(c)):
            sub = next((os.path.join(c, a) for a in os.listdir(c) if a.upper() == "CAM" and os.path.isdir(os.path.join(c, a))), "")
            if sub:
                c = sub
    except OSError:
        pass
    if _S["lendo"] or _S["rodando"]:
        return {"ok": False, "erro": "Espere terminar (ou clique em Cancelar) antes de abrir outra pasta."}
    _S.update(lendo=True, cancelar=False, status="Lendo arquivos...")
    try:
        proc = _m()["conversor.processador"].ProcessadorConversor(_Tela())
        dados, erros, total = proc.carregar_pasta(c)
        cancelado = bool(_S["cancelar"])
        _S.update(pasta=c, dados=dados, erros_leitura=erros, resultado=None,
                  status=(f"Leitura cancelada: {len(dados)} CAM(s) lido(s) antes de parar." if cancelado else _S["status"]))
    finally:
        _S.update(lendo=False, cancelar=False)
    _S["id"] += 1
    r = estado()
    r["total"] = total
    r["cancelado"] = cancelado
    return r


def cancelar() -> dict:
    if _S["lendo"] or _S["rodando"]:
        _S["cancelar"] = True
        _S["status"] = "Cancelando..."
    return estado()


# ------------------------------------------------------------------ V302: desenho do CAM (aba Visualizador CAM)
class _Captura:
    """Faz o papel do modelspace do ezdxf: guarda o que seria desenhado (mesmas funções que geram o DXF)."""

    def __init__(self):
        self.prims = []
        self.grupo = "contorno"

    def add_line(self, p1, p2, dxfattribs=None):
        self.prims.append([self.grupo, "L", list(p1)[:2], list(p2)[:2]])

    def add_arc(self, center, radius, start_angle, end_angle, dxfattribs=None):
        self.prims.append([self.grupo, "A", list(center)[:2], radius, start_angle, end_angle])

    def add_circle(self, center, radius, dxfattribs=None):
        self.prims.append([self.grupo, "C", list(center)[:2], radius])


def _pontos(pr):
    import math
    if pr[1] == "L":
        return [pr[2], pr[3]]
    if pr[1] == "C":
        (cx, cy), r = pr[2], pr[3]
        return [(cx - r, cy - r), (cx + r, cy + r)]
    (cx, cy), r, a0, a1 = pr[2], pr[3], pr[4], pr[5]
    span = (a1 - a0) % 360 or 360
    n = max(2, int(span // 10) + 2)
    return [(cx + r * math.cos(math.radians(a0 + span * k / (n - 1))),
             cy + r * math.sin(math.radians(a0 + span * k / (n - 1)))) for k in range(n)]


def geometria(arquivo: str) -> dict:
    if arquivo not in _S["dados"]:
        return {"ok": False, "erro": "Esse CAM não está na lista carregada."}
    u = _m()["conversor.utilitarios"]
    try:
        blocos_out, rasgos, blocos_in, _d = u.ler_cam(os.path.join(_S["pasta"], arquivo))
        cap = _Captura()
        for b in blocos_out:
            u.desenhar_bloco_contorno(cap, b)
        cap.grupo = "interno"
        for r in rasgos:
            u.desenhar_rasgo(cap, r)
        for b in blocos_in:
            u.desenhar_bloco_contorno(cap, b)
    except Exception as e:  # noqa: BLE001
        return {"ok": False, "erro": f"Não consegui desenhar {arquivo}: {e}"}
    xs, ys = [], []
    for pr in cap.prims:
        for x, y in _pontos(pr):
            xs.append(x)
            ys.append(y)
    cx = [min(xs), min(ys), max(xs), max(ys)] if xs else None
    furos = sum(1 for p in cap.prims if p[0] == "interno" and p[1] == "C")
    rasg = sum(1 for p in cap.prims if p[0] == "interno" and p[1] == "A") // 2
    return FA.limpo({"ok": True, "arquivo": arquivo, "prims": cap.prims, "caixa": cx, "furos": furos, "rasgos": rasg})


def limpar() -> dict:
    _S.update(pasta="", dados={}, status="Aguardando...", erros_leitura=0, resultado=None)
    _S["id"] += 1
    return estado()


def editar_obra(arquivos: list, valor: str) -> dict:
    valor = (valor or "").strip()
    for a in arquivos or []:
        d = _S["dados"].get(a)
        if d is None:
            continue
        if valor:
            d["obra_manual"] = valor
        else:
            d.pop("obra_manual", None)
    _S["id"] += 1
    return estado()


def converter(arquivos: list, saida: str, subpastas: bool) -> dict:
    if _S["rodando"]:
        return {"ok": False, "erro": "Já tem uma conversão em andamento."}
    arquivos = [a for a in (arquivos or []) if a in _S["dados"]]
    if not arquivos:
        return {"ok": False, "titulo": "Atenção", "erro": "Selecione pelo menos uma peça."}
    from .caminhos import pasta_downloads
    s = FA.pasta_ok(pasta_downloads())          # V282: DXF convertidos vão sempre para a pasta Downloads
    if not s:
        return {"ok": False, "titulo": "Pasta não encontrada", "erro": f"Não encontrei a pasta de saída:\n\n{(saida or '').strip()}"}
    if _S["lendo"]:
        return {"ok": False, "erro": "Espere terminar a leitura da pasta."}
    _S.update(rodando=True, resultado=None, cancelar=False, status=f"Convertendo 0/{len(arquivos)}...")
    _S["id"] += 1

    def trabalho():
        try:
            proc = _m()["conversor.processador"].ProcessadorConversor(_Tela())
            ok, erros = proc.converter_arquivos(_S["pasta"], arquivos, _S["dados"], s, bool(subpastas))
            _S["resultado"] = {"sucesso": ok, "erros": erros, "pasta": s, "subpastas": bool(subpastas), "total": len(arquivos),
                               "avisos": list(getattr(proc, "avisos", []) or []), "cancelado": bool(_S["cancelar"])}
            _S["status"] = (f"Cancelado: {ok} de {len(arquivos)} DXF(s) criado(s) antes de parar." if _S["cancelar"]
                            else f"Finalizado: {ok} de {len(arquivos)} DXF(s) criado(s).")
        except Exception as e:  # noqa: BLE001
            _S["resultado"] = {"sucesso": 0, "erros": [str(e)], "pasta": s, "subpastas": bool(subpastas), "total": len(arquivos)}
            _S["status"] = f"Erro: {e}"
        finally:
            _S["rodando"] = False
            _S["cancelar"] = False
            _S["id"] += 1

    threading.Thread(target=trabalho, daemon=True).start()
    return estado()


def get(acao: str, q: dict) -> dict:
    if acao == "disponivel":
        return FA.disponivel("pg20", PASTA, MODS)
    if acao == "estado":
        return estado()
    if acao == "geometria":
        return geometria(str(q.get("arquivo") or ""))
    return {"ok": False, "erro": "Ação desconhecida."}


def post(acao: str, d: dict) -> dict:
    if acao == "abrir":
        return abrir(str(d.get("caminho") or ""))
    if acao == "limpar":
        return limpar()
    if acao == "cancelar":
        return cancelar()
    if acao == "obra":
        return editar_obra(d.get("arquivos") or [], str(d.get("valor") or ""))
    if acao == "converter":
        return converter(d.get("arquivos") or [], str(d.get("saida") or ""), bool(d.get("subpastas", True)))
    return {"ok": False, "erro": "Ação desconhecida."}


# V287: devolve o trabalho que estava aberto antes do sistema reiniciar com a versão nova
try:
    from .sessao import devolver_fabrica as _devolver
    _devolver("cam", _S)
except Exception:  # noqa: BLE001
    pass
