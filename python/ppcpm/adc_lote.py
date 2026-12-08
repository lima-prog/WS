"""V368 — Tela inicial > A.D.C LOTE: o usuário digita/cola as obras do lote no sistema e o sistema grava na
"PLANILHA DE CONTROLE DE PACOTES ENTREGUES" (aba LIBERAÇÃO DE PCTS) no lugar de preencher a planilha na mão.

- KG PREP (coluna E) e KG ÑPREP (coluna F) saem da validação de peso da obra (Excel salvo em
  "02. Validação Peso LIC x POSIÇÕES\\OF <obra> - <nome>"): aba "Análise DBF × FOCCO", bloco POR GRUPO LIC,
  coluna C (Peso DBF). Cada Grupo LIC é PREP ou N PREP pela tabela SETOR abaixo (passada pelo Wadson em 08/12/2026).
- A planilha é editada célula a célula direto no XML (sem openpyxl): logo, filtros, cores, fórmulas, vínculo com o
  Artia e tudo mais ficam como estão. ANO - SEMANA (C) e DATA INICIO ARTIA (G) continuam com as fórmulas da planilha
  quando o usuário deixa em branco.
- Se a obra já está na planilha no mesmo lote, a linha é ATUALIZADA (só os campos preenchidos). Senão entra uma linha nova no fim.
- Antes de gravar, guarda um backup em dados_locais/backup_planilha_pacotes. Se o Excel estiver com a planilha aberta, avisa.
"""
from __future__ import annotations

import datetime as _dt
import os
import re
import shutil
import tempfile
import unicodedata
import zipfile
from xml.sax.saxutils import escape as _esc

from .config import PASTA_DADOS
from . import pacotes, validacao_pasta

SETOR = {
    "ACESSORIO ESCADA": "PREP", "ACESSORIOS": "PREP", "ACESSORIOS BARRA": "N PREP", "ACESSORIOS CSC": "N PREP",
    "ACESSORIOS JOIST": "N PREP", "ACESSORIOS JOIST PRENSA": "N PREP", "ACESSORIOS PARAFUSADOS": "N PREP",
    "ACESSORIOS PROJOIST": "N PREP", "ACESSORIOS PROJOIST PRENSA": "N PREP", "ACESSORIOS SOLDADOS": "PREP",
    "BANZO JOIST": "N PREP", "BANZO PROJOIST": "N PREP", "BOBINA ZIPADA": "N PREP", "C/CARTOLA": "PREP",
    "ESCADA": "PREP", "ESCADA DE LANCE": "PREP", "ESCADA DE MARINHEIRO": "PREP", "GUARDA CORPO": "PREP",
    "INSERTS": "PREP", "LANTERNIM": "PREP", "LINHA DE VIDA": "PREP", "PERFIL L JOIST": "N PREP",
    "PERFIL L PROJOIST": "N PREP", "PERFIL U JOIST": "N PREP", "PERFIL U PROJOIST": "N PREP", "PERFIL Z": "N PREP",
    "TELHAS": "N PREP", "TESOURA": "PREP", "VENEZIANA CSC": "N PREP", "VIGA MESTRA": "PREP",
    "VIGA/PILAR CAIXA": "PREP", "VIGA/PILAR ESPECIAL": "PREP", "VIGA/PILAR LAMINADO": "PREP",
    "VIGA/PILAR SOLDADO": "PREP", "VIGA/PILAR/SOLDADOS": "PREP",
}
COLS = "ABCDEFGH"
CAMPOS = ["lote", "of_trecho", "ano_semana", "peso_lic", "kg_prep", "kg_nprep", "data_inicio", "status"]
BACKUP = PASTA_DADOS / "backup_planilha_pacotes"
_RE_OF = re.compile(r"^\d{3,6}-\d{1,4}-\d{1,4}$")


def _norm(t) -> str:
    t = unicodedata.normalize("NFD", str(t or ""))
    return re.sub(r"\s+", " ", "".join(c for c in t if unicodedata.category(c) != "Mn").upper()).strip()


_SETOR_N = {_norm(k): v for k, v in SETOR.items()}


