"""V357 — Ponte Focco pelo PC (opção 1, aprovada pelo TI em 07/12/2026).

O PPCPM instalado no PC do Wadson abre o pro-consulta do mesmo jeito que o Claude
abre (servidor MCP local, por stdio) e chama a ferramenta consultar_sql com o
relatório "Necessidades Líquidas do Pedido de Venda - Comprados".

- Usa a configuração do pro-consulta que já está neste PC (Claude Desktop). Nenhuma
  senha ou chave fica no código nem passa pelo sistema: o pro-consulta usa o acesso
  da pessoa deste PC, e continua valendo o painel de acessos dele.
- Só roda no próprio computador (rota /api/pc/, local).
- Sem PowerShell: o processo é aberto direto, sem janela.
"""
import csv
import glob
import io
import json
import os
import queue
import re
import shutil
import subprocess
import threading
import time

from .config import PASTA_DADOS

COLS = ['OBRA', 'SUB TRECHO', 'GRP LIC', 'MARCA', 'CLASS ITEM NIV 3', 'CLASS ITEM NIV 4',
        'COD ITEM', 'DESC TECNICA', 'UM', 'QTDE CORRIGIDA']

SQL = """SELECT F3IGI_RET_CONF(m1.ID,'OBRA') OBRA, REPLACE(F3IGI_RET_CONF(m1.ID,'SUB_TRECHO'),'-','_') SUB_TRECHO, F3IGI_RET_CONF(m1.ID,'GRP_LIC') GRP_LIC, F3IGI_RET_CONF(m1.ID,'MARCA') MARCA, RETORNA_DESC_CLAS_ITEM(en.GRP_CLAS_ID,3,1) N3, RETORNA_DESC_CLAS_ITEM(en.GRP_CLAS_ID,4,1) N4, t1.COD_ITEM, t1.DESC_TECNICA, u.COD_UNID_MED UM, SUM(es.QTDE_CORRIGIDA*ip.QTDE) QTDE_CORRIGIDA
FROM TITENS_COMPL_PDV c, TITENS_PDV ip, TPEDIDOS_VENDA p, TITENS_COMERCIAL cm, TITENS_EMPR e, TITENS_ENGENHARIA en, F3IGI_RETORNA_ESTRUTURA es, TITENS_EMPR e1, TITENS t1, TITENS_ENGENHARIA en1, TMASC_ITEM m1, TITENS_ESTOQUE est, TUNID_MED u
WHERE ip.ID = c.ITPDV_ID AND m1.ID(+) = ip.TMASC_ITEM_ID AND cm.ID = ip.ITCM_ID AND p.ID = ip.PDV_ID AND e.ID = cm.ITEMPR_ID AND e.ID = en.ITEMPR_ID AND t1.ID = e1.ITEM_ID AND e1.ID = en1.ITEMPR_ID AND u.ID = est.UNID_MED_ID AND e1.ID = est.ITEMPR_ID AND c.IS_PAI = 0 AND p.NUM_PEDIDO LIKE '{obra}%' AND F3IGI_RET_CONF(m1.ID,'OBRA') = '{obra}' AND F3IGI_RET_CONF(m1.ID,'SUB_TRECHO') = '{sub}' AND es.ITEMPR_ID_ORIG = e.ID AND es.TMASC_ITEM_ID_ORIG = ip.TMASC_ITEM_ID AND es.ITEMPR_ID = e1.ID AND en.TP_ITEM = 'F' AND en1.TP_ITEM = 'C'
GROUP BY F3IGI_RET_CONF(m1.ID,'OBRA'), REPLACE(F3IGI_RET_CONF(m1.ID,'SUB_TRECHO'),'-','_'), F3IGI_RET_CONF(m1.ID,'GRP_LIC'), F3IGI_RET_CONF(m1.ID,'MARCA'), RETORNA_DESC_CLAS_ITEM(en.GRP_CLAS_ID,3,1), RETORNA_DESC_CLAS_ITEM(en.GRP_CLAS_ID,4,1), t1.COD_ITEM, t1.DESC_TECNICA, u.COD_UNID_MED ORDER BY 3,4,7,5,6,8,9,2,1 OFFSET {ini} ROWS FETCH NEXT {lote} ROWS ONLY"""

LOTE = 120   # V361: o pro-consulta entrega no máximo 300 linhas / 30 KB por consulta → busca em partes
_RE_OBRA = re.compile(r"^\d{1,6}$")
_RE_SUB = re.compile(r"^[0-9A-Za-z]{1,8}-[0-9A-Za-z]{1,8}$")
_lock = threading.Lock()
_ULT = {"quando": "", "ok": None, "msg": ""}
LOG = PASTA_DADOS / "ponte_focco.log"


