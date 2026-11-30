# -*- coding: utf-8 -*-
"""GESTÃO À VISTA (peso por máquina / obra / roteiro) e GRÁFICOS NÃO PREP no padrão "visão de parede":
tabelas com barra de dados, pizza ao lado, LISTA DE CORES em cada fatia (célula colorida na coluna da cor: clique e escolha),
A4 paisagem em 1 página (Gestão à Vista) e rodapé com o "P" da Projeart + data.

Tudo é fórmula sobre as abas Preparação / Não Preparação (atualiza sozinho ao editar os dados); o Python só decide a ORDEM das
categorias e quais viram "OUTROS". Se algo falhar, quem chama mantém as abas antigas (nada é apagado antes de terminar).
"""
import io
import base64
import re
import zipfile
import shutil

from openpyxl.styles import Font, PatternFill, Alignment, Border, Side
from openpyxl.chart import PieChart, Reference
from openpyxl.chart.label import DataLabelList, DataLabel
from openpyxl.chart.series import DataPoint
from openpyxl.chart.shapes import GraphicalProperties
from openpyxl.chart.layout import Layout, ManualLayout
from openpyxl.chart.text import RichText
from openpyxl.drawing.text import Paragraph, ParagraphProperties, CharacterProperties
from openpyxl.drawing.image import Image as XImg
from openpyxl.drawing.spreadsheet_drawing import OneCellAnchor, AnchorMarker
from openpyxl.drawing.xdr import XDRPositiveSize2D
from openpyxl.utils.units import pixels_to_EMU
from openpyxl.utils import get_column_letter as L
from openpyxl.worksheet.datavalidation import DataValidation
from openpyxl.worksheet.pagebreak import Break
from openpyxl.worksheet.properties import PageSetupProperties
from openpyxl.formatting.rule import CellIsRule, DataBarRule

NAVY, GOLD, PALE = "003366", "FFD966", "EAF1FB"
_FINO = Side(style="thin", color="9DC3E6")
LIM = 3000
COL_ROTULO = 16                                   # coluna P (escondida): texto do rótulo de cada fatia
PAL = [("AZUL ESCURO", "003366"), ("AZUL", "1F77B4"), ("VERDE-ÁGUA", "2CA6A4"), ("AMARELO", "F2A900"), ("VERMELHO", "D9534F"),
       ("ROXO", "7F5BB5"), ("MARROM", "8C564B"), ("ROSA", "E377C2"), ("CINZA", "7F7F7F"), ("AZUL CLARO", "9DC3E6")]
NP = len(PAL)
_OFFS = {}                                        # título do gráfico -> [(idx, dx, dy)] (afastamento dos rótulos, aplicado no zip)


# ───────────────────────── utilidades ─────────────────────────
def _f(c, sz=10, b=False, color="000000", fill=None, al="center"):
    c.font = Font(name="Calibri", size=sz, bold=b, color=color)
    if fill:
        c.fill = PatternFill("solid", fgColor=fill)
    c.alignment = Alignment(horizontal=al, vertical="center", wrap_text=True)


def _tx(sz, cor):
    return RichText(p=[Paragraph(pPr=ParagraphProperties(defRPr=CharacterProperties(sz=sz, b=True, solidFill=cor)),
                                 endParaRPr=CharacterProperties())])


def _num(x):
    try:
        return float(x)
    except (TypeError, ValueError):
        return 0.0


def _cabecalhos(ws, linha):
    return {str(c.value): c.column for c in ws[linha] if c.value not in (None, "")}


def _novo_ws(wb, nome, cor_aba):
    """Cria a aba JÁ com o nome final (os gráficos guardam o nome da aba nas referências). A antiga, se existir, foi renomeada
    por _guardar_antiga."""
    ws = wb.create_sheet(nome)
    ws.sheet_view.showGridLines = False
    ws.sheet_properties.tabColor = cor_aba
    ws.column_dimensions[L(COL_ROTULO)].hidden = True
    ws._gv_nchart = 0
    return ws


def _guardar_antiga(wb, nome):
    """Renomeia a aba antiga para liberar o nome; devolve (aba, posição) ou (None, None)."""
    if nome not in wb.sheetnames:
        return None, None
    ant = wb[nome]
    pos = wb.sheetnames.index(nome)
    ant.title = ("__ant_" + nome)[:31]
    return ant, pos


def _concluir(wb, ws, antiga, pos, apagar_tambem=()):
    """Deu certo: apaga a antiga (e as que ficaram sem uso) e põe a nova na mesma posição."""
    if antiga is not None:
        del wb[antiga.title]
    for extra in apagar_tambem:
        if extra in wb.sheetnames:
            del wb[extra]
    if pos is not None:
        wb._sheets.remove(ws)
        wb._sheets.insert(min(pos, len(wb._sheets)), ws)


