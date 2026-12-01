# -*- coding: utf-8 -*-
"""
Aba "DET. PCT" do relatório (logo depois de GESTÃO À VISTA): o detalhamento do pacote, no modelo da aba "Det. PCT" da
planilha PPCPM Programação-Fábrica. Lá são tabelas dinâmicas sobre a aba DBF; aqui são tabelas com FÓRMULAS (SUMIFS) sobre a
aba "DBF AGRUPADAS" do próprio relatório — já nascem com os filtros aplicados e atualizadas, sem precisar "Atualizar tudo".

  Faixa do topo no padrão CDI/CLEBER/CSC (título, LOTE, "P"); impressão A4.
  Esquerda (A:C)  : OF-TRECHO x PESO TT (KG) / QTD PÇ                     — filtros: COMPONENTE x LIC, TIPO MATERIAL/PERFIL, GRUPO LIC
  Centro   (E:H)  : OF-TRECHO > GRUPO LIC x QTD PÇ TT GERAL / PESO — filtros: COMPONENTE x LIC (= LIC), TIPO MATERIAL/PERFIL
  Direita  (J:L)  : LOCAL PRODUÇÃO x PESO / QTD                    — mesmos filtros do centro
Os filtros são as células azuis (lista suspensa; "(Tudo)" = sem filtro) e os totais/valores recalculam na hora.
As linhas listadas são as combinações que têm dado no filtro de partida (LIC).
"""
import re
from openpyxl.styles import Font, PatternFill, Alignment, Border, Side
from openpyxl.utils import get_column_letter as L
from openpyxl.worksheet.datavalidation import DataValidation

NOME = "DET. PCT"
ABA_DBF = "DBF AGRUPADAS"
_AZUL_CL, _CINZA, _AMARELO = "DDEBF7", "D9D9D9", "FFF2CC"
_TUDO, _VAZIO = "(Tudo)", "(vazio)"
_NEC = ("COMPONENTE x LIC", "GRUPO LIC (BD)", "LOCAL PROD.", "OF-TRECHO", "TIPO MATERIAL/PERFIL",
        "QTD PÇ TT GERAL_V2", "PESO TT (KG)_V2")


def _nat(t):
    return [int(x) if x.isdigit() else x.lower() for x in re.split(r"(\d+)", str(t))]


def _txt(v):
    return "" if v is None else str(v).strip()


def _num(v):
    try:
        return float(v)
    except (TypeError, ValueError):
        return 0.0


def _ler_dbf(ws):
    cab = {_txt(c.value): c.column for c in ws[1] if c.value is not None}
    falta = [h for h in _NEC if h not in cab]
    if falta:
        raise ValueError("a aba DBF AGRUPADAS não tem a(s) coluna(s): " + ", ".join(falta))
    idx = {h: cab[h] - 1 for h in _NEC}
    linhas = []
    for row in ws.iter_rows(min_row=2, values_only=True):
        def g(h):
            i = idx[h]
            return row[i] if i < len(row) else None
        of = _txt(g("OF-TRECHO"))
        if not of and not _txt(g("COMPONENTE x LIC")):
            continue
        linhas.append({"comp": _txt(g("COMPONENTE x LIC")), "grp": _txt(g("GRUPO LIC (BD)")), "loc": _txt(g("LOCAL PROD.")),
                       "of": of, "tipo": _txt(g("TIPO MATERIAL/PERFIL")), "qtd": _num(g("QTD PÇ TT GERAL_V2")),
                       "peso": _num(g("PESO TT (KG)_V2"))})
    return cab, linhas