def _log(txt: str) -> None:
    try:
        PASTA_DADOS.mkdir(parents=True, exist_ok=True)
        antigo = LOG.read_text(encoding="utf-8", errors="replace")[-20000:] if LOG.exists() else ""
        LOG.write_text(antigo + time.strftime("%d/%m/%Y %H:%M:%S ") + txt.rstrip() + "\n", encoding="utf-8")
    except Exception:
        pass


def _norm(s) -> str:
    return re.sub(r"[^a-z0-9]", "", str(s or "").lower())


# ---------- achar como o pro-consulta é aberto neste PC ----------
def _pastas_claude() -> list:
    out = []
    ap = os.environ.get("APPDATA")
    if ap:
        out.append(os.path.join(ap, "Claude"))
    la = os.environ.get("LOCALAPPDATA")
    if la:   # Claude instalado pela loja (MSIX)
        out += glob.glob(os.path.join(la, "Packages", "Claude_*", "LocalCache", "Roaming", "Claude"))
    return [p for p in out if os.path.isdir(p)]


def _subst(v: str, base: str, uc: dict) -> str:
    v = str(v)
    v = v.replace("${__dirname}", base).replace("${HOME}", os.path.expanduser("~"))
    v = v.replace("${DOCUMENTS}", os.path.join(os.path.expanduser("~"), "Documents"))
    v = v.replace("${DESKTOP}", os.path.join(os.path.expanduser("~"), "Desktop"))
    v = v.replace("${pathSeparator}", os.sep).replace("${/}", os.sep)
    return re.sub(r"\$\{user_config\.([^}]+)\}", lambda m: str(uc.get(m.group(1), "")), v)


def achar() -> dict:
    """Devolve {command, args, env, fonte} ou {erro}. env nunca sai daqui para a tela."""
    manual = PASTA_DADOS / "ponte_focco.json"   # opcional: {"command": "...", "args": [...]}
    if manual.exists():
        try:
            d = json.loads(manual.read_text(encoding="utf-8"))
            if d.get("command"):
                return {"command": d["command"], "args": list(d.get("args") or []), "env": dict(d.get("env") or {}), "cwd": d.get("cwd"), "fonte": str(manual)}
        except Exception as e:
            return {"erro": "ponte_focco.json inválido: %s" % e}
    for pasta in _pastas_claude():
        cfg = os.path.join(pasta, "claude_desktop_config.json")
        if os.path.isfile(cfg):
            try:
                srv = (json.load(open(cfg, encoding="utf-8")).get("mcpServers") or {})
                for nome, d in srv.items():
                    if "proconsulta" in _norm(nome) and d.get("command"):
                        return {"command": d["command"], "args": list(d.get("args") or []), "env": dict(d.get("env") or {}), "cwd": d.get("cwd"), "fonte": "Claude Desktop (configuração)"}
            except Exception:
                pass
        ext = os.path.join(pasta, "Claude Extensions")
        for man in glob.glob(os.path.join(ext, "*", "manifest.json")):
            try:
                m = json.load(open(man, encoding="utf-8"))
            except Exception:
                continue
            if "proconsulta" not in _norm(m.get("name")) + _norm(m.get("display_name")):
                continue
            base = os.path.dirname(man)
            uc = {}
            sets = os.path.join(pasta, "Claude Extensions Settings", os.path.basename(base) + ".json")
            if os.path.isfile(sets):
                try:
                    uc = json.load(open(sets, encoding="utf-8")).get("userConfig") or {}
                except Exception:
                    uc = {}
            for k, d in ((m.get("user_config") or {}).items()):
                if k not in uc and isinstance(d, dict) and "default" in d:
                    uc[k] = d["default"]
            mc = ((m.get("server") or {}).get("mcp_config") or {})
            if not mc.get("command"):
                continue
            return {"command": _subst(mc["command"], base, uc), "args": [_subst(a, base, uc) for a in (mc.get("args") or [])],
                    "env": {k: _subst(v, base, uc) for k, v in (mc.get("env") or {}).items()}, "cwd": base, "fonte": "Claude Desktop (extensão)"}
    return {"erro": "Não achei o pro-consulta neste PC (Claude Desktop)."}


# ---------- V396: mensagens em português + nova tentativa quando a conexão cai ----------
_PASSAGEIRO = re.compile(r"stream ended|before the remote server answered|ECONNRESET|socket hang up|fetch failed|"
                         r"timed? ?out|ETIMEDOUT|EPIPE|\b50[234]\b|Bad Gateway|Service Unavailable|Gateway Timeout|"
                         r"não respondeu a tempo|fechou antes de responder", re.I)


