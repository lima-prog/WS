"""V347 — Análise da DBF x Focco: buscar a DBF (CSV) pela obra / sub-trecho.

O usuário digita a obra (ex.: 2001-7-70, ou várias separadas por vírgula) e o
sistema procura sozinho nas pastas raiz abaixo, com a mesma busca do Agrupador |
Base (buscar_dbfs_por_obra: atalho pela pasta da obra, depois pasta/zip com o
código completo na raiz, e só se pedir a varredura completa). A tela só aceita CSV,
então devolve só os .csv achados. Roda em segundo plano; a tela pergunta o estado.
Só no próprio computador (rota /api/pc/, local)."""
import os
import re
import threading

# Pastas raiz (definidas pelo Wadson em 04/12/2026; X:\\ tirado na V348). O Google Drive pode estar em outra letra neste PC.
RAIZES = [
    "G:\\.shortcut-targets-by-id\\1QJ57NfcTjhvbinkho-hL7zV2UPrjgZ4d\\PCP-REDE\\PPCPM",
    "G:\\.shortcut-targets-by-id\\1ZwSq5uhu8VPwI99yMC0iAhkM3Ep2MZB1\\LIBERACOES\\LIBERAÇÕES FOCCO",
]

_E = {"rodando": False, "msg": "", "achados": [], "nao": [], "outros": [], "erro": "", "raizes": []}
_lock = threading.Lock()


def _isdir_prazo(caminho: str, prazo: float = 6.0) -> bool:
    """os.path.isdir com prazo — pasta de rede fora do ar não trava a busca."""
    res = {}
    t = threading.Thread(target=lambda: res.update(ok=os.path.isdir(caminho)), daemon=True)
    t.start()
    t.join(prazo)
    return bool(res.get("ok"))


def raizes() -> list:
    achadas = []
    for cam in RAIZES:
        if _isdir_prazo(cam):
            achadas.append(cam)
            continue
        if cam.startswith("G:\\") and os.name == "nt":          # Drive montado em outra letra
            for letra in "HIJKLMNOPQRSTUVWYZDEF":
                alt = letra + ":" + cam[2:]
                if os.path.isdir(letra + ":\\") and _isdir_prazo(alt, 3.0):
                    achadas.append(alt)
                    break
    return achadas


def _V():
    from .producao import motor
    motor.carregar()
    V = motor._S.get("V")
    if V is None:
        raise RuntimeError(motor._S.get("erro") or "Não consegui carregar o módulo de validação.")
    return V


def obras_de(texto: str) -> list:
    return [o.strip().upper() for o in re.split(r"[,;\s]+", str(texto or "")) if o.strip()]


class _Cancelado(Exception):
    pass


_GER = {"n": 0}   # V352: cada busca tem um número; Cancelar troca o número e a busca antiga é descartada


def buscar(texto: str, completa: bool = False) -> dict:
    obras = obras_de(texto)
    if not obras:
        return {"ok": False, "erro": "Digite a obra / sub-trecho (ex.: 2001-7-70)."}
    with _lock:
        if _E["rodando"]:
            return {"ok": False, "erro": "Já tem uma busca em andamento."}
        _GER["n"] += 1
        meu = _GER["n"]
        _E.update(rodando=True, cancelada=False, msg=f"Procurando {', '.join(obras)}…", achados=[], nao=[], outros=[], erro="", raizes=[])

    def vivo():
        return _GER["n"] == meu

    def prog(m):
        if not vivo():
            raise _Cancelado()
        _E.update(msg=str(m))

    def corre():
        try:
            rz = raizes()
            if not vivo():
                return
            _E["raizes"] = rz
            if not rz:
                raise RuntimeError("Este computador não acessa nenhuma das pastas raiz (PCP-REDE\\PPCPM "
                                   "ou LIBERAÇÕES FOCCO). Confira o Google Drive e a rede.")
            V = _V()
            achados, nao = V.buscar_dbfs_por_obra(rz, obras, busca_completa=bool(completa), progresso=prog)
            if not vivo():
                return
            achados = [str(a) for a in (achados or [])]
            # V349: obra com os dois desenhos (_L1 e _L2) traz os dois arquivos, em ordem (L1, L2)
            _E["achados"] = sorted({a for a in achados if a.lower().endswith(".csv")}, key=lambda x: os.path.basename(x).upper())
            _E["outros"] = [os.path.basename(a) for a in achados if not a.lower().endswith(".csv")]
            _E["nao"] = list(nao or [])
            _E["msg"] = f"{len(_E['achados'])} arquivo(s) CSV encontrado(s)."
        except _Cancelado:
            pass
        except Exception as e:
            if vivo():
                _E["erro"] = str(e) or e.__class__.__name__
        finally:
            if vivo():
                _E["rodando"] = False

    threading.Thread(target=corre, daemon=True).start()
    return {"ok": True}


def cancelar() -> dict:
    """V352: Cancelar — a busca em andamento é abandonada na hora (o resultado dela é descartado)."""
    with _lock:
        _GER["n"] += 1
        _E.update(rodando=False, cancelada=True, msg="Busca cancelada.", achados=[], nao=[], outros=[], erro="")
    return {"ok": True}


def estado() -> dict:
    return {"ok": True, "rodando": _E["rodando"], "cancelada": bool(_E.get("cancelada")), "msg": _E["msg"], "erro": _E["erro"], "nao": _E["nao"],
            "outros": _E["outros"], "raizes": _E["raizes"],
            "achados": [{"caminho": a, "nome": os.path.basename(a)} for a in _E["achados"]]}