def _desfazer(wb, nome, antiga):
    """Falhou: apaga a aba nova (se chegou a ser criada) e devolve o nome da antiga."""
    if nome in wb.sheetnames and (antiga is None or wb[nome] is not antiga):
        del wb[nome]
    if antiga is not None:
        antiga.title = nome


# ───────────────────────── lista de cores por fatia ─────────────────────────
def _cores_prep(ws, rini, rfim, sw_col, val_col):
    """Campo de cor (lista suspensa, pinta a célula) + dados auxiliares escondidos: cada categoria tem 10 pontos (um por cor da
    paleta) e só o da cor escolhida recebe o peso — a fatia muda de cor sozinha, sem macro."""
    k = ws._gv_nchart
    ws._gv_nchart += 1
    base = 22 + 2 * k
    n = rfim - rini + 1
    SW, VA, LB = L(sw_col), L(val_col), L(COL_ROTULO)
    dv = DataValidation(type="list", formula1='"' + ",".join(p[0] for p in PAL) + '"', allow_blank=False, showErrorMessage=True,
                        errorTitle="Cor", error="Escolha uma cor da lista.")
    dv.prompt, dv.showInputMessage = "Escolha a cor desta fatia", True
    ws.add_data_validation(dv)
    rng = f"{SW}{rini}:{SW}{rfim}"
    for i in range(n):
        c = ws.cell(rini + i, sw_col)
        c.value = PAL[i % NP][0]
        c.fill = PatternFill(fill_type=None)
        c.font = Font(size=8)
        c.number_format = ";;;"
        c.alignment = Alignment(horizontal="center", vertical="center")
        dv.add(c)
    for nome, hx in PAL:
        ws.conditional_formatting.add(rng, CellIsRule(operator="equal", formula=[f'"{nome}"'],
                                                      fill=PatternFill(start_color=hx, end_color=hx, fill_type="solid"),
                                                      font=Font(color=hx, size=8)))
    for i in range(n):
        r = rini + i
        for c, (nome, hx) in enumerate(PAL):
            hr = 1 + i * NP + c
            ws.cell(hr, base).value = f'=IF(${SW}${r}="{nome}",${VA}${r},0)'
            ws.cell(hr, base + 1).value = f'=IF({L(base)}{hr}>0,${LB}${r},"")'
    ws.column_dimensions[L(base)].hidden = True
    ws.column_dimensions[L(base + 1)].hidden = True
    return base, n


def _cores_dados(ch, ws, base, n):
    ch.add_data(Reference(ws, min_col=base, min_row=1, max_row=n * NP))
    ch.set_categories(Reference(ws, min_col=base + 1, min_row=1, max_row=n * NP))
    s = ch.series[0]
    for j in range(n * NP):
        pt = DataPoint(idx=j)
        pt.graphicalProperties = GraphicalProperties(solidFill=PAL[j % NP][1])
        pt.graphicalProperties.line.solidFill = "FFFFFF"
        s.dPt.append(pt)


def _idx(i):
    return i * NP + (i % NP)


# ───────────────────────── tabela + pizza ─────────────────────────
def _tabela(ws, r0, titulo, cab, linhas, cor_barra="9DC3E6", fmt_vals=None):
    """cab = (nome, col1.., PESO, '% PESO'); linhas = [(nome, [fórmula1, ..., fórmulaPESO])].
    Colunas: B nome, C.. valores, depois % e, por fim, a célula de COR. Devolve (1ª linha, última linha, coluna do peso, coluna da cor)."""
    m = len(linhas[0][1]) if linhas else len(cab) - 2
    c_peso, c_pct, c_cor = 2 + m, 3 + m, 4 + m
    ws.merge_cells(start_row=r0, start_column=2, end_row=r0, end_column=c_cor)
    ws.cell(r0, 2).value = titulo
    _f(ws.cell(r0, 2), 11, True, "FFFFFF", NAVY, "left")
    for j, t in enumerate(cab):
        ws.cell(r0 + 1, 2 + j).value = t
        _f(ws.cell(r0 + 1, 2 + j), 10, True, NAVY, "BDD7EE")
    ws.cell(r0 + 1, c_cor).fill = PatternFill("solid", fgColor="BDD7EE")
    ini, fim = r0 + 2, r0 + 1 + len(linhas)
    pesoL, pctL = L(c_peso), L(c_pct)
    for i, (nome, fs) in enumerate(linhas):
        r = ini + i
        ws.cell(r, 2).value = nome
        for j, fx in enumerate(fs):
            ws.cell(r, 3 + j).value = fx(r) if callable(fx) else fx
        ws.cell(r, c_pct).value = f"=IFERROR({pesoL}{r}/SUM(${pesoL}${ini}:${pesoL}${fim}),0)"
        for c in range(2, c_pct + 1):
            _f(ws.cell(r, c), 12, False, "000000", None, "left" if c == 2 else "right")
            ws.cell(r, c).border = Border(bottom=_FINO)
        for j in range(m):
            ws.cell(r, 3 + j).number_format = "#,##0.0" if (3 + j) == c_peso else "#,##0"
        ws.cell(r, c_pct).number_format = "0.0%"
        ws.cell(r, c_cor).fill = PatternFill("solid", fgColor=PAL[i % NP][1])      # (a lista de cores troca isto na pizza)
        ws.row_dimensions[r].height = 34 if len(str(nome)) > 36 else 21
        ws.cell(r, COL_ROTULO).value = (f'=SUBSTITUTE(SUBSTITUTE(SUBSTITUTE(B{r},"GUILHOTINA","GUILH."),"PUNCIONADEIRA","PUNC."),'
                                        f'"DOBRADEIRA","DOBR.")&" · "&FIXED({pctL}{r}*100,1)&"%"')
    ws.conditional_formatting.add(f"{pesoL}{ini}:{pesoL}{fim}",
                                  DataBarRule(start_type="num", start_value=0, end_type="max", color=cor_barra, showValue=True))
    rt = fim + 1
    ws.cell(rt, 2).value = "TOTAL"
    for c in range(3, c_pct + 1):
        ws.cell(rt, c).value = f"=SUM({L(c)}{ini}:{L(c)}{fim})"
    for c in range(2, c_pct + 1):
        _f(ws.cell(rt, c), 12, True, NAVY, PALE, "left" if c == 2 else "right")
    for j in range(m):
        ws.cell(rt, 3 + j).number_format = "#,##0.0" if (3 + j) == c_peso else "#,##0"
    ws.cell(rt, c_pct).number_format = "0.0%"
    return ini, fim, c_peso, c_cor