# ---------------- leitura simples de uma aba (.xlsx) ----------------
def _abas(z: zipfile.ZipFile) -> dict:
    wb = z.read("xl/workbook.xml").decode("utf-8")
    rels = z.read("xl/_rels/workbook.xml.rels").decode("utf-8")
    alvo = {}
    for m in re.finditer(r"<(?:[\w.-]+:)?Relationship\b([^>]*)>", rels):
        i = re.search(r'\sId="([^"]*)"', m.group(1))
        t = re.search(r'\sTarget="([^"]*)"', m.group(1))
        if i and t:
            alvo[i.group(1)] = t.group(1)
    out = {}
    for m in re.finditer(r"<(?:[\w.-]+:)?sheet\b([^>]*)/?>", wb):
        nome = re.search(r'\sname="([^"]*)"', m.group(1))
        rid = re.search(r'\s(?:[\w.-]+:)?id="([^"]*)"', m.group(1))
        if nome and rid:
            t = alvo.get(rid.group(1), "")
            out[pacotes._txt("<t>" + nome.group(1) + "</t>")] = t[1:] if t.startswith("/") else "xl/" + t.replace("../", "")
    return out


def _ss(z: zipfile.ZipFile) -> list:
    if "xl/sharedStrings.xml" not in z.namelist():
        return []
    sx = z.read("xl/sharedStrings.xml").decode("utf-8")
    return [pacotes._txt(m.group(0)) for m in re.finditer(r"<(?:[\w.-]+:)?si\b.*?</(?:[\w.-]+:)?si>", sx, re.S)]


def _celulas(xml: str, ss: list, maxcol: int = 30) -> dict:
    """{linha: {coluna: valor}}"""
    out = {}
    for mr in re.finditer(r"<(?:[\w.-]+:)?row\b([^>]*?)(?:/>|>(.*?)</(?:[\w.-]+:)?row>)", xml, re.S):
        rn = re.search(r'\sr="(\d+)"', mr.group(1))
        if not rn:
            continue
        vals = {}
        for mc in re.finditer(r"<(?:[\w.-]+:)?c\b([^>]*?)(?:/>|>(.*?)</(?:[\w.-]+:)?c>)", mr.group(2) or "", re.S):
            a, dentro = mc.group(1), mc.group(2) or ""
            ref = re.search(r'\sr="([A-Z]+)\d+"', a)
            if not ref:
                continue
            col = pacotes._col(ref.group(1))
            if col > maxcol:
                continue
            tipo = (re.search(r'\st="([^"]*)"', a) or [None, ""])[1]
            v = re.search(r"<(?:[\w.-]+:)?v>(.*?)</(?:[\w.-]+:)?v>", dentro, re.S)
            if tipo == "s" and v:
                try:
                    val = ss[int(v.group(1))]
                except (ValueError, IndexError):
                    val = ""
            elif tipo == "inlineStr":
                val = pacotes._txt(dentro)
            elif tipo in ("str", "e"):
                val = pacotes._txt("<t>" + v.group(1) + "</t>") if v else ""
            elif v:
                try:
                    val = float(v.group(1))
                except ValueError:
                    val = v.group(1)
            else:
                val = None
            vals[col] = val
        out[int(rn.group(1))] = vals
    return out


# ---------------- pesos PREP / Ñ PREP pela validação ----------------
def pesos(of: str) -> dict:
    of = str(of or "").strip()
    if not _RE_OF.match(of):
        return {"ok": False, "msg": "OF-trecho inválido."}
    c = validacao_pasta.consultar(of)
    if not c.get("ok") or not c.get("raiz"):
        return {"ok": False, "msg": c.get("msg") or "A pasta de validação não está acessível neste PC."}
    if not c.get("pasta"):
        return {"ok": False, "msg": "Não existe a pasta da obra em \"02. Validação Peso LIC x POSIÇÕES\"."}
    if not c.get("validacoes"):
        return {"ok": False, "msg": "A obra ainda não tem validação de peso salva (pasta %s)." % c["pasta"]}
    base = os.path.join(c["raiz"], c["pasta"])
    arqs = sorted(c["validacoes"], key=lambda n: os.path.getmtime(os.path.join(base, n)), reverse=True)
    erros = []
    for nome in arqs:
        try:
            r = _pesos_do_arquivo(os.path.join(base, nome))
            r.update(arquivo=nome, pasta=c["pasta"])
            return r
        except Exception as e:  # noqa: BLE001 — arquivo antigo em outro formato: tenta o próximo
            erros.append("%s: %s" % (nome, e))
    return {"ok": False, "msg": "Não consegui ler a validação: " + "; ".join(erros)[:400]}