def traduzir(msg) -> str:
    """Troca as mensagens técnicas em inglês (mcp-remote / rede / Oracle) por mensagens em português."""
    m = str(msg or "").strip()
    if not m:
        return "Erro desconhecido ao consultar o Focco."
    if re.search(r"stream ended|before the remote server answered|ECONNRESET|socket hang up|EPIPE", m, re.I):
        return "A conexão com o servidor do Focco caiu antes da resposta."
    if re.search(r"timed? ?out|ETIMEDOUT|Gateway Timeout|\b504\b", m, re.I):
        return "O servidor do Focco demorou demais para responder."
    if re.search(r"ECONNREFUSED|ENOTFOUND|EHOSTUNREACH|fetch failed|connect", m, re.I):
        return "Não consegui conectar ao servidor do Focco (rede da empresa). Confira se o PC está na rede."
    if re.search(r"\b50[23]\b|Bad Gateway|Service Unavailable", m, re.I):
        return "O servidor do Focco está indisponível no momento."
    if re.search(r"\b40[13]\b|unauthori[sz]ed|forbidden|permission denied|access denied", m, re.I):
        return "Acesso negado no Focco para este usuário. Fale com o TI."
    o = re.search(r"ORA-\d{5}", m)
    if o:
        return "Erro no banco do Focco (%s)." % o.group(0)
    if re.search(r"[áàâãéêíóôõúç]", m, re.I) or re.search(r"\b(não|nao|erro|consulta|relatório)\b", m, re.I):
        return m   # já está em português
    return "Erro na comunicação com o Focco. Tente de novo em instantes."


def _chamar_tentando(sql: str, max_linhas: int, tentativas: int = 3) -> str:
    """Repete a consulta (até 3 vezes) quando a conexão com o Focco cai no meio — erro passageiro de rede."""
    for n in range(1, tentativas + 1):
        try:
            return _chamar(sql, max_linhas)
        except Exception as e:
            if n >= tentativas or not _PASSAGEIRO.search(str(e)):
                raise
            _log("nova tentativa %d/%d após: %s" % (n + 1, tentativas, e))
            time.sleep(3 * n)


# ---------- cliente MCP (stdio, JSON por linha) ----------
def _chamar(sql: str, max_linhas: int = 5000, prazo: float = 240.0) -> str:
    c = achar()
    if c.get("erro"):
        raise RuntimeError(c["erro"])
    cmd = c["command"]
    achado = shutil.which(cmd) or cmd
    env = dict(os.environ)
    env.update({k: str(v) for k, v in (c.get("env") or {}).items()})
    flags = 0x08000000 if os.name == "nt" else 0   # CREATE_NO_WINDOW
    cwd = c.get("cwd") if c.get("cwd") and os.path.isdir(c.get("cwd")) else None
    err = open(LOG.with_suffix(".stderr.log"), "w", encoding="utf-8", errors="replace") if PASTA_DADOS.exists() else subprocess.DEVNULL
    p = subprocess.Popen([achado] + c["args"], stdin=subprocess.PIPE, stdout=subprocess.PIPE, stderr=err,
                         env=env, cwd=cwd, creationflags=flags)
    fila: "queue.Queue" = queue.Queue()

    def ler():
        for linha in iter(p.stdout.readline, b""):
            fila.put(linha)
        fila.put(None)
    threading.Thread(target=ler, daemon=True).start()

    def enviar(o):
        p.stdin.write((json.dumps(o) + "\n").encode("utf-8"))
        p.stdin.flush()

    def esperar(i, ate):
        while True:
            resto = ate - time.time()
            if resto <= 0:
                raise RuntimeError("O pro-consulta não respondeu a tempo.")
            try:
                l = fila.get(timeout=resto)
            except queue.Empty:
                continue
            if l is None:
                raise RuntimeError("O pro-consulta fechou antes de responder (veja ponte_focco.stderr.log).")
            try:
                o = json.loads(l.decode("utf-8", "replace"))
            except Exception:
                continue
            if o.get("id") == i:
                if o.get("error"):
                    raise RuntimeError(str(o["error"].get("message") or o["error"]))
                return o.get("result") or {}
    try:
        fim = time.time() + prazo
        enviar({"jsonrpc": "2.0", "id": 1, "method": "initialize", "params": {
            "protocolVersion": "2025-06-18", "capabilities": {}, "clientInfo": {"name": "SISTEMA-PPCPM", "version": "1"}}})
        esperar(1, min(fim, time.time() + 120))
        enviar({"jsonrpc": "2.0", "method": "notifications/initialized"})
        enviar({"jsonrpc": "2.0", "id": 2, "method": "tools/call", "params": {
            "name": "consultar_sql", "arguments": {"sql": sql, "perfil": "focco", "max_linhas": max_linhas}}})
        r = esperar(2, fim)
        txt = "\n".join(str(x.get("text") or "") for x in (r.get("content") or []) if isinstance(x, dict))
        if r.get("isError"):
            raise RuntimeError(txt.strip()[:400] or "Erro no pro-consulta.")
        return txt
    finally:
        try:
            p.stdin.close()
        except Exception:
            pass
        try:
            if err is not subprocess.DEVNULL:
                err.close()
        except Exception:
            pass
        try:
            p.terminate()
            p.wait(5)
        except Exception:
            try:
                p.kill()
            except Exception:
                pass