def _pizza(ws, titulo, rini, rfim, ancora, shares, c_cor, c_peso, linhas_altura, largura=15.4):
    ch = PieChart()
    ch.title = titulo
    ch.title.tx.rich.p[0].pPr = ParagraphProperties(defRPr=CharacterProperties(sz=1100, b=True))
    base, n = _cores_prep(ws, rini, rfim, c_cor, c_peso)
    _cores_dados(ch, ws, base, n)
    ch.dataLabels = DataLabelList()
    dl_ = ch.dataLabels
    dl_.showVal, dl_.showCatName, dl_.showPercent, dl_.showSerName, dl_.showLegendKey = True, True, False, False, False
    dl_.separator, dl_.numFmt, dl_.position, dl_.txPr, dl_.showLeaderLines = "\n", '#,##0" kg";;;', "outEnd", _tx(1000, "222222"), True
    peq = [i for i, sh in enumerate(shares) if sh < 0.07]
    for j, i in enumerate(peq):                    # fatias pequenas: rótulo afastado, empilhado e ligado por linha
        dl = DataLabel(idx=_idx(i))
        dl.showVal, dl.showCatName, dl.showPercent, dl.showSerName, dl.showLegendKey = True, True, False, False, False
        dl.separator, dl.numFmt, dl.txPr = "\n", '#,##0" kg";;;', _tx(1000, "222222")
        ch.dataLabels.dLbl.append(dl)
        _OFFS.setdefault(titulo, []).append((_idx(i), 0.16, (j - (len(peq) - 1) / 2) * min(0.13, 0.52 / max(1, len(peq) - 1))))
    ch.legend = None
    ch.visible_cells_only = False
    acc, mids = 0.0, []                            # gira a pizza: fatias pequenas na lateral direita (onde há espaço p/ rótulos)
    for sh in shares:
        if sh < 0.08:
            mids.append(acc + sh / 2)
        acc += sh
    if mids:
        ch.firstSliceAng = int((90 - (sum(mids) / len(mids)) * 360) % 360)
    ch.layout = Layout(manualLayout=ManualLayout(layoutTarget="inner", xMode="edge", yMode="edge", x=0.14, y=0.2, w=0.5, h=0.74))
    ch.width, ch.height = largura, linhas_altura * 0.76
    ws.add_chart(ch, ancora)


def _rodape_e_pagina(ws, r_rod, logo_b64, ncols=14, ultima_col_print="N"):
    """Linha azul + "P" da Projeart centralizado + data. Devolve a última linha usada."""
    ws.row_dimensions[r_rod].height = 8
    r_p = r_rod + 1
    ws.row_dimensions[r_p].height = 44
    for cc in range(1, ncols + 1):
        ws.cell(r_p, cc).border = Border(top=Side(style="medium", color=NAVY))
    r_t = r_p + 1
    ws.row_dimensions[r_t].height = 22
    ws.merge_cells(start_row=r_t, start_column=1, end_row=r_t, end_column=ncols)
    tt = ws.cell(r_t, 1, '="Projeart — Gestão à vista — "&TEXT(DAY(TODAY()),"00")&"/"&TEXT(MONTH(TODAY()),"00")&"/"&YEAR(TODAY())')
    tt.font = Font(name="Calibri", size=13, bold=True, color=NAVY)
    tt.alignment = Alignment(horizontal="center", vertical="center")
    return r_p, r_t