def _pesos_do_arquivo(arq: str) -> dict:
    with zipfile.ZipFile(arq) as z:
        abas = _abas(z)
        aba = next((v for k, v in abas.items() if "ANALISE" in _norm(k) and "FOCCO" in _norm(k)), None)
        if not aba:
            raise ValueError('sem a aba "Análise DBF × FOCCO"')
        cel = _celulas(z.read(aba).decode("utf-8"), _ss(z), 8)
    cab = next((r for r in sorted(cel) if _norm(cel[r].get(1)) == "GRUPO LIC"), None)
    if cab is None:
        raise ValueError('sem o bloco "Grupo LIC" na aba Análise DBF × FOCCO')
    grupos, prep, nprep, desconhecidos = [], 0.0, 0.0, []
    for r in sorted(x for x in cel if x > cab):
        g = cel[r].get(1)
        if g in (None, "") or _norm(g) == "TOTAL":
            break
        try:
            p = float(cel[r].get(3) or 0)
        except (TypeError, ValueError):
            p = 0.0
        st = _SETOR_N.get(_norm(g), "")
        grupos.append({"grupo": str(g), "peso": round(p, 3), "setor": st})
        if st == "PREP":
            prep += p
        elif st == "N PREP":
            nprep += p
        else:
            desconhecidos.append(str(g))
    return {"ok": True, "prep": round(prep, 3), "nprep": round(nprep, 3), "grupos": grupos, "desconhecidos": desconhecidos}


# ---------------- planilha ----------------
def _aba_lib(z: zipfile.ZipFile) -> str:
    for k, v in _abas(z).items():
        if "LIBERA" in _norm(k):
            return v
    raise ValueError('A planilha não tem a aba "LIBERAÇÃO DE PCTS".')


def _semanas(z: zipfile.ZipFile) -> dict:
    """OF-TRECHO -> ANO-SEMANA pela aba BASE DE DADOS (WEEK) (o mesmo PROCV da coluna C: C:H, 5ª coluna = G)."""
    aba = next((v for k, v in _abas(z).items() if "BASE DE DADOS" in _norm(k)), None)
    if not aba:
        return {}
    cel = _celulas(z.read(aba).decode("utf-8"), _ss(z), 7)
    out = {}
    for vals in cel.values():
        k, w = vals.get(3), vals.get(7)
        if k not in (None, "") and w not in (None, "") and str(k).strip() not in out:
            out[str(k).strip()] = str(w).strip()
    return out


def previa(linhas: list) -> dict:
    """Para cada linha digitada: é nova ou atualiza uma linha existente da planilha (mesmo lote + OF-trecho)?"""
    c = pacotes.caminho()
    if not c:
        return {"ok": False, "msg": "A Tela inicial ainda não tem planilha escolhida."}
    exist = pacotes.ler(c)
    por = {}
    for d in exist:
        por.setdefault(d["of_trecho"], []).append(d)
    out = []
    for l in linhas:
        of = str(l.get("of_trecho") or "").strip()
        lote = str(l.get("lote") or "").strip()
        ja = por.get(of, [])
        mesmo = next((d for d in ja if d["lote"] == lote), None)
        sai9 = lote != "9999" and not mesmo and any(d["lote"] == "9999" for d in ja)
        out.append({"of_trecho": of, "lote": lote, "linha": mesmo["linha"] if mesmo else None, "sai_9999": sai9,
                    "outros_lotes": sorted({d["lote"] for d in ja if d["lote"] != lote and not (sai9 and d["lote"] == "9999")})})
    return {"ok": True, "arquivo": os.path.basename(c), "itens": out}