def _num(v):
    try:
        f = float(str(v).replace(",", "."))
        return int(f) if f.is_integer() and "." not in str(v) else f
    except Exception:
        return v


def puxar(obra: str, sub: str) -> dict:
    """Roda o relatório no Focco e devolve as linhas no formato salvo no banco do app."""
    obra, sub = str(obra or "").strip(), str(sub or "").strip()
    if not _RE_OBRA.match(obra) or not _RE_SUB.match(sub):
        return {"ok": False, "msg": "Obra / sub-trecho inválido."}
    with _lock:
        t0 = time.time()
        linhas = []
        ini = 0
        while True:
            try:
                txt = _chamar_tentando(SQL.format(obra=obra, sub=sub, ini=ini, lote=LOTE), LOTE + 10)
            except Exception as e:
                _ULT.update(quando=time.strftime("%d/%m/%Y %H:%M:%S"), ok=False, msg=traduzir(e))
                _log("ERRO %s/%s: %s" % (obra, sub, e))
                return {"ok": False, "msg": traduzir(e)}
            corpo = txt.strip()
            if not corpo.upper().startswith("OBRA,"):
                msg = corpo.splitlines()[0][:300] if corpo else "Resposta vazia do pro-consulta."
                _ULT.update(quando=time.strftime("%d/%m/%Y %H:%M:%S"), ok=False, msg=msg)
                _log("ERRO %s/%s (a partir da linha %d): %s" % (obra, sub, ini, msg))
                return {"ok": False, "msg": traduzir(msg)}
            parte = []
            for r in csv.reader(io.StringIO(corpo)):
                if not r or r[0].upper() == "OBRA":
                    continue
                if len(r) != len(COLS) or not r[0].strip().isdigit():
                    break   # rodapé / aviso
                d = dict(zip(COLS, r))
                d["OBRA"] = _num(d["OBRA"])
                d["COD ITEM"] = _num(d["COD ITEM"])
                d["QTDE CORRIGIDA"] = float(str(d["QTDE CORRIGIDA"]).replace(",", ".") or 0)
                parte.append(d)
            linhas += parte
            if len(parte) < LOTE or ini > 50000:
                break
            ini += LOTE
        nome = nome_obra(obra) if linhas else ""   # V362: nome da obra (pasta "OF <obra> - <nome>")
        seg = round(time.time() - t0, 1)
        _ULT.update(quando=time.strftime("%d/%m/%Y %H:%M:%S"), ok=True, msg="%s/%s: %d linhas em %ss" % (obra, sub, len(linhas), seg))
        _log("OK %s/%s: %d linhas em %ss" % (obra, sub, len(linhas), seg))
        return {"ok": True, "linhas": linhas, "n": len(linhas), "soma": round(sum(x["QTDE CORRIGIDA"] for x in linhas), 6), "segundos": seg, "obra_nome": nome}


def limpar_nome(desc: str, obra: str) -> str:
    """'OBRA - PANNEMIX FORNECIMENTO DE ESTRUTURA - OF 2159' -> 'PANNEMIX FORNECIMENTO DE ESTRUTURA'."""
    d = re.sub(r"\s*-\s*OF\s*0*" + re.escape(str(obra)) + r"\s*$", "", str(desc or "").strip(), flags=re.I)
    d = re.sub(r"^OBRA\s*-\s*", "", d, flags=re.I)
    return re.sub(r"\s+", " ", d).strip(" -")


def nome_obra(obra: str) -> str:
    """V362: nome da obra no Focco (TPROJEART_PROJETOS_OBRA.DESCRICAO). Vazio se não achar."""
    obra = str(obra or "").strip()
    if not _RE_OBRA.match(obra):
        return ""
    try:
        txt = _chamar("SELECT DESCRICAO FROM TPROJEART_PROJETOS_OBRA WHERE CODIGO = %d" % int(obra), 5, 90).strip()
    except Exception as e:
        _log("nome da obra %s: %s" % (obra, e))
        return ""
    lin = [l for l in txt.splitlines() if l.strip()]
    if len(lin) < 2 or lin[0].strip().upper() != "DESCRICAO":
        return ""
    v = next(csv.reader(io.StringIO(lin[1])), [""])
    return limpar_nome(v[0] if v else "", obra)


def estado() -> dict:
    c = achar()
    return {"ok": not c.get("erro"), "fonte": c.get("fonte", ""), "erro": c.get("erro", ""),
            "comando": os.path.basename(str(c.get("command") or "")), "ultima": dict(_ULT)}