def _logo_centro(ws, r_p, logo_b64, ncols=14):
    try:
        img = XImg(io.BytesIO(base64.b64decode(logo_b64)))
        wi, hi = 40, 42
        img.width, img.height = wi, hi
        px = [((ws.column_dimensions[L(c)].width or 8.43) * 7 + 5) for c in range(1, ncols + 1)]
        meio, ac, col = sum(px) / 2 - wi / 2, 0, 0
        for k, wc in enumerate(px):
            if ac + wc > meio:
                col = k
                break
            ac += wc
        img.anchor = OneCellAnchor(_from=AnchorMarker(col=col, colOff=pixels_to_EMU(int(meio - ac)), row=r_p - 1, rowOff=pixels_to_EMU(2)),
                                   ext=XDRPositiveSize2D(pixels_to_EMU(wi), pixels_to_EMU(hi)))
        ws.add_image(img)
    except Exception:
        ws.merge_cells(start_row=r_p, start_column=1, end_row=r_p, end_column=ncols)
        pp = ws.cell(r_p, 1, "P")
        pp.font = Font(name="Arial Black", size=30, bold=True, color="1F2E8C")
        pp.alignment = Alignment(horizontal="center", vertical="center")


def _ajustar_largura(ws, altura_pt, ncols=14, so_pagina_unica=True):
    """Alarga as colunas (e os gráficos) para ocupar a largura útil da folha A4 paisagem sem mexer na proporção do texto."""
    PG_W, PG_H = (11.69 - 0.5) * 72, (8.27 - 0.6) * 72
    esc = min(1.0, PG_H / altura_pt)
    Wn = sum(((ws.column_dimensions[L(c)].width or 8.43) * 7 + 5) * 0.75 for c in range(1, ncols + 1))
    alvo = PG_W / esc
    if Wn < alvo:
        fx = min(1.7, alvo / Wn)
        for c in range(1, ncols + 1):
            ws.column_dimensions[L(c)].width = (ws.column_dimensions[L(c)].width or 8.43) * fx
        for ch in ws._charts:
            ch.width *= fx


def _config_a4(ws, ultima_linha, uma_pagina):
    ws.page_margins.left = ws.page_margins.right = 0.25
    ws.page_margins.top = ws.page_margins.bottom = 0.3
    ws.print_options.horizontalCentered = True
    ws.page_setup.orientation, ws.page_setup.paperSize, ws.page_setup.fitToWidth = "landscape", 9, 1
    ws.page_setup.fitToHeight = 1 if uma_pagina else 0
    ws.sheet_properties.pageSetUpPr = PageSetupProperties(fitToPage=True)
    ws.print_area = f"A1:N{ultima_linha}"


def _cabecalho_titulo(ws, r, titulo, lote):
    ws.merge_cells(start_row=r, start_column=2, end_row=r, end_column=11)
    ws.cell(r, 2).value = titulo
    _f(ws.cell(r, 2), 20, True, "FFFFFF", NAVY, "left")
    ws.merge_cells(start_row=r, start_column=12, end_row=r, end_column=13)
    ws.cell(r, 12).value = f"LOTE {lote}" if lote else "LOTE"
    _f(ws.cell(r, 12), 14, True, NAVY, GOLD)
    ws.row_dimensions[r].height = 34