def _num(v):
    if v in (None, ""):
        return None
    if isinstance(v, (int, float)):
        return float(v)
    s = str(v).strip().replace(" ", "")
    if "," in s:
        s = s.replace(".", "").replace(",", ".")
    try:
        return float(s)
    except ValueError:
        return None


def _vnum(f: float) -> str:
    return ("%.6f" % f).rstrip("0").rstrip(".") if not float(f).is_integer() else str(int(f))


def _celula(ref: str, estilo: str, valor=None, formula: str = "", cache=None) -> str:
    s = (' s="%s"' % estilo) if estilo else ""
    if formula:
        if cache is None or cache == "":
            return '<c r="%s"%s><f>%s</f></c>' % (ref, s, _esc(formula))
        if isinstance(cache, (int, float)):
            return '<c r="%s"%s><f>%s</f><v>%s</v></c>' % (ref, s, _esc(formula), _vnum(cache))
        return '<c r="%s"%s t="str"><f>%s</f><v>%s</v></c>' % (ref, s, _esc(formula), _esc(str(cache)))
    if valor is None or valor == "":
        return '<c r="%s"%s/>' % (ref, s)
    if isinstance(valor, (int, float)):
        return '<c r="%s"%s><v>%s</v></c>' % (ref, s, _vnum(valor))
    return '<c r="%s"%s t="inlineStr"><is><t xml:space="preserve">%s</t></is></c>' % (ref, s, _esc(str(valor)))


def _f_semana(n: int) -> str:
    return "VLOOKUP(B%d,'BASE DE DADOS (WEEK)'!C:H,5,FALSE)" % n


def _f_artia(n: int) -> str:
    return 'IFERROR(VLOOKUP($B%d,[1]organization_53925_activities!$EM:$EO,2,0),"S/ DATA")' % n


def _limpa(l: dict) -> dict:
    d = {k: (str(l.get(k)).strip() if l.get(k) is not None else "") for k in CAMPOS}
    d["kg_prep"] = _num(l.get("kg_prep"))
    d["kg_nprep"] = _num(l.get("kg_nprep"))
    if re.fullmatch(r"\d+(\.0+)?", d["lote"] or ""):
        d["lote"] = str(int(float(d["lote"])))
    return d