def testar() -> dict:
    t0 = time.time()
    try:
        txt = _chamar("SELECT COUNT(*) N FROM TUNID_MED", 5, 120)
        ok = txt.strip().upper().startswith("N")
        return {"ok": ok, "msg": ("Ponte funcionando: o Focco respondeu em %.1fs." % (time.time() - t0)) if ok else txt.strip()[:300]}
    except Exception as e:
        return {"ok": False, "msg": traduzir(e)}


# ---------------------------------------------------------------------------
# V389 — "Relatório Situação das Ordens (Apontamento)" (relatório dinâmico 6655 do
# Focco) por PACOTE, sem filtro em FINAL (o usuário tira o "0,1" na tela do Focco).
# Mesmos blocos, ligações e fórmulas do relatório dinâmico; usado na aba
# Gerenciamento de roteiro - ERP > Buscar relatório.
COLS_SIT = ['PACOTE', 'TP ORD', 'OBRA', 'SUB TRECHO', 'MARCA', 'NUM ORDEM', 'DESENHO', 'COD ITEM', 'ID', 'SEQ',
            'COD OPER', 'DESCR OPER', 'QTDE OF', 'QTDE APONT', 'DT APONT', 'PESO UNIT', 'PESO APONT', 'FINAL']
SQL_SIT = """SELECT o.NUM_LOTE_PRO PACOTE, o.TIPO_ORDEM TP_ORD, F3IGI_RET_CONF(m.ID,'OBRA') OBRA, F3IGI_RET_CONF(m.ID,'SUB_TRECHO') SUB_TRECHO, F3IGI_RET_CONF(m.ID,'MARCA') MARCA, o.NUM_ORDEM, PROJEART_COM_CONF_EXPEDICAO.GET_COD_DESENHO(F3IGI_RET_CONF(m.ID,'DESENHO')) DESENHO, t.COD_ITEM, m.ID, r.SEQ, op.COD_OPERACAO COD_OPER, op.DESCRICAO DESCR_OPER, o.QTDE QTDE_OF, NVL((SELECT SUM(QUANTIDADE) FROM TORDENS_MOVTO WHERE TORDEN_ROT_ID = r.ID),0) QTDE_APONT, (SELECT MAX(DT_APONT) FROM TORDENS_MOVTO WHERE TORDEN_ROT_ID = r.ID) DT_APONT, NVL(ec.PESO_LIQ,en.PESO_LIQ) PESO_UNIT, NVL((SELECT SUM(QUANTIDADE) FROM TORDENS_MOVTO WHERE TORDEN_ROT_ID = r.ID),0)*NVL(NVL(ec.PESO_LIQ,en.PESO_LIQ),0) PESO_APONT, r.FINAL
FROM TORDENS o, TORDENS_ROT r, TOPERACAO op, TITENS_PLANEJAMENTO pl, TITENS_EMPR e, TITENS t, TITENS_ENGENHARIA en, TMASC_ITEM m, TITENS_ENG_CONF ec
WHERE o.EMPR_ID = 1 AND o.NUM_LOTE_PRO = {pacote} AND r.ORDEM_ID = o.ID AND op.ID = r.OPERACAO_ID AND pl.ID = o.ITPL_ID AND e.ID = pl.ITEMPR_ID AND en.ITEMPR_ID = e.ID AND t.ID = e.ITEM_ID AND m.ID(+) = o.TMASC_ITEM_ID AND ec.TMASC_ITEM_ID(+) = m.ID
ORDER BY o.NUM_ORDEM, r.SEQ, r.ID OFFSET {ini} ROWS FETCH NEXT {lote} ROWS ONLY"""
LOTE_SIT = 100   # MARCA pode vir longa ("VCX402, VCX403, ...") — partes menores para caber nos 30 KB
_RE_PACOTE = re.compile(r"^\d{1,6}$")
_NUMS_SIT = ('PACOTE', 'OBRA', 'NUM ORDEM', 'ID', 'SEQ', 'COD OPER', 'QTDE OF', 'QTDE APONT', 'PESO UNIT', 'PESO APONT')