# ───────────────────────── GESTÃO À VISTA (Preparação) ─────────────────────────
def construir_gestao_a_vista(wb, lote, logo_b64, nome="GESTÃO À VISTA"):
    P = wb["Preparação"]
    h = _cabecalhos(P, 1)
    n = P.max_row
    obrig = ("OF-TRECHO", "CORTE", "PESO TOTAL (kg)", "NUM ORDEM")
    faltam = [k for k in obrig if k not in h]
    if faltam:
        raise ValueError("colunas ausentes na aba Preparação: " + ", ".join(faltam))

    def R(k):
        return f"Preparação!${L(h[k])}$2:${L(h[k])}${max(n, 2)}"
    OF, CO, PE, NO = R("OF-TRECHO"), R("CORTE"), R("PESO TOTAL (kg)"), R("NUM ORDEM")
    SEQ = R("SEQUÊNCIA DE ROTEIRO") if "SEQUÊNCIA DE ROTEIRO" in h else None

    obras, pesos_c, dobras_c, brutos_c, rot = [], {}, {}, {}, {}
    vistos = set()

    def _eh_formula(v):
        return isinstance(v, str) and v.startswith("=")

    def _seq(r):
        v = P.cell(r, h["SEQUÊNCIA DE ROTEIRO"]).value if "SEQUÊNCIA DE ROTEIRO" in h else None
        return "" if v in (None, "") or _eh_formula(v) else str(v).strip()

    def _corte(r):                                   # linhas com fórmula (ex.: linha modelo): deriva da SEQUÊNCIA, como a fórmula faz
        v = P.cell(r, h["CORTE"]).value
        if not _eh_formula(v):
            return "" if v in (None, "") else str(v).strip()
        sq = _seq(r)
        return sq.split(">")[0].strip().upper() if sq else ""

    def _dobra(r):
        v = P.cell(r, h["DOBRA"]).value
        if not _eh_formula(v):
            return "" if v in (None, "") else str(v).strip()
        sq = _seq(r).upper()
        i = sq.find("DOBRADEIRA")
        return sq[i:].split(">")[0].strip() if i >= 0 else "-"
    for r in range(2, n + 1):
        pe = _num(P.cell(r, h["PESO TOTAL (kg)"]).value)
        of = P.cell(r, h["OF-TRECHO"]).value
        if _eh_formula(of):
            of = None
        if of not in (None, "") and of not in vistos:
            vistos.add(of)
            obras.append(of)
        bruto = _corte(r)
        chave = "SEM CORTE" if bruto in ("", "-") else bruto
        pesos_c[chave] = pesos_c.get(chave, 0.0) + pe
        brutos_c.setdefault(chave, set()).add(bruto if chave != "SEM CORTE" else bruto)
        if "DOBRA" in h:
            d_ = _dobra(r)
            if d_ not in ("", "-"):
                dobras_c.setdefault(chave, set()).add(d_)
        if SEQ:
            sq = _seq(r) or "SEM ROTEIRO"
            rot[sq] = rot.get(sq, 0.0) + pe
    obras = sorted(obras, key=lambda t: [int(x) if x.isdigit() else x.lower() for x in re.split(r"(\d+)", str(t))])
    if not pesos_c:
        raise ValueError("aba Preparação sem linhas")
    nomes = {}
    for c_ in pesos_c:
        mm = re.match(r"GUILHOTINA (6M|3M|PQ)$", c_)
        suf = " + DOBRADEIRA " + mm.group(1) if mm and ("DOBRADEIRA " + mm.group(1)) in dobras_c.get(c_, set()) else ""
        nomes[c_] = c_ + suf
    maqs = sorted(pesos_c, key=lambda g: -pesos_c[g])

    ws = _novo_ws(wb, nome, "FFC000")
    for c, w in zip("ABCDEFGHIJKLMN", (2, 40, 10, 15, 11, 3, 2, 13, 13, 13, 13, 13, 13, 2)):
        ws.column_dimensions[c].width = w
    _cabecalho_titulo(ws, 2, "GESTÃO À VISTA", lote)
    tot = f"SUM({PE})"
    ws["B4"], ws["B5"] = "PESO TOTAL DA PREPARAÇÃO", f"={tot}"
    ws["B5"].number_format = '#,##0.0 "kg"'
    ws.merge_cells("C4:E4"), ws.merge_cells("C5:E5")
    ws["C4"], ws["C5"] = "ORDENS", f'=SUMPRODUCT(--({OF}<>""))'
    ws["C5"].number_format = "#,##0"
    ws.merge_cells("H4:J4"), ws.merge_cells("H5:J5")
    ws["H4"], ws["H5"] = "MÁQUINAS", len(maqs)
    ws.merge_cells("K4:M4"), ws.merge_cells("K5:M5")
    ws["K4"], ws["K5"] = "OBRAS", len(obras)
    for a_ in ("B4", "C4", "H4", "K4"):
        _f(ws[a_], 8, True, "555555", PALE)
    for a_ in ("B5", "C5", "H5", "K5"):
        _f(ws[a_], 16, True, NAVY, PALE)
    ws.row_dimensions[5].height = 30

    # ── bloco A: máquinas + obras | pizza das máquinas
    lm = []
    for m in maqs:
        brutos = sorted(brutos_c[m])
        cond = "((0+" + "+".join(f'({CO}="{v}")' for v in brutos) + ")>0)"
        lm.append((nomes[m], [f"=SUMPRODUCT(--{cond})", f"=SUMPRODUCT({cond}*{PE})"]))
    nm, no_ = len(maqs), len(obras)
    rA = 7
    HA = max((3 + nm) + 2 + (3 + no_), 12)
    a1, b1, c_peso, c_cor = _tabela(ws, rA, "PREPARAÇÃO · PESO POR MÁQUINA", ("MÁQUINA", "ORDENS", "PESO (kg)", "% PESO"), lm)
    tt_ = sum(pesos_c[m] for m in maqs) or 1.0
    _pizza(ws, "PESO (kg) POR MÁQUINA", a1, b1, f"H{rA}", [pesos_c[m] / tt_ for m in maqs], c_cor, c_peso, HA)
    ws.merge_cells(start_row=rA + 3 + nm, start_column=2, end_row=rA + 4 + nm, end_column=6)
    ws.cell(rA + 3 + nm, 2).value = ("Cada peça conta uma vez, na máquina de CORTE (guilhotina, plasma ou laser). A puncionadeira é só furo "
                                      "e a dobradeira vem depois do corte, então não viram linha própria.")
    _f(ws.cell(rA + 3 + nm, 2), 8, False, "777777", None, "left")
    r_o = rA + 3 + nm + 2
    lo = [(o, [(lambda r: f"=COUNTIF({OF},B{r})"), (lambda r: f"=SUMIF({OF},B{r},{PE})")]) for o in obras]
    _tabela(ws, r_o, "OBRAS DO LOTE · PESO POR OBRA", ("OF-TRECHO", "ORDENS", "PESO (kg)", "% PESO"), lo, "FFD966")

    # ── bloco B: roteiros | pizza dos roteiros
    rB = rA + HA + 1
    ultima = rB
    if SEQ and rot:
        MAXR = 6
        rots = sorted(rot, key=lambda k: -rot[k])
        top = rots[:MAXR] if len(rots) <= MAXR else rots[:MAXR - 1]
        outros = rots[len(top):]
        lr = [(k, [(lambda r: f"=COUNTIF({SEQ},B{r})"), (lambda r: f"=SUMIF({SEQ},B{r},{PE})")]) for k in top]
        if outros:
            ini = rB + 2
            fim_top = rB + 1 + len(top)
            lr.append((f"OUTROS ({len(outros)} roteiros)",
                       [f'=SUMPRODUCT(--({OF}<>""))-SUM(C{ini}:C{fim_top})', f"=SUM({PE})-SUM(D{ini}:D{fim_top})"]))
        nr = len(lr)
        HB = max(3 + nr, 12)
        a3, b3, c_peso3, c_cor3 = _tabela(ws, rB, "ROTEIRO FOCCO · POR ONDE AS ORDENS PASSAM", ("ROTEIRO", "ORDENS", "PESO (kg)", "% PESO"), lr)
        pr = [rot[k] for k in top] + ([sum(rot[k] for k in outros)] if outros else [])
        t3 = sum(pr) or 1.0
        _pizza(ws, "PESO (kg) POR ROTEIRO", a3, b3, f"H{rB}", [v / t3 for v in pr], c_cor3, c_peso3, HB)
        ultima = rB + HB
    for _r in list(range(rA, rA + HA)) + list(range(rB, ultima)):
        if (ws.row_dimensions[_r].height or 0) < 21:
            ws.row_dimensions[_r].height = 21
    r_p, r_t = _rodape_e_pagina(ws, ultima + 1, logo_b64)
    h_tot = sum((ws.row_dimensions[r].height or 15) for r in range(1, r_t + 1))
    _ajustar_largura(ws, h_tot)
    _logo_centro(ws, r_p, logo_b64)
    _config_a4(ws, r_t, True)
    return ws