def construir(wb, lote):
    """Cria a aba (no fim do wb) e devolve a worksheet. Levanta exceção se faltar a aba/colunas do DBF."""
    if ABA_DBF not in wb.sheetnames:
        raise ValueError(f"a aba {ABA_DBF} não existe")
    ws_dbf = wb[ABA_DBF]
    cab, linhas = _ler_dbf(ws_dbf)
    if not linhas:
        raise ValueError("a aba DBF AGRUPADAS está vazia")
    ult = ws_dbf.max_row + 2000

    def rng(h):
        c = L(cab[h])
        return f"'{ABA_DBF}'!${c}$2:${c}${ult}"
    R = {k: rng(h) for k, h in (("comp", "COMPONENTE x LIC"), ("grp", "GRUPO LIC (BD)"), ("loc", "LOCAL PROD."), ("of", "OF-TRECHO"),
                                ("tipo", "TIPO MATERIAL/PERFIL"), ("qtd", "QTD PÇ TT GERAL_V2"), ("peso", "PESO TT (KG)_V2"))}

    def crit_filtro(cel):            # "(Tudo)" = qualquer valor (inclusive vazio)
        return f'IF({cel}="{_TUDO}","<>#ZZ#",{cel})'

    def crit_chave(cel):             # linha "(vazio)" casa com célula vazia
        return f'IF({cel}="{_VAZIO}","=",{cel})'

    def somar(val, pares):
        return "=SUMIFS(" + R[val] + "".join(f",{R[k]},{c}" for k, c in pares) + ")"

    # ---- dados de partida (filtro LIC) -> linhas listadas
    def lic(l):
        return l["comp"] == "LIC"
    ofs_esq = sorted({(l["of"] or _VAZIO) for l in linhas if lic(l)}, key=_nat)
    combos = sorted({((l["of"] or _VAZIO), (l["grp"] or _VAZIO)) for l in linhas if lic(l)}, key=lambda t: (_nat(t[0]), t[1].lower()))
    locais = sorted({(l["loc"] or _VAZIO) for l in linhas if lic(l)}, key=lambda s: s.lower())
    tipos = sorted({l["tipo"] for l in linhas if l["tipo"]}, key=lambda s: s.lower())
    grupos = sorted({l["grp"] for l in linhas if l["grp"]}, key=lambda s: s.lower())

    ws = wb.create_sheet(NOME)
    ws.sheet_view.showGridLines = False
    ws.sheet_view.zoomScale = 90
    for col, w in {"A": 24, "B": 20, "C": 22, "D": 3, "E": 20, "F": 32, "G": 22, "H": 22, "I": 3, "J": 26, "K": 20, "L": 22}.items():
        ws.column_dimensions[col].width = w

    fino = Side(style="thin", color="999999")
    caixa = Border(left=fino, right=fino, top=fino, bottom=fino)
    F = "Calibri"
    AZ, CAB = "003366", "1F3864"                       # faixa do título / cabeçalho das colunas (mesmas cores do CDI e CLEBER)

    def cel(ref, v=None, bold=False, size=11, fill=None, color="000000", ha="center", fmt=None, borda=True, italic=False):
        c = ws[ref]
        if v is not None:
            c.value = v
        c.font = Font(name=F, size=size, bold=bold, color=color, italic=italic)
        c.alignment = Alignment(horizontal=ha, vertical="center", wrap_text=False)
        if fill:
            c.fill = PatternFill("solid", start_color=fill, end_color=fill)
        if borda:
            c.border = caixa
        if fmt:
            c.number_format = fmt
        return c

    # ---- faixa do topo no padrão das abas CDI/CLEBER/CSC: título em azul + quadro amarelo do LOTE + "P" da Projeart
    for cc in range(1, 5):
        ws.cell(1, cc).fill = PatternFill("solid", fgColor=AZ)
    ws["A1"] = NOME
    ws["A1"].font = Font(bold=True, size=18, color="FFFFFF")
    ws["A1"].alignment = Alignment(vertical="center", horizontal="left", indent=7)
    ws.merge_cells("A1:D1")
    for cc in (5, 6):
        ws.cell(1, cc).fill = PatternFill("solid", fgColor="FFD966")
    ws["E1"] = f"LOTE {lote}" if lote else "LOTE"
    ws["E1"].font = Font(bold=True, size=22, color=AZ)
    ws["E1"].alignment = Alignment(horizontal="center", vertical="center")
    ws.merge_cells("E1:F1")
    ws.row_dimensions[1].height = 42
    ws.row_dimensions[2].height = 6
    try:
        try:
            from roteirizador_original import dbf_ordens as _d
        except ImportError:
            import dbf_ordens as _d
        _d._dbf_logo_p(ws)
    except Exception:
        pass

    # ---- filtros (listas suspensas) e datas do pacote
    for r in (3, 4, 5):
        ws.row_dimensions[r].height = 18
    for r, nome, val in ((3, "COMPONENTE x LIC", "LIC"), (4, "TIPO MATERIAL/PERFIL", _TUDO), (5, "GRUPO LIC", _TUDO)):
        cel(f"A{r}", nome, bold=True)
        cel(f"B{r}", val, bold=True, fill=_AZUL_CL)
    cel("E4", "COMPONENTE x LIC", bold=True)
    cel("F4", "LIC", bold=True, fill=_AZUL_CL)
    cel("E5", "TIPO MATERIAL/PERFIL", bold=True)
    cel("F5", _TUDO, bold=True, fill=_AZUL_CL)
    cel("G4", "DT Prev. INÍCIO:", bold=True)
    cel("H4", "DT Prev. FIM:", bold=True)
    cel("G5", None, bold=True, fill=_AMARELO, fmt="dd/mm/yyyy")      # a definir: digite as datas previstas do pacote
    cel("H5", None, bold=True, fill=_AMARELO, fmt="dd/mm/yyyy")
    cel("E6", "Filtros: células azuis (lista suspensa). LIC e Componente têm o MESMO peso total (muda a quantidade); \"(Tudo)\" soma os dois (dobra). Datas previstas: células amarelas.",
        italic=True, size=9, color="7F7F7F", ha="left", borda=False)

    # ---- listas das caixas (colunas auxiliares escondidas, fora da área impressa)
    ws["Z1"], ws["AA1"] = "TIPOS", "GRUPOS"
    for i, v in enumerate([_TUDO] + tipos, start=2):
        ws.cell(i, 26, v)
    for i, v in enumerate([_TUDO] + grupos, start=2):
        ws.cell(i, 27, v)
    ws.column_dimensions["Z"].hidden = True
    ws.column_dimensions["AA"].hidden = True

    def dv(formula, ref):
        d = DataValidation(type="list", formula1=formula, allow_blank=False, showDropDown=False)
        d.error, d.errorTitle = "Escolha um valor da lista.", "Filtro"
        ws.add_data_validation(d)
        d.add(ref)
    lista_comp = '"(Tudo),LIC,Componente"'
    dv(lista_comp, "B3")
    dv(lista_comp, "F4")
    dv(f"=$Z$2:$Z${len(tipos) + 2}", "B4")
    dv(f"=$Z$2:$Z${len(tipos) + 2}", "F5")
    dv(f"=$AA$2:$AA${len(grupos) + 2}", "B5")

    HDR = 7
    ws.row_dimensions[HDR].height = 32

    def cab_tab(ref_ini, titulos):
        for k, t in enumerate(titulos):
            c = ws.cell(HDR, ref_ini + k, t)
            c.font = Font(name=F, size=11, bold=True, color="FFFFFF")
            c.fill = PatternFill("solid", start_color=CAB, end_color=CAB)
            c.alignment = Alignment(horizontal="center", vertical="center", wrap_text=True)
            c.border = caixa
    cab_tab(1, ["OF-TRECHO", "PESO TT (KG)_V2", "QTD PÇ TT GERAL_V2"])
    cab_tab(5, ["OF-TRECHO", "GRUPO LIC", "QTD PÇ TT GERAL_V2", "PESO TT (KG)_V2"])
    cab_tab(10, ["LOCAL PRODUÇÃO", "PESO TT (KG)_V2", "QTD PÇ TT GERAL_V2"])

    FQ, FP = "#,##0", "#,##0.000"
    f_esq = [("comp", crit_filtro("$B$3")), ("tipo", crit_filtro("$B$4")), ("grp", crit_filtro("$B$5"))]
    f_cen = [("comp", crit_filtro("$F$4")), ("tipo", crit_filtro("$F$5"))]
    R0 = HDR + 1

    # esquerda: OF-TRECHO x peso
    r = R0
    for of in ofs_esq:
        cel(f"A{r}", of, bold=True)
        cel(f"B{r}", somar("peso", [("of", crit_chave(f"$A{r}"))] + f_esq), fill=_CINZA, fmt=FP)
        cel(f"C{r}", somar("qtd", [("of", crit_chave(f"$A{r}"))] + f_esq), fill=_CINZA, fmt=FQ)
        r += 1
    cel(f"A{r}", "Total Geral", bold=True, ha="left")
    cel(f"B{r}", somar("peso", f_esq), bold=True, fill=_CINZA, fmt=FP)
    cel(f"C{r}", somar("qtd", f_esq), bold=True, fill=_CINZA, fmt=FQ)
    fim_esq = r

    # centro: OF-TRECHO > GRUPO LIC x qtd / peso
    r = R0
    for of, g in combos:
        par = [("of", crit_chave(f"$E{r}")), ("grp", crit_chave(f"$F{r}"))] + f_cen
        cel(f"E{r}", of, bold=True)
        cel(f"F{r}", g, bold=True)
        cel(f"G{r}", somar("qtd", par), fill=_CINZA, fmt=FQ)
        cel(f"H{r}", somar("peso", par), fill=_CINZA, fmt=FP)
        r += 1
    cel(f"E{r}", "Total Geral", bold=True, ha="left")
    cel(f"F{r}", None)
    cel(f"G{r}", somar("qtd", f_cen), bold=True, fill=_CINZA, fmt=FQ)
    cel(f"H{r}", somar("peso", f_cen), bold=True, fill=_CINZA, fmt=FP)
    fim_cen = r

    # direita: local de produção
    r = R0
    for lo in locais:
        par = [("loc", crit_chave(f"$J{r}"))] + f_cen
        cel(f"J{r}", lo, bold=True)
        cel(f"K{r}", somar("peso", par), fill=_CINZA, fmt=FP)
        cel(f"L{r}", somar("qtd", par), fill=_CINZA, fmt=FQ)
        r += 1
    cel(f"J{r}", "Total Geral", bold=True, ha="left")
    cel(f"K{r}", somar("peso", f_cen), bold=True, fill=_CINZA, fmt=FP)
    cel(f"L{r}", somar("qtd", f_cen), bold=True, fill=_CINZA, fmt=FQ)

    ws.freeze_panes = f"A{HDR + 1}"
    ws.page_setup.orientation = "landscape"
    ws.page_setup.paperSize = 9
    ws.page_setup.fitToWidth = 1
    ws.page_setup.fitToHeight = 0
    ws.sheet_properties.pageSetUpPr.fitToPage = True
    ws.print_title_rows = f"1:{HDR}"
    ws.print_area = f"A1:L{max(fim_esq, fim_cen, HDR + 6)}"
    ws.page_margins.left = ws.page_margins.right = 0.4
    ws.page_margins.top, ws.page_margins.bottom = 0.5, 0.7
    ws.page_margins.header, ws.page_margins.footer = 0.3, 0.3
    ws.print_options.horizontalCentered = True
    ws.oddFooter.left.text = "Impresso em &D às &T"
    ws.oddFooter.left.size = 9
    ws.oddFooter.center.text = "Página &P de &N"
    ws.oddFooter.center.size = 9
    return ws


def aplicar(wb, lote, log_fn=None):
    """Cria/atualiza a aba DET. PCT logo depois de GESTÃO À VISTA (ou de CSC / no fim, se ela não existir).
    Devolve True se montou; em falha deixa o relatório como estava e avisa pelo log."""
    antiga = None
    try:
        if NOME in wb.sheetnames:
            antiga = wb[NOME]
            antiga.title = "__ant_" + NOME
        ws = construir(wb, lote)
    except Exception as ex:
        for n in [NOME]:
            if n in wb.sheetnames:
                del wb[n]
        if antiga is not None:
            antiga.title = NOME
        if log_fn:
            log_fn(f"⚠️  Aba {NOME} não montada ({ex}).")
        return False
    if antiga is not None:
        del wb[antiga.title]
    ref = next((n for n in ("GESTÃO À VISTA", "CSC") if n in wb.sheetnames), None)
    outras = [w for w in wb._sheets if w is not ws]
    pos = next((i + 1 for i, w in enumerate(outras) if w.title == ref), len(outras)) if ref else len(outras)
    wb._sheets = outras[:pos] + [ws] + outras[pos:]
    return True