def _puxar_situacao_uma(pacote: str) -> dict:
    """Uma puxada do Relatório Situação das Ordens (Apontamento) de um pacote, todas as linhas (FINAL sem filtro)."""
    pacote = str(pacote or "").strip()
    if not _RE_PACOTE.match(pacote):
        return {"ok": False, "msg": "Pacote inválido."}
    with _lock:
        t0 = time.time()
        linhas, ini = [], 0
        while True:
            try:
                txt = _chamar_tentando(SQL_SIT.format(pacote=int(pacote), ini=ini, lote=LOTE_SIT), LOTE_SIT + 10)
            except Exception as e:
                _ULT.update(quando=time.strftime("%d/%m/%Y %H:%M:%S"), ok=False, msg=traduzir(e))
                _log("ERRO pacote %s: %s" % (pacote, e))
                return {"ok": False, "msg": traduzir(e)}
            corpo = txt.strip()
            if not corpo.upper().startswith("PACOTE,"):
                msg = corpo.splitlines()[0][:300] if corpo else "Resposta vazia do pro-consulta."
                _ULT.update(quando=time.strftime("%d/%m/%Y %H:%M:%S"), ok=False, msg=msg)
                _log("ERRO pacote %s (a partir da linha %d): %s" % (pacote, ini, msg))
                return {"ok": False, "msg": traduzir(msg)}
            parte = []
            for r in csv.reader(io.StringIO(corpo)):
                if not r or r[0].upper() == "PACOTE":
                    continue
                if len(r) != len(COLS_SIT) or not r[0].strip().isdigit():
                    break   # rodapé / aviso
                d = dict(zip(COLS_SIT, [c if c != "" else None for c in r]))
                for k in _NUMS_SIT:
                    if d[k] is not None:
                        d[k] = _num(d[k])
                d["FINAL"] = "SIM" if str(d["FINAL"] or "0").strip() == "1" else "NAO"
                parte.append(d)
            linhas += parte
            if len(parte) < LOTE_SIT or ini > 60000:
                break
            ini += LOTE_SIT
        seg = round(time.time() - t0, 1)
        _ULT.update(quando=time.strftime("%d/%m/%Y %H:%M:%S"), ok=True, msg="pacote %s: %d linhas em %ss" % (pacote, len(linhas), seg))
        _log("OK pacote %s (Situação das Ordens): %d linhas em %ss" % (pacote, len(linhas), seg))
        return {"ok": True, "linhas": linhas, "n": len(linhas), "segundos": seg}


# V398: conferência — conta no próprio Focco (mesmas tabelas e ligações do relatório) quantas operações e
# ordens o pacote tem e compara com o que foi puxado. Se não bater, puxa de novo; se continuar diferente, dá erro.
SQL_SIT_CONTA = """SELECT COUNT(*) OPERACOES, COUNT(DISTINCT o.NUM_ORDEM) ORDENS
FROM TORDENS o, TORDENS_ROT r, TOPERACAO op, TITENS_PLANEJAMENTO pl, TITENS_EMPR e, TITENS t, TITENS_ENGENHARIA en, TMASC_ITEM m, TITENS_ENG_CONF ec
WHERE o.EMPR_ID = 1 AND o.NUM_LOTE_PRO = {pacote} AND r.ORDEM_ID = o.ID AND op.ID = r.OPERACAO_ID AND pl.ID = o.ITPL_ID AND e.ID = pl.ITEMPR_ID AND en.ITEMPR_ID = e.ID AND t.ID = e.ITEM_ID AND m.ID(+) = o.TMASC_ITEM_ID AND ec.TMASC_ITEM_ID(+) = m.ID"""


def _contar_situacao(pacote: str):
    txt = _chamar_tentando(SQL_SIT_CONTA.format(pacote=int(pacote)), 5)
    for r in csv.reader(io.StringIO(txt.strip())):
        if len(r) >= 2 and r[0].strip().isdigit():
            return int(r[0]), int(r[1])
    raise RuntimeError("Não consegui conferir o total de linhas do pacote no Focco.")


def puxar_situacao(pacote: str) -> dict:
    """Relatório Situação das Ordens (Apontamento) do pacote, conferido contra a contagem do próprio Focco."""
    ult = None
    for tentativa in (1, 2):
        r = _puxar_situacao_uma(pacote)
        if not r.get("ok"):
            return r
        try:
            with _lock:
                tot_op, tot_ord = _contar_situacao(pacote)
        except Exception as e:
            _log("ERRO conferência pacote %s: %s" % (pacote, e))
            return {"ok": False, "msg": traduzir(e)}
        linhas = r["linhas"]
        chaves = {(l.get("NUM ORDEM"), l.get("SEQ"), l.get("ID"), l.get("COD OPER")) for l in linhas}
        ordens = {l.get("NUM ORDEM") for l in linhas}
        conf = {"operacoes_focco": tot_op, "ordens_focco": tot_ord, "operacoes": len(linhas), "ordens": len(ordens),
                "repetidas": len(linhas) - len(chaves)}
        conf["ok"] = tot_op == len(linhas) and tot_ord == len(ordens) and conf["repetidas"] == 0
        _log("conferência pacote %s: %d/%d operações, %d/%d ordens, %d repetidas" % (
            pacote, len(linhas), tot_op, len(ordens), tot_ord, conf["repetidas"]))
        r["conferencia"] = conf
        if conf["ok"]:
            return r
        ult = conf
    return {"ok": False, "conferencia": ult,
            "msg": "O relatório veio incompleto: %d de %d operações e %d de %d ordens do pacote. Tente de novo em instantes." % (
                ult["operacoes"], ult["operacoes_focco"], ult["ordens"], ult["ordens_focco"])}