# ───────────────────────── GRÁFICOS NÃO PREP ─────────────────────────
def construir_graficos_nao_prep(wb, lote, logo_b64, grupos_ctx=None, nome="GRÁFICOS NÃO PREP",
                                aba="Não Preparação", linha_cab=6):
    """Mesmo estilo, a partir da aba Não Preparação. grupos_ctx = [(rótulo, peso, cond(rng))] para o bloco GRUPO LIC
    (regras de "sem grupo" ficam no roteirizador); as outras dimensões comparam a coluna com o rótulo."""
    S = wb[aba]
    h = _cabecalhos(S, linha_cab)
    ini = linha_cab + 1
    n = S.max_row
    for k in ("PESO TOTAL (kg)", "OF-TRECHO"):
        if k not in h:
            raise ValueError(f"coluna ausente na aba {aba}: {k}")
    qt_col = "QTDE (ORDEM)" if "QTDE (ORDEM)" in h else None

    def rng(col):
        return f"'{aba}'!${L(h[col])}${ini}:${L(h[col])}${LIM}"
    ativo = f'--({rng("OF-TRECHO")}<>"")'
    PES = rng("PESO TOTAL (kg)")
    QTD = rng(qt_col) if qt_col else None

    def formulas(cond):
        fs = [f"=SUMPRODUCT({cond},{ativo})"]
        fs.append(f"=SUMPRODUCT({cond},{ativo},{QTD})" if QTD else "=0")
        fs.append(f"=SUMPRODUCT({cond},{ativo},{PES})")
        return fs

    # linhas de dados (ignora linha de total, sem OF-TRECHO)
    dados = []
    for r in range(ini, n + 1):
        if S.cell(r, h["OF-TRECHO"]).value in (None, ""):
            continue
        dados.append(r)
    if not dados:
        raise ValueError("aba sem linhas")
    cards = {
        "ORDENS": f'=SUMPRODUCT({ativo})',
        "PEÇAS": f"=SUMPRODUCT({ativo},{QTD})" if QTD else "=0",
        "PESO TOTAL (kg)": f"=SUMPRODUCT({ativo},{PES})",
        "OBRAS-TRECHOS": len({S.cell(r, h["OF-TRECHO"]).value for r in dados}),
    }

    def natural(t):
        return [int(x) if x.isdigit() else x.lower() for x in re.split(r"(\d+)", str(t))]

    secoes = []                                    # (rótulo do bloco, cabeçalho da dimensão, [(rótulo, peso, cond)])
    dims = (("SETOR", "SETOR"), ("GRUPO LIC", "GRUPO LIC"), ("OBRA-TRECHO", "OF-TRECHO"), ("MATERIAL", "MATERIAL"),
            ("TIPO DE PINTURA", "TIPO DE PINTURA"), ("ESPESSURA (mm)", "ESPESSURA (mm)"))
    for rot_bloco, col in dims:
        if col == "GRUPO LIC" and grupos_ctx:
            cats = [(k, p, c) for k, p, c in grupos_ctx if p > 0]
        elif col in h:
            acc, bruto = {}, {}
            for r in dados:
                v = S.cell(r, h[col]).value
                if v in (None, "", "-") or (isinstance(v, str) and v.startswith("=")):
                    continue
                k = v.strip() if isinstance(v, str) else v
                acc[k] = acc.get(k, 0.0) + _num(S.cell(r, h["PESO TOTAL (kg)"]).value)
            cats = []
            for k, p in acc.items():
                lit = k.replace('"', '""') if isinstance(k, str) else repr(k)
                cats.append((k, p, (lambda _r, c=col, lit=lit, isstr=isinstance(k, str):
                                    f'--({_r(c)}="{lit}")' if isstr else f"--({_r(c)}={lit})")))
            cats = [c for c in cats if c[1] > 0]
        else:
            continue
        if not cats:
            continue
        if col == "OF-TRECHO":
            cats.sort(key=lambda c: natural(c[0]))
        else:
            cats.sort(key=lambda c: -c[1])
        secoes.append((rot_bloco, col, cats))
    if not secoes:
        raise ValueError("nenhuma dimensão com dados")

    ws = _novo_ws(wb, nome, NAVY)
    for c, w in zip("ABCDEFGHIJKLMN", (2, 38, 10, 10, 15, 10, 3, 13, 13, 13, 13, 13, 13, 2)):
        ws.column_dimensions[c].width = w
    MAX = 9
    titulo = "GRÁFICOS NÃO PREPARAÇÃO — visão geral"
    r = 1
    paginas = []
    for pg in [secoes[i:i + 2] for i in range(0, len(secoes), 2)]:
        r0 = r
        ws.row_dimensions[r].height = 8
        r += 1
        _cabecalho_titulo(ws, r, titulo, lote)
        r += 2
        spans = [(2, 2), (3, 5), (8, 10), (11, 13)]
        for (c1, c2), (nm_, fm_) in zip(spans, cards.items()):
            if c2 > c1:
                ws.merge_cells(start_row=r, start_column=c1, end_row=r, end_column=c2)
                ws.merge_cells(start_row=r + 1, start_column=c1, end_row=r + 1, end_column=c2)
            ws.cell(r, c1).value = nm_
            _f(ws.cell(r, c1), 8, True, "555555", PALE)
            ws.cell(r + 1, c1).value = fm_
            _f(ws.cell(r + 1, c1), 16, True, NAVY, PALE)
            ws.cell(r + 1, c1).number_format = "#,##0.0" if "PESO" in nm_ else "#,##0"
            for cc in range(c1, c2 + 1):
                ws.cell(r, cc).fill = PatternFill("solid", fgColor=PALE)
                ws.cell(r + 1, cc).fill = PatternFill("solid", fgColor=PALE)
        ws.row_dimensions[r + 1].height = 30
        r += 3
        for rot_bloco, col, cats in pg:
            top = cats[:MAX] if len(cats) <= MAX else cats[:MAX - 1]
            resto = cats[len(top):]
            linhas = []
            for k, p, cond in top:
                if col == "GRUPO LIC" and grupos_ctx:
                    linhas.append((k, formulas(cond(rng))))
                else:
                    c_fn = cond
                    linhas.append((k, [(lambda _r, f=c_fn: formulas(f(rng))[0]),
                                       (lambda _r, f=c_fn: formulas(f(rng))[1]),
                                       (lambda _r, f=c_fn: formulas(f(rng))[2])]))
            if resto:
                a_, b_ = r + 2, r + 1 + len(top)
                linhas.append((f"OUTROS ({len(resto)})", [f"={cards['ORDENS'][1:]}-SUM(C{a_}:C{b_})",
                                                          f"={cards['PEÇAS'][1:]}-SUM(D{a_}:D{b_})",
                                                          f"={cards['PESO TOTAL (kg)'][1:]}-SUM(E{a_}:E{b_})"]))
            nrows = len(linhas)
            HB = max(3 + nrows, 12)
            a1, b1, c_peso, c_cor = _tabela(ws, r, f"GRÁFICOS NÃO PREPARAÇÃO · POR {rot_bloco}",
                                            (col if col != "OF-TRECHO" else "OF-TRECHO", "ORDENS", "PEÇAS", "PESO (kg)", "% PESO"), linhas)
            tot = sum(c[1] for c in cats) or 1.0
            sh = [c[1] / tot for c in top] + ([sum(c[1] for c in resto) / tot] if resto else [])
            _pizza(ws, f"PESO (kg) POR {rot_bloco}", a1, b1, f"H{r}", sh, c_cor, c_peso, HB)
            for rw in range(r, r + HB):
                if (ws.row_dimensions[rw].height or 0) < 21:
                    ws.row_dimensions[rw].height = 21
            r += HB + 1
        ws.row_dimensions[r].height = 8
        r += 1
        rp = r
        ws.row_dimensions[rp].height = 44
        for cc in range(1, 15):
            ws.cell(rp, cc).border = Border(top=Side(style="medium", color=NAVY))
        r += 1
        ws.row_dimensions[r].height = 22
        ws.merge_cells(start_row=r, start_column=1, end_row=r, end_column=14)
        t = ws.cell(r, 1, '="Projeart — Gráficos Não Preparação — "&TEXT(DAY(TODAY()),"00")&"/"&TEXT(MONTH(TODAY()),"00")&"/"&YEAR(TODAY())')
        t.font = Font(name="Calibri", size=13, bold=True, color=NAVY)
        t.alignment = Alignment(horizontal="center", vertical="center")
        paginas.append((r0, rp, r))
        ws.row_breaks.append(Break(id=r))
        r += 1
    hmax = max(sum((ws.row_dimensions[q].height or 15) for q in range(a, b + 1)) for a, _, b in paginas)
    _ajustar_largura(ws, hmax)
    for a, rp, b in paginas:
        _logo_centro(ws, rp, logo_b64)
    _config_a4(ws, paginas[-1][2], False)
    return ws


