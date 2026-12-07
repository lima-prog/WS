"""V362 — Análise DBF x Focco: Exportar Excel salva direto na pasta da obra.

Pasta fixa (definida pelo Wadson em 07/12/2026):
  G:\\...\\PCP-REDE\\PPCPM\\18. FOCCO ERP\\04. GO LIVE\\02. Validação Peso LIC x POSIÇÕES
Dentro dela, cada obra tem a pasta "OF <obra> - <NOME DA OBRA>".

Regras:
- Se a pasta da obra não existe, a tela pergunta (Continuar / Cancelar) e só cria com o "sim" do usuário.
- Se já existe um relatório de validação daquele OF-trecho dentro da pasta da obra, NÃO salva de novo:
  a obra já foi validada. Para refazer, apaga o relatório que está lá.
- Nunca sobrescreve arquivo. Só no próprio computador (rota /api/pc/, local).
"""
import os
import re
import threading

RAIZ = "G:\\.shortcut-targets-by-id\\1QJ57NfcTjhvbinkho-hL7zV2UPrjgZ4d\\PCP-REDE\\PPCPM\\18. FOCCO ERP\\04. GO LIVE\\02. Validação Peso LIC x POSIÇÕES"
RAIZ = os.environ.get("PPCPM_VALID_RAIZ") or RAIZ   # (só para teste)
_RE_OF = re.compile(r"^(\d{3,6})-(\d{1,4})-(\d{1,4})$")
_INVALIDO = re.compile(r'[\\/:*?"<>|\x00-\x1f]+')


def _isdir_prazo(caminho: str, prazo: float = 6.0) -> bool:
    res = {}
    t = threading.Thread(target=lambda: res.update(ok=os.path.isdir(caminho)), daemon=True)
    t.start()
    t.join(prazo)
    return bool(res.get("ok"))


def raiz() -> str:
    if _isdir_prazo(RAIZ):
        return RAIZ
    if os.name == "nt":   # Google Drive montado em outra letra neste PC
        for letra in "HIJKLMNOPQRSTUVWYZDEF":
            alt = letra + ":" + RAIZ[2:]
            if _isdir_prazo(alt, 2.0):
                return alt
    return ""


def _pasta_obra(base: str, obra: str) -> str:
    rx = re.compile(r"^OF\s*0*" + re.escape(str(int(obra))) + r"(\D|$)", re.I)
    achadas = sorted(n for n in os.listdir(base) if rx.match(n) and os.path.isdir(os.path.join(base, n)))
    return achadas[0] if achadas else ""


def _validacoes(pasta: str, of: str) -> list:
    """Relatórios de validação deste OF-trecho já salvos na pasta da obra (nome antigo FOCCO_PPCPM_OF-… ou do sistema)."""
    o, t, s = _RE_OF.match(of).groups()
    rx = re.compile(r"OF[-_ ]?0*" + o + r"[-_ ]0*" + t + r"[-_ ]0*" + s + r"(?!\d)", re.I)
    out = []
    for raiz_, _dirs, arqs in os.walk(pasta):
        for n in arqs:
            if rx.search(n) and "valida" in n.lower() and n.lower().endswith((".xlsx", ".xls", ".xlsm")) and not n.startswith("~$"):
                out.append(os.path.relpath(os.path.join(raiz_, n), pasta))
    return sorted(out)


def consultar(of: str) -> dict:
    of = str(of or "").strip()
    if not _RE_OF.match(of):
        return {"ok": False, "msg": "OF / trecho inválido: %s" % (of or "(vazio)")}
    base = raiz()
    if not base:
        return {"ok": True, "raiz": "", "msg": "A pasta de validação (Google Drive) não está acessível neste PC."}
    obra = of.split("-")[0]
    pasta = _pasta_obra(base, obra)
    return {"ok": True, "raiz": base, "pasta": pasta, "validacoes": _validacoes(os.path.join(base, pasta), of) if pasta else []}


def salvar(of: str, nome: str, conteudo: bytes, pasta_nova: str = "") -> dict:
    c = consultar(of)
    if not c.get("ok"):
        return c
    if not c.get("raiz"):
        return {"ok": False, "erro": "sem_raiz", "msg": c.get("msg")}
    if c.get("validacoes"):
        return {"ok": False, "erro": "ja_validada", "pasta": c["pasta"], "validacoes": c["validacoes"]}
    obra = str(int(of.split("-")[0]))
    criou = False
    pasta = c.get("pasta")
    if not pasta:
        pn = re.sub(r"\s+", " ", _INVALIDO.sub(" ", str(pasta_nova or ""))).strip(" .")
        if not pn:
            return {"ok": False, "erro": "sem_pasta"}
        if not re.match(r"^OF\s*0*" + obra + r"(\D|$)", pn, re.I):
            return {"ok": False, "erro": "nome_pasta", "msg": "O nome da pasta precisa começar com \"OF %s\"." % obra}
        pasta = pn[:150]
        os.makedirs(os.path.join(c["raiz"], pasta), exist_ok=True)
        criou = True
    arq = re.sub(r"\s+", " ", _INVALIDO.sub("_", str(nome or ""))).strip(" .")
    if not arq:
        return {"ok": False, "msg": "Nome do arquivo vazio."}
    if not arq.lower().endswith(".xlsx"):
        arq += ".xlsx"
    destino = os.path.join(c["raiz"], pasta, arq)
    if os.path.exists(destino):
        return {"ok": False, "erro": "ja_validada", "pasta": pasta, "validacoes": [arq]}
    if not conteudo or conteudo[:2] != b"PK":
        return {"ok": False, "msg": "O Excel gerado veio vazio."}
    with open(destino, "xb") as f:   # x = nunca sobrescreve
        f.write(conteudo)
    return {"ok": True, "caminho": destino, "pasta": pasta, "arquivo": arq, "criou": criou}