# ---------------------------------------------------------------------------
# V399 — "Relatório de Ordens Liberadas x Demandas" (relatório dinâmico 7002 do Focco) por PACOTE,
# SEM os filtros que vêm preenchidos no Focco (FINAL = 0,1 e UM = KG). Mesmos blocos, ligações e campos;
# usado na aba Gerar relatórios das ordens > Buscar relatório. NOME TRECHO sai vazio (no Focco também sai
# vazio e a função F3IGI_RET_DESC_TRECHO não é liberada para o usuário de consulta).
COLS_LIB = ['PLANEJADOR', 'PACOTE', 'OBRA', 'NOME TRECHO', 'SUB TRECHO', 'POSICAO', 'GRP LIC', 'MARCA', 'ESP', 'LARG', 'COMP',
            'DESENHO', 'NOME PERFIL', 'ORDEM', 'COD ITEM', 'MASCARA', 'QTDE OF', 'COD ITEM DEMANDA', 'DESC TECNICA DEMANDA',
            'COD ALMOX DEM', 'QTDE DEM UNIT', 'QTDE DEMANDA', 'UM', 'ALMOX CONSUMO', 'TCAD EST ITE ID', 'DEMANDA ID']
_FROM_LIB = """FROM TORDENS o, TITENS_PLANEJAMENTO pl, TITENS_EMPR e, TITENS t, TDEMANDAS d, TITENS_PLANEJAMENTO pl1, TITENS_EMPR e1, TITENS t1, TALMOXARIFADOS a, TITENS_ESTOQUE ie, TITENS_ESTOQUE ie1, TALMOXARIFADOS a1, TITENS_ENGENHARIA en, TITENS_ENGENHARIA en1, TFUNCIONARIOS f, TMASC_ITEM m, TCAD_EST_ITE ce, TUNID_MED u, TITENS_SUPRIMENTOS s, TITENS_SUPRIMENTOS_ESP se
WHERE o.EMPR_ID = 1 AND o.NUM_LOTE_PRO = {pacote}
AND m.ID(+) = o.TMASC_ITEM_ID AND f.ID(+) = o.FUNC_ID AND pl.ID = o.ITPL_ID AND e.ID = pl.ITEMPR_ID AND t.ID = e.ITEM_ID
AND ce.ID(+) = d.TCAD_EST_ITE_ID AND o.ID = d.ORDEM_ID AND pl1.ID = d.ITPL_ID AND a.ID = d.ALMOX_ID AND e1.ID = pl1.ITEMPR_ID AND t1.ID = e1.ITEM_ID
AND e.ID = ie.ITEMPR_ID AND u.ID = ie1.UNID_MED_ID AND e1.ID = ie1.ITEMPR_ID AND a1.ID = ie1.ALMOX_ID
AND e.ID = en.ITEMPR_ID AND e1.ID = en1.ITEMPR_ID AND e1.ID = s.ITEMPR_ID AND s.ID = se.ESPECIAL_ID(+)"""
SQL_LIB = """SELECT f.COD_FUNC||'-'||f.NOME PLANEJADOR, o.NUM_LOTE_PRO PACOTE, F3IGI_RET_CONF(m.ID,'OBRA') OBRA, NULL NOME_TRECHO, REPLACE(F3IGI_RET_CONF(m.ID,'SUB_TRECHO'),'-','_') SUB_TRECHO, F3IGI_RET_CONF(m.ID,'POSICAO') POSICAO, F3IGI_RET_CONF(o.TMASC_ITEM_ID,'GRP_LIC') GRP_LIC, F3IGI_RET_CONF(m.ID,'MARCA') MARCA, F3IGI_RET_CONF(m.ID,'ESP') ESP, F3IGI_RET_CONF(m.ID,'LARG') LARG, F3IGI_RET_CONF(m.ID,'COMP') COMP, PROJEART_COM_CONF_EXPEDICAO.GET_COD_DESENHO(F3IGI_RET_CONF(m.ID,'DESENHO')) DESENHO, F3IGI_RET_CONF(m.ID,'NOME_PERFIL') NOME_PERFIL, o.NUM_ORDEM ORDEM, t.COD_ITEM, m.MASCARA, o.QTDE QTDE_OF, t1.COD_ITEM COD_ITEM_DEMANDA, t1.DESC_TECNICA DESC_TECNICA_DEMANDA, a.COD_ALMOX COD_ALMOX_DEM, ce.QTDE QTDE_DEM_UNIT, d.QTDE QTDE_DEMANDA, u.COD_UNID_MED UM, se.ALMOX_CONSUMO, d.TCAD_EST_ITE_ID, d.ID DEMANDA_ID
""" + _FROM_LIB + """
ORDER BY d.ID, ie.ID, ie1.ID, se.ID OFFSET {ini} ROWS FETCH NEXT {lote} ROWS ONLY"""
SQL_LIB_CONTA = "SELECT COUNT(*) LINHAS, COUNT(DISTINCT o.NUM_ORDEM) ORDENS\n" + _FROM_LIB
LOTE_LIB = 50   # a MASCARA é longa (~250 caracteres) — partes menores para caber no limite de cada consulta
_RE_NUM_FOCCO = re.compile(r"^-?(0|[1-9]\d*)(\.\d+)?$")