# ───────────────────────── entrada principal e pós-processamento do .xlsx ─────────────────────────
def aplicar(wb, lote, logo_b64, grupos_ctx=None, log_fn=None):
    """Troca GESTÃO À VISTA e GRÁFICOS NÃO PREP pelas versões novas (e tira GRÁFICOS PREPARAÇÃO, substituída por elas).
    Cada troca só vale se a aba nova ficou pronta; se falhar, a aba antiga volta ao lugar. Devolve os nomes trocados."""
    _OFFS.clear()
    feitas = []
    trabalhos = (("GESTÃO À VISTA", "Preparação", lambda: construir_gestao_a_vista(wb, lote, logo_b64), ("GRÁFICOS PREPARAÇÃO",)),
                 ("GRÁFICOS NÃO PREP", "Não Preparação", lambda: construir_graficos_nao_prep(wb, lote, logo_b64, grupos_ctx), ()))
    for nome, aba_dados, construir, extras in trabalhos:
        if aba_dados not in wb.sheetnames:
            continue
        antiga, pos = _guardar_antiga(wb, nome)
        try:
            ws = construir()
            _concluir(wb, ws, antiga, pos, extras)
            feitas.append(nome)
        except Exception as ex:
            _desfazer(wb, nome, antiga)
            if log_fn:
                log_fn(f"⚠️  {nome} no padrão novo não foi montada ({ex}); ficou a versão anterior.")
    return feitas


def pos_processar_xlsx(caminho):
    """Depois do wb.save: afasta os rótulos das fatias pequenas (layout manual) e marca os formatos como não vinculados."""
    if not _OFFS:
        return
    tmp = caminho + ".gv.tmp"
    with zipfile.ZipFile(caminho) as zi, zipfile.ZipFile(tmp, "w", zipfile.ZIP_DEFLATED, compresslevel=1) as zo:
        for it in zi.infolist():
            d = zi.read(it.filename)
            if it.filename.startswith("xl/charts/chart") and it.filename.endswith(".xml"):
                x = d.decode("utf-8")
                for tit, lst in _OFFS.items():
                    if f">{tit}<" in x:
                        for i, dx, dy in lst:
                            x = x.replace(f'<dLbl><idx val="{i}"/>',
                                          f'<dLbl><idx val="{i}"/><layout><manualLayout><x val="{dx}"/><y val="{dy:.3f}"/></manualLayout></layout>', 1)
                x = re.sub(r'<numFmt formatCode="([^"]*)"\s*/>', r'<numFmt formatCode="\1" sourceLinked="0"/>', x)
                d = x.encode("utf-8")
            zo.writestr(it, d)
    shutil.move(tmp, caminho)