def gravar(linhas: list) -> dict:
    c = pacotes.caminho()
    if not c:
        return {"ok": False, "msg": "A Tela inicial ainda não tem planilha escolhida."}
    L = [_limpa(l) for l in linhas if str(l.get("of_trecho") or "").strip()]
    if not L:
        return {"ok": False, "msg": "Nenhuma obra para gravar."}
    for d in L:
        if not d["lote"] or not re.fullmatch(r"\d{1,6}", d["lote"]):
            return {"ok": False, "msg": "Lote inválido na obra %s." % d["of_trecho"]}
        if not _RE_OF.match(d["of_trecho"]):
            return {"ok": False, "msg": "OF-trecho inválido: %s (ex.: 2064-5-01)." % d["of_trecho"]}
    pasta, nome = os.path.split(c)
    if os.path.exists(os.path.join(pasta, "~$" + nome)):
        return {"ok": False, "erro": "aberta", "msg": "A planilha está aberta no Excel. Feche a planilha e clique em Salvar de novo."}
    exist = {(d["lote"], d["of_trecho"]): d["linha"] for d in pacotes.ler(c)}

    with zipfile.ZipFile(c) as z:
        aba = _aba_lib(z)
        xml = z.read(aba).decode("utf-8")
        wbx = z.read("xl/workbook.xml").decode("utf-8")
        semanas = _semanas(z)
        itens = z.infolist()
    rows = {int(m.group(1)): m for m in re.finditer(r'<row\b[^>]*\sr="(\d+)"[^>]*?(?:/>|>.*?</row>)', xml, re.S)}
    ultima = max(rows)
    modelo = rows[ultima].group(0)

    def estilos(row_xml: str) -> dict:
        out = {}
        for mc in re.finditer(r'<c\b[^>]*\sr="([A-Z]+)\d+"[^>]*>', row_xml):
            st = re.search(r'\ss="(\d+)"', mc.group(0))
            out[mc.group(1)] = st.group(1) if st else ""
        return out

    def monta(n: int, d: dict, base_xml: str, atual: dict) -> str:
        est = estilos(base_xml)
        cel = {}
        for mc in re.finditer(r'<c\b[^>]*\sr="([A-Z]+)\d+"[^>]*?(?:/>|>.*?</c>)', base_xml, re.S):
            cel[mc.group(1)] = mc.group(0)
        tem_f = lambda col: col in cel and "<f" in cel[col]  # noqa: E731
        novo = {}
        novo["A"] = _celula("A%d" % n, est.get("A", ""), int(d["lote"]))
        novo["B"] = _celula("B%d" % n, est.get("B", ""), d["of_trecho"])
        if d["ano_semana"]:
            novo["C"] = _celula("C%d" % n, est.get("C", ""), d["ano_semana"])
        elif atual and tem_f("C"):
            novo["C"] = cel["C"]
        else:
            novo["C"] = _celula("C%d" % n, est.get("C", ""), formula=_f_semana(n), cache=semanas.get(d["of_trecho"], "#N/A"))
        for col, k in (("D", "peso_lic"), ("E", "kg_prep"), ("F", "kg_nprep"), ("H", "status")):
            v = d[k]
            if v in (None, "") and atual:
                novo[col] = cel.get(col) or _celula("%s%d" % (col, n), est.get(col, ""))
            else:
                novo[col] = _celula("%s%d" % (col, n), est.get(col, ""), v)
        if d["data_inicio"]:
            novo["G"] = _celula("G%d" % n, est.get("G", ""), d["data_inicio"])
        elif atual and tem_f("G"):
            novo["G"] = cel["G"]
        else:
            novo["G"] = _celula("G%d" % n, est.get("G", ""), formula=_f_artia(n), cache="S/ DATA")
        # demais colunas (I..Y) iguais ao modelo, só trocando o número da linha
        resto = [re.sub(r'\sr="([A-Z]+)\d+"', lambda m: ' r="%s%d"' % (m.group(1), n), v)
                 for k2, v in cel.items() if k2 not in COLS]
        cab = re.match(r"<row\b[^>]*?(?=/?>)", base_xml).group(0)
        cab = re.sub(r'\sr="\d+"', ' r="%d"' % n, cab)
        return cab + ">" + "".join(novo[k] for k in COLS) + "".join(resto) + "</row>"

    def renum(row_xml: str, velho: int, novo_n: int) -> str:
        """Muda a linha inteira de número (linha, células e as fórmulas da própria linha: B3029 -> B3006)."""
        if velho == novo_n:
            return row_xml
        x = re.sub(r'(<row\b[^>]*\sr=")%d"' % velho, r"\g<1>%d" % novo_n + '"', row_xml, 1)
        x = re.sub(r'(\sr="[A-Z]+)%d"' % velho, r"\g<1>%d" % novo_n + '"', x)
        return re.sub(r"<f\b([^>]*)>(.*?)</f>", lambda m: "<f%s>%s</f>" % (m.group(1), re.sub(
            r"(\$?[A-Z]{1,3}\$?)%d(?!\d)" % velho, lambda k: k.group(1) + str(novo_n), m.group(2))), x, flags=re.S)

    def achar(n: int):
        return re.search(r'<row\b[^>]*\sr="%d"[^>]*?(?:/>|>.*?</row>)' % n, xml, re.S)

    por_linha = {d["linha"]: d for d in pacotes.ler(c) if d.get("linha")}
    atualizadas, novas, movidas = [], [], []
    entram = []   # linhas novas: vão para o fim dos lotes (antes do bloco 9999) ou para o fim do 9999
    # 1) mesma obra no mesmo lote -> atualiza a linha que já existe
    for d in L:
        n = exist.get((d["lote"], d["of_trecho"]))
        if n and n in rows:
            velho = rows[n].group(0)
            xml = xml.replace(velho, monta(n, d, velho, {"n": n}), 1)
            rows[n] = achar(n)
            atualizadas.append({"of_trecho": d["of_trecho"], "lote": d["lote"], "linha": n})
        else:
            entram.append(d)
    # bloco 9999 no fim da aba (obras para validar) + lotes que tenham ficado DEPOIS dele (ex.: 723 lançado no fim)
    nums = sorted(rows)
    ini9, viu9 = ultima + 1, False
    for n in reversed(nums):
        lt = (por_linha.get(n) or {}).get("lote")
        if lt is None:
            break
        if lt == "9999":
            viu9 = True
            ini9 = n
        elif not viu9:
            ini9 = n
        else:
            break
    cauda = [n for n in nums if n >= ini9]
    nao9 = [n for n in cauda if (por_linha.get(n) or {}).get("lote") != "9999"]
    ofs_lote = {por_linha[n]["of_trecho"] for n in nao9}
    for d in entram:   # obra que estava no 9999 e agora entra num lote: SAI do 9999 (não fica repetida / vermelha)
        if d["lote"] == "9999":
            continue
        for n, v in por_linha.items():
            if v.get("lote") == "9999" and v.get("of_trecho") == d["of_trecho"] and n in rows:
                d["_de9999"] = n
                if not d["kg_prep"] and d["kg_prep"] != 0:
                    d["kg_prep"] = _num(v.get("kg_prep"))
                if not d["kg_nprep"] and d["kg_nprep"] != 0:
                    d["kg_nprep"] = _num(v.get("kg_nprep"))
                if n not in cauda:   # 9999 perdido no meio da aba: troca o lote na própria linha
                    velho = rows[n].group(0)
                    xml = xml.replace(velho, monta(n, d, velho, {"n": n}), 1)
                    rows[n] = achar(n)
                    movidas.append({"of_trecho": d["of_trecho"], "lote": d["lote"], "de": n, "para": n})
                    d["_feito"] = 1
                break
        if not d.get("_feito"):
            ofs_lote.add(d["of_trecho"])
    sair9 = {n for n in cauda if (por_linha.get(n) or {}).get("lote") == "9999" and por_linha[n]["of_trecho"] in ofs_lote}
    for n in sair9:
        if not any(d.get("_de9999") == n for d in entram):
            movidas.append({"of_trecho": por_linha[n]["of_trecho"], "lote": next((por_linha[x]["lote"] for x in nao9 if por_linha[x]["of_trecho"] == por_linha[n]["of_trecho"]), ""), "de": n, "para": None})
    antes = ini9 - 1
    modelo_lote = rows[antes].group(0) if antes in rows and (por_linha.get(antes) or {}).get("lote") not in (None, "9999") else modelo
    n_mod_lote = antes if modelo_lote is not modelo else ultima
    nova_cauda = [(rows[n].group(0), n, None) for n in nao9]          # lotes que já estavam depois do 9999 sobem
    nova_cauda += [(modelo_lote, n_mod_lote, d) for d in entram if not d.get("_feito") and d["lote"] != "9999"]
    nova_cauda += [(rows[n].group(0), n, None) for n in cauda if n not in sair9 and n not in nao9]
    nova_cauda += [(modelo, ultima, d) for d in entram if d["lote"] == "9999" and not d.get("_feito")]
    ordem_velha = cauda
    ordem_nova = [x[1] if x[2] is None else -1 for x in nova_cauda]
    if ordem_nova != ordem_velha:
        pedacos = []
        for k, (base, velho, d) in enumerate(nova_cauda):
            n = ini9 + k
            if d is None:
                pedacos.append(renum(base, velho, n))
            else:
                pedacos.append(monta(n, d, renum(base, velho, n), None))
                if d.get("_de9999"):
                    movidas.append({"of_trecho": d["of_trecho"], "lote": d["lote"], "de": d["_de9999"], "para": n})
                else:
                    novas.append({"of_trecho": d["of_trecho"], "lote": d["lote"], "linha": n})
        sobra = len(cauda) - len(nova_cauda)
        for k in range(max(0, sobra)):   # linhas que ficaram sobrando no fim: viram linhas vazias com o mesmo formato
            n = ini9 + len(nova_cauda) + k
            base = renum(rows[cauda[-1]].group(0), cauda[-1], n)
            pedacos.append(re.sub(r'<c\b([^>]*?)(?:/>|>.*?</c>)', lambda m: "<c" + re.sub(r'\st="[^"]*"', "", m.group(1)) + "/>", base, flags=re.S))
        if cauda:
            corte = achar(cauda[0]).start()
            xml = xml[:corte] + "".join(pedacos) + xml[xml.index("</sheetData>"):]
        else:
            xml = xml.replace("</sheetData>", "".join(pedacos) + "</sheetData>", 1)
    prox = max(ultima, ini9 + len(nova_cauda) - 1)

    if prox > ultima:   # estende filtro, dimensão, formatação condicional e a lista do STATUS até a nova última linha
        xml = re.sub(r'(<dimension ref="[A-Z]+\d+:[A-Z]+)(\d+)"', lambda m: m.group(1) + str(max(int(m.group(2)), prox)) + '"', xml, 1)
        xml = re.sub(r'(<autoFilter ref="[A-Z]+\d+:[A-Z]+)%d"' % ultima, r"\g<1>%d" % prox + '"', xml, 1)

        def sq(m):
            return m.group(1) + re.sub(r"(:[A-Z]+)%d\b" % ultima, r"\g<1>%d" % prox, m.group(2)) + '"'
        xml = re.sub(r'(<conditionalFormatting sqref=")([^"]*)"', sq, xml)
        xml = re.sub(r'(<dataValidation\b[^>]*?sqref=")(H5:H)(\d+)"', lambda m: m.group(1) + m.group(2) + str(max(int(m.group(3)), prox)) + '"', xml)
        wbx = re.sub(r"(_FilterDatabase\"[^>]*>[^<]*\$[A-Z]+\$)%d<" % ultima, r"\g<1>%d<" % prox, wbx)
    if "fullCalcOnLoad" not in wbx:   # o Excel recalcula as fórmulas (ANO-SEMANA / DATA INICIO) ao abrir
        wbx = re.sub(r"<calcPr\b", '<calcPr fullCalcOnLoad="1"', wbx, 1)

    # backup antes de mexer
    BACKUP.mkdir(parents=True, exist_ok=True)
    bk = BACKUP / ("%s__%s.xlsx" % (os.path.splitext(nome)[0], _dt.datetime.now().strftime("%Y%m%d_%H%M%S")))
    shutil.copy2(c, bk)
    antigos = sorted(BACKUP.glob("*.xlsx"), key=lambda p: p.stat().st_mtime)
    for p in antigos[:-30]:
        try:
            p.unlink()
        except OSError:
            pass

    fd, tmp = tempfile.mkstemp(suffix=".xlsx", dir=pasta)
    os.close(fd)
    try:
        with zipfile.ZipFile(c) as zin, zipfile.ZipFile(tmp, "w", zipfile.ZIP_DEFLATED) as zout:
            for it in itens:
                dado = zin.read(it.filename)
                if it.filename == aba:
                    dado = xml.encode("utf-8")
                elif it.filename == "xl/workbook.xml":
                    dado = wbx.encode("utf-8")
                zout.writestr(it, dado, compress_type=zipfile.ZIP_DEFLATED)
        pacotes.ler(tmp)   # confere que a planilha nova abre certo antes de trocar
        try:
            os.replace(tmp, c)
        except PermissionError:
            return {"ok": False, "erro": "aberta", "msg": "Não consegui gravar: a planilha está aberta (Excel) ou bloqueada. Feche e tente de novo."}
    finally:
        if os.path.exists(tmp):
            try:
                os.remove(tmp)
            except OSError:
                pass
    return {"ok": True, "arquivo": nome, "novas": novas, "atualizadas": atualizadas, "movidas": movidas, "backup": str(bk)}