def _como_focco(v):
    """O "Gera Excel" do Focco grava como número o que tem cara de número (1017, 12.7, -273); o resto fica texto."""
    if v is None or v == "":
        return None
    if _RE_NUM_FOCCO.match(v) and len(v) < 16:
        f = float(v)
        return int(f) if f.is_integer() and "." not in v else f
    return v


def _puxar_liberadas_uma(pacote: str) -> dict:
    with _lock:
        t0 = time.time()
        linhas, ini = [], 0
        while True:
            try:
                txt = _chamar_tentando(SQL_LIB.format(pacote=int(pacote), ini=ini, lote=LOTE_LIB), LOTE_LIB + 10)
            except Exception as e:
                _ULT.update(quando=time.strftime("%d/%m/%Y %H:%M:%S"), ok=False, msg=traduzir(e))
                _log("ERRO liberadas pacote %s: %s" % (pacote, e))
                return {"ok": False, "msg": traduzir(e)}
            corpo = txt.strip()
            if not corpo.upper().startswith("PLANEJADOR,"):
                msg = corpo.splitlines()[0][:300] if corpo else "Resposta vazia do pro-consulta."
                _log("ERRO liberadas pacote %s (a partir da linha %d): %s" % (pacote, ini, msg))
                return {"ok": False, "msg": traduzir(msg)}
            parte = []
            for r in csv.reader(io.StringIO(corpo)):
                if not r or r[0].upper() == "PLANEJADOR":
                    continue
                if len(r) != len(COLS_LIB) or not r[1].strip().isdigit():
                    break   # rodapé / aviso
                parte.append(dict(zip(COLS_LIB, [_como_focco(c) for c in r])))
            linhas += parte
            if len(parte) < LOTE_LIB or ini > 60000:
                break
            ini += LOTE_LIB
        seg = round(time.time() - t0, 1)
        _ULT.update(quando=time.strftime("%d/%m/%Y %H:%M:%S"), ok=True, msg="liberadas pacote %s: %d linhas em %ss" % (pacote, len(linhas), seg))
        _log("OK pacote %s (Ordens Liberadas x Demandas): %d linhas em %ss" % (pacote, len(linhas), seg))
        return {"ok": True, "linhas": linhas, "n": len(linhas), "segundos": seg}


def puxar_liberadas(pacote: str) -> dict:
    """Relatório de Ordens Liberadas x Demandas do pacote, conferido contra a contagem do próprio Focco."""
    pacote = str(pacote or "").strip()
    if not _RE_PACOTE.match(pacote):
        return {"ok": False, "msg": "Pacote inválido."}
    ult = None
    for tentativa in (1, 2):
        r = _puxar_liberadas_uma(pacote)
        if not r.get("ok"):
            return r
        try:
            with _lock:
                txt = _chamar_tentando(SQL_LIB_CONTA.format(pacote=int(pacote)), 5)
            tot = next(((int(x[0]), int(x[1])) for x in csv.reader(io.StringIO(txt.strip())) if len(x) >= 2 and x[0].strip().isdigit()), None)
            if not tot:
                raise RuntimeError("Não consegui conferir o total de linhas do pacote no Focco.")
        except Exception as e:
            _log("ERRO conferência liberadas pacote %s: %s" % (pacote, e))
            return {"ok": False, "msg": traduzir(e)}
        linhas = r["linhas"]
        ordens = {l.get("ORDEM") for l in linhas}
        ids = {l.get("DEMANDA ID") for l in linhas}
        conf = {"linhas_focco": tot[0], "ordens_focco": tot[1], "linhas": len(linhas), "ordens": len(ordens),
                "repetidas": len(linhas) - len(ids)}
        conf["ok"] = tot[0] == len(linhas) and tot[1] == len(ordens) and conf["repetidas"] == 0
        _log("conferência liberadas pacote %s: %d/%d linhas, %d/%d ordens, %d repetidas" % (
            pacote, len(linhas), tot[0], len(ordens), tot[1], conf["repetidas"]))
        r["conferencia"] = conf
        if conf["ok"]:
            return r
        ult = conf
    return {"ok": False, "conferencia": ult,
            "msg": "O relatório veio incompleto: %d de %d linhas e %d de %d ordens do pacote. Tente de novo em instantes." % (
                ult["linhas"], ult["linhas_focco"], ult["ordens"], ult["ordens_focco"])}
