# -*- coding: utf-8 -*-
"""
Avisos de roteirização AJUSTÁVEIS (Projeart / PPCP).

Cria, no relatório "Relatorio_Ordens_Fluxos_LOTE_xxx.xlsx":
  * aba  REGRAS AVISOS  — parâmetros editáveis (liga/desliga cada regra e muda os limites em mm);
  * coluna "AVISO ROTEIRIZAÇÃO" em  Não Preparação  e em  Ordens x DXF  (fórmulas vivas: mudou o
    parâmetro na aba REGRAS AVISOS, o aviso recalcula sozinho);
  * faixa vermelha em  ROTEIRIZAÇÃO FOCCO  (D4, mesmo padrão do aviso de SEQUÊNCIA DIVERGENTE da
    Preparação) + lista vermelha no fim da aba com as ordens que estão com aviso.

Regras (todas conferem NOME + COMPRIMENTO/DESENVOLVIMENTO; nome comparado sem espaço/traço/_/ponto):
  R1  Esticador (E1, E-3, "ESTICADOR"...) com maior lado <= limite (800) fora de Fluxo 2.
  R2  Perfil U/C curto (maior lado < 700 e esp <= 3,00) deveria ser Fluxo 4.
  R3  Perfiladeira L com espessura acima do máximo (3,00).
  R4  Perfiladeira sem dimensão (LARGURA/ALTURA vazias) — não dá para conferir.
  R5  Ordem com FLUXO que não aparece em Preparação, Não Preparação, PS PREP nem Desconsiderar
      ("órfã" — caso do E3 do lote 713).
"""
from __future__ import annotations

import copy
import re

from openpyxl.formatting.rule import FormulaRule
from openpyxl.styles import Alignment, Font, PatternFill, Border, Side
from openpyxl.utils import get_column_letter
from openpyxl.worksheet.datavalidation import DataValidation

NOME_REGRAS = "REGRAS AVISOS"
_REF = "'REGRAS AVISOS'!"
NOME_AVISOS = "AVISOS ROTEIRIZAÇÃO"
_AVR = "'AVISOS ROTEIRIZAÇÃO'!"
_FLUXOS = "Fluxo 1,Fluxo 2,Fluxo 3,Fluxo 4,LASER,Perfiladeira L1,Perfiladeira L2,Perfiladeira U e C,Terça Z"
_L0_AV = 6   # primeira linha de dados da aba AVISOS
_AMARELO = PatternFill(start_color="FFF2CC", end_color="FFF2CC", fill_type="solid")
_VERMELHO = PatternFill(start_color="F8B4B4", end_color="F8B4B4", fill_type="solid")
_FONTE_VERM = Font(color="9C0006", bold=True)
_AZUL = PatternFill(start_color="003366", end_color="003366", fill_type="solid")
_CINZA = PatternFill(start_color="EDEDED", end_color="EDEDED", fill_type="solid")
_FINO = Side(style="thin", color="BFBFBF")
_BORDA = Border(left=_FINO, right=_FINO, top=_FINO, bottom=_FINO)

# (id, descrição, ativa?, valor, unidade, explicação)
_REGRAS = [
    ("R1", "Esticador curto fora do Fluxo 2", "SIM", 800, "mm",
     "Esticador (nome tipo E1/E-3/ESTICADOR) com maior lado <= valor tem de ir para Fluxo 2; acima segue Perfiladeira U e C."),
    ("R2", "Perfil U/C curto deveria ser Fluxo 4", "SIM", 700, "mm",
     "Perfil U/C com maior lado < valor E espessura <= R2b vai para Fluxo 4 (Item 1 das regras)."),
    ("R2b", "  └ espessura máxima do U/C curto", "—", 3, "mm", "Usada pela R2."),
    ("R3", "Perfiladeira L com espessura acima do máximo", "SIM", 3, "mm",
     "Perfiladeira L1/L2 só aceita espessura <= valor."),
    ("R4", "Perfiladeira sem dimensão para conferir", "SIM", None, "",
     "LARGURA e ALTURA vazias/zero: o aviso pede para conferir o desenvolvimento."),
    ("R5", "Ordem fora de lista (órfã)", "SIM", None, "",
     "FLUXO preenchido, mas a ordem não aparece em Preparação, Não Preparação, PS PREP nem Desconsiderar."),
    ("R6", "Dobradeira PQ: desenvolvimento até", "—", 400, "mm", "Ao ajustar na aba AVISOS: peça com dobra e maior lado <= valor usa DOBRADEIRA PQ."),
    ("R7", "Dobradeira 3M: desenvolvimento até", "—", 3000, "mm", "Acima do valor da R6 e até este: DOBRADEIRA 3M; acima: DOBRADEIRA 6M."),
]
_TAB_MAQ = [("Fluxo 1", "GUILHOTINA 6M", "PUNCIONADEIRA P113"), ("Fluxo 2", "GUILHOTINA 3M", "PUNCIONADEIRA P51"),
            ("Fluxo 3", "PLASMA", "PLASMA"), ("Fluxo 4", "GUILHOTINA PQ", "PUNCIONADEIRA P51"), ("LASER", "LASER", "LASER")]
_LIN0 = 5  # primeira linha de regra
_ROW = {r[0]: _LIN0 + i for i, r in enumerate(_REGRAS)}


_T0 = _LIN0 + len(_REGRAS) + 3        # 1ª linha da tabela de máquinas
_TAB_F = f"{_REF}$A${_T0}:$A${_T0 + 4}"


def _tab(col):
    return f"{_REF}${col}${_T0}:${col}${_T0 + 4}"


def _c_ativa(i):
    return f"{_REF}$B${_ROW[i]}"


def _c_valor(i):
    return f"{_REF}$C${_ROW[i]}"


def _norm_xl(ref):
    return f'UPPER(SUBSTITUTE(SUBSTITUTE(SUBSTITUTE(SUBSTITUTE({ref}," ",""),"-",""),"_",""),".",""))'


def _esticador_xl(marca, desc):
    n = _norm_xl(marca)
    return (f'OR(ISNUMBER(SEARCH("ESTICADOR",{desc})),'
            f'AND(LEFT({n},1)="E",ISNUMBER(--MID({n},2,1))))')


def _num_esp_xl(ref):
    s = f'SUBSTITUTE({ref},".",",")'
    return (f'IFERROR((--LEFT({s},FIND(",",{s})-1))+(--MID({s},FIND(",",{s})+1,10))'
            f'/10^LEN(MID({s},FIND(",",{s})+1,10)),IFERROR(--{s},0))')


# ----------------------------------------------------------------------------------------------
def _fluxo_por_tamanho(maior_lado):
    """Sugestão de fluxo pelo maior lado (regra de tamanho): até 400 Fluxo 4 (PQ), até 3000 Fluxo 2 (3M), acima Fluxo 1 (6M)."""
    if not maior_lado or maior_lado <= 0:
        return ""
    return "Fluxo 4" if maior_lado <= 400 else ("Fluxo 2" if maior_lado <= 3000 else "Fluxo 1")


def _num(v):
    try:
        if v is None or v == "":
            return 0.0
        return float(str(v).replace(",", "."))
    except Exception:
        return 0.0


def _esticador_py(marca, desc):
    n = re.sub(r"[ \-_.]", "", str(marca or "").upper())
    return "ESTICADOR" in str(desc or "").upper() or bool(re.match(r"^E\d", n))


def _params(ws):
    """Lê (ativa, valor) de cada regra da aba REGRAS AVISOS (valores atuais)."""
    out = {}
    for rid, r in _ROW.items():
        a = str(ws.cell(r, 2).value or "").strip().upper()
        out[rid] = (a == "SIM", ws.cell(r, 3).value)
    return out


def _aba_regras(wb):
    if NOME_REGRAS in wb.sheetnames:
        ws = wb[NOME_REGRAS]
        return ws, False
    ws = wb.create_sheet(NOME_REGRAS, index=(wb.sheetnames.index("Resumo") + 1) if "Resumo" in wb.sheetnames else None)
    ws.sheet_properties.tabColor = "C00000"
    ws["A1"] = "REGRAS DOS AVISOS DE ROTEIRIZAÇÃO (ajustáveis)"
    ws["A1"].font = Font(bold=True, size=14, color="003366")
    ws["A2"] = ("Edite só as células AMARELAS (ATIVA = SIM/NÃO e VALOR). Os avisos das abas Não Preparação, Ordens x DXF e "
                "ROTEIRIZAÇÃO FOCCO recalculam sozinhos (Excel em Cálculo Automático ou F9).")
    ws["A2"].font = Font(italic=True, color="595959")
    ws["A3"] = ("Todas as regras conferem NOME da peça (sem espaço/traço/_/ponto) e COMPRIMENTO/DESENVOLVIMENTO (maior lado da "
                "LARGURA x ALTURA).")
    ws["A3"].font = Font(italic=True, color="595959")
    for j, t in enumerate(["REGRA", "ATIVA?", "VALOR", "UN", "DESCRIÇÃO", "O QUE O AVISO CONFERE"], 1):
        c = ws.cell(4, j, t)
        c.font = Font(bold=True, color="FFFFFF")
        c.fill = _AZUL
        c.alignment = Alignment(horizontal="center", vertical="center")
        c.border = _BORDA
    for rid, desc, ativa, val, un, expl in _REGRAS:
        r = _ROW[rid]
        ws.cell(r, 1, rid)
        ws.cell(r, 2, ativa)
        ws.cell(r, 3, val)
        ws.cell(r, 4, un)
        ws.cell(r, 5, desc)
        ws.cell(r, 6, expl)
        for j in range(1, 7):
            ws.cell(r, j).border = _BORDA
            ws.cell(r, j).alignment = Alignment(vertical="center", wrap_text=(j == 6))
        if ativa != "—":
            ws.cell(r, 2).fill = _AMARELO
            ws.cell(r, 2).alignment = Alignment(horizontal="center", vertical="center")
        if val is not None:
            ws.cell(r, 3).fill = _AMARELO
            ws.cell(r, 3).alignment = Alignment(horizontal="center", vertical="center")
    dv = DataValidation(type="list", formula1='"SIM,NÃO"', allow_blank=False)
    ws.add_data_validation(dv)
    for rid in ("R1", "R2", "R3", "R4", "R5"):
        dv.add(f"B{_ROW[rid]}")
    for col, w in zip("ABCDEF", (8, 10, 10, 6, 46, 100)):
        ws.column_dimensions[col].width = w
    t0 = _LIN0 + len(_REGRAS) + 2
    ws.cell(t0 - 1, 1, "MÁQUINAS POR FLUXO (usadas ao ajustar na aba AVISOS ROTEIRIZAÇÃO)").font = Font(bold=True, color="003366")
    for j, t in enumerate(["FLUXO", "CORTE", "FURO (punção)"], 1):
        c = ws.cell(t0, j, t)
        c.font = Font(bold=True, color="FFFFFF")
        c.fill = _AZUL
    for i, (f, co, fu) in enumerate(_TAB_MAQ, t0 + 1):
        for j, v in enumerate((f, co, fu), 1):
            c = ws.cell(i, j, v)
            c.border = _BORDA
            if j > 1:
                c.fill = _AMARELO
    ws.freeze_panes = "A5"
    return ws, True


def _estilo_cab(ref_cell, novo):
    novo.font = Font(bold=True, color=ref_cell.font.color.rgb if ref_cell.font and ref_cell.font.color and
                     isinstance(ref_cell.font.color.rgb, str) else "000000")
    novo.fill = PatternFill(start_color="F8B4B4", end_color="F8B4B4", fill_type="solid")
    novo.alignment = Alignment(horizontal="center", vertical="center", wrap_text=True)
    novo.border = ref_cell.border.copy() if ref_cell.border else _BORDA


# ----------------------------------------------------------------------------------------------
def _nao_prep(wb, par):
    """Coluna S 'AVISO ROTEIRIZAÇÃO' (+T maior lado, +U esp. num) em Não Preparação. Devolve achados."""
    ws = wb["Não Preparação"]
    cab = 6
    ultima = cab
    for r in range(cab + 1, ws.max_row + 1):
        if ws.cell(r, 4).value not in (None, "") and str(ws.cell(r, 1).value or "").strip():
            ultima = r
    cS, cT, cU = 19, 20, 21
    for col, txt, w in ((cS, "AVISO ROTEIRIZAÇÃO", 70), (cT, "MAIOR LADO (mm)", 12), (cU, "ESP. (nº)", 9), (22, "AVISO (bruto)", 12)):
        c = ws.cell(cab, col, txt)
        _estilo_cab(ws.cell(cab, 18), c)
        ws.column_dimensions[get_column_letter(col)].width = w
    achados = []
    for r in range(cab + 1, ultima + 1):
        setor = str(ws.cell(r, 2).value or "")
        marca, desc = ws.cell(r, 8).value, ws.cell(r, 10).value
        ws.cell(r, cT, f"=MAX(N(L{r}),N(M{r}))")
        ws.cell(r, cU, "=" + _num_esp_xl(f"F{r}"))
        for col in (cT, cU):
            ws.cell(r, col).fill = _CINZA
            ws.cell(r, col).font = Font(color="7F7F7F")
        est = _esticador_xl(f"H{r}", f"J{r}")
        eh_uc = f'B{r}="PERFILADEIRA U/C"'
        eh_l = f'LEFT(B{r},14)="PERFILADEIRA L"'
        corpo = (f'IF(AND({_c_ativa("R1")}="SIM",{eh_uc},{est},T{r}>0,T{r}<={_c_valor("R1")}),'
                 f'"⚠ Esticador de "&T{r}&" mm (≤ "&{_c_valor("R1")}&") deveria ser Fluxo 2 (Preparação). ","")&'
                 f'IF(AND({_c_ativa("R2")}="SIM",{eh_uc},T{r}>0,T{r}<{_c_valor("R2")},U{r}>0,U{r}<={_c_valor("R2b")}),'
                 f'"⚠ Perfil U/C curto ("&T{r}&" mm < "&{_c_valor("R2")}&", esp ≤ "&{_c_valor("R2b")}&") deveria ser Fluxo 4. ","")&'
                 f'IF(AND({_c_ativa("R3")}="SIM",{eh_l},U{r}>{_c_valor("R3")}),'
                 f'"⚠ Perfiladeira L com espessura "&U{r}&" > "&{_c_valor("R3")}&" mm. ","")&'
                 f'IF(AND({_c_ativa("R4")}="SIM",T{r}=0),"⚠ Sem LARGURA/ALTURA: conferir o desenvolvimento. ","")')
        ws.cell(r, 22, f'=IF(LEFT(B{r},12)<>"PERFILADEIRA","",TRIM({corpo}))')
        ws.cell(r, 22).fill = _CINZA
        ws.cell(r, 22).font = Font(color="7F7F7F")
        f = (f'=IF(LEFT(B{r},12)<>"PERFILADEIRA","—",IF(IF(ISNUMBER(D{r}),COUNTIFS({_AVR}$C:$C,D{r},{_AVR}$H:$H,"<>"),COUNTIFS({_AVR}$B:$B,E{r},{_AVR}$D:$D,C{r},{_AVR}$H:$H,"<>"))>0,'
             f'"✔ ajustado na aba AVISOS (esta linha sai daqui ao gerar de novo)",IF(V{r}="","✔ OK","Aba Não Preparação, posição "&E{r}&": "&V{r})))')
        ws.cell(r, cS, f)
        # --- achado estático (mesmo critério, valores atuais) para a lista da FOCCO ---
        if setor.startswith("PERFILADEIRA"):
            mx = max(_num(ws.cell(r, 12).value), _num(ws.cell(r, 13).value))
            esp = _num(ws.cell(r, 6).value)
            msg = []
            sug = ""
            a, v = par["R1"]
            if a and setor == "PERFILADEIRA U/C" and _esticador_py(marca, desc) and 0 < mx <= _num(v):
                msg.append(f"Esticador de {mx:g} mm (≤ {_num(v):g}) deveria ser Fluxo 2 (Preparação)"); sug = "Fluxo 2"
            a, v = par["R2"]
            if a and setor == "PERFILADEIRA U/C" and 0 < mx < _num(v) and 0 < esp <= _num(par["R2b"][1]):
                msg.append(f"Perfil U/C curto ({mx:g} mm) deveria ser Fluxo 4"); sug = "Fluxo 4"
            a, v = par["R3"]
            if a and setor.startswith("PERFILADEIRA L") and esp > _num(v):
                msg.append(f"Perfiladeira L com espessura {esp:g} > {_num(v):g} mm")
            if par["R4"][0] and mx == 0:
                msg.append("Sem LARGURA/ALTURA: conferir o desenvolvimento")
            if msg:
                achados.append(("Não Preparação", "; ".join(msg), str(ws.cell(r, 3).value), str(ws.cell(r, 5).value),
                                str(ws.cell(r, 4).value), setor, str(ws.cell(r, 16).value or ""), sug))
    ws.conditional_formatting.add(f"A{cab+1}:V{ultima}", FormulaRule(
        formula=[f'ISNUMBER(SEARCH("⚠",$S{cab+1}))'], fill=_VERMELHO, font=_FONTE_VERM))
    if ws.auto_filter.ref:
        ws.auto_filter.ref = f"A{cab}:{get_column_letter(max(22, ws.max_column))}{ultima}"
    return ultima, achados


def _ordens_dxf(wb, par):
    """Coluna 'AVISO ROTEIRIZAÇÃO' em Ordens x DXF. Devolve achados (órfãs + esticador)."""
    ws = wb["Ordens x DXF"]
    cab = {c.value: c.column for c in ws[1] if c.value}
    col = cab.get("AVISO ROTEIRIZAÇÃO") or ws.max_column + 1
    L = get_column_letter(col)
    c = ws.cell(1, col, "AVISO ROTEIRIZAÇÃO")
    _estilo_cab(ws.cell(1, col - 1), c)
    ws.column_dimensions[L].width = 70
    g = lambda n: get_column_letter(cab[n])  # noqa: E731
    cO, cI, cB, cS, cAD = g("LARGURA (mm)"), g("FLUXO"), g("NUM ORDEM"), g("POSIÇÃO"), g("SETOR")
    cA, cX = g("ALTURA (mm)"), g("DESCRIÇÃO DO ITEM")
    cF = g("OF-TRECHO")
    cT = g("STATUS") if "STATUS" in cab else cI

    def listas(ws_n, col_ord):
        return {str(v) for (v,) in ws_n.iter_rows(min_col=col_ord, max_col=col_ord, values_only=True) if v not in (None, "")}
    ids = set()
    ids |= listas(wb["Preparação"], 5)
    ids |= listas(wb["Não Preparação"], 4)
    if "PS PREP" in wb.sheetnames:
        ids |= listas(wb["PS PREP"], 4)
    if "ORDENS PARA DESCONSIDERAR" in wb.sheetnames:
        ids |= listas(wb["ORDENS PARA DESCONSIDERAR"], 3)
    pares = set()                                                     # DXF sem ordem: aparece nas listas como "ORDEM MANUAL" -> acha por OF-TRECHO|POSIÇÃO
    for n_ in ("Preparação", "Não Preparação", "PS PREP", "ORDENS PARA DESCONSIDERAR"):
        if n_ in wb.sheetnames:
            pares |= _pares(wb[n_])

    def _cols_lista(n_):
        w_ = wb[n_]
        for hr in range(1, 9):
            c_ = {str(c.value): get_column_letter(c.column) for c in w_[hr] if c.value}
            if "POSIÇÃO" in c_ and "OF-TRECHO" in c_:
                return c_["OF-TRECHO"], c_["POSIÇÃO"]
        return None
    achados = []
    for r in range(2, ws.max_row + 1):
        if ws.cell(r, cab["NUM ORDEM"]).value in (None, ""):
            continue
        mx = f"MAX(N({cO}{r}),N({cA}{r}))"
        est = _esticador_xl(f"{cS}{r}", f"{cX}{r}")
        em_lista_xl = (f'IF(ISNUMBER({cB}{r}),COUNTIF(Preparação!$E:$E,{cB}{r})+COUNTIF(\'Não Preparação\'!$D:$D,{cB}{r})'
                       f'+COUNTIF(\'PS PREP\'!$D:$D,{cB}{r})+COUNTIF(\'ORDENS PARA DESCONSIDERAR\'!$C:$C,{cB}{r}),'
                       + "+".join(f"COUNTIFS('{n_}'!${_cols_lista(n_)[0]}:${_cols_lista(n_)[0]},{cF}{r},'{n_}'!${_cols_lista(n_)[1]}:${_cols_lista(n_)[1]},{cS}{r})"
                                  for n_ in ("Preparação", "Não Preparação", "PS PREP", "ORDENS PARA DESCONSIDERAR") if n_ in wb.sheetnames and _cols_lista(n_))
                       + ')')
        orf = (f'IF({em_lista_xl}=0,'
               f'IF(OR({cI}{r}="-",{cI}{r}=""),"⚠ SEM ROTEIRO (setor "&{cAD}{r}&", status "&{cT}{r}&"): ordem sem fluxo/pasta, '
               f'não aparece em nenhuma lista e NÃO será impressa. ","⚠ FORA DE LISTA (setor "&{cAD}{r}&", fluxo "&{cI}{r}&"): não aparece em Preparação nem Não Preparação. "),"")')
        es = (f'IF(AND({_c_ativa("R1")}="SIM",LEFT({cI}{r},18)="Perfiladeira U e C",{est},{mx}>0,{mx}<={_c_valor("R1")}),'
              f'"⚠ Esticador de "&{mx}&" mm (≤ "&{_c_valor("R1")}&") em "&{cI}{r}&": deveria ser Fluxo 2. ","")')
        ws.cell(r, col, f'=IF(AND(OR({cI}{r}="-",{cI}{r}=""),{cAD}{r}<>"PREPARAÇÃO"),"",IF(IF(ISNUMBER({cB}{r}),COUNTIFS({_AVR}$C:$C,{cB}{r},{_AVR}$H:$H,"<>"),COUNTIFS({_AVR}$B:$B,{cS}{r},{_AVR}$D:$D,{cF}{r},{_AVR}$H:$H,"<>"))>0,"",'
                        f'IF(TRIM(IF({_c_ativa("R5")}="SIM",{orf},"")&{es})="","","Aba Ordens x DXF, posição "&{cS}{r}&": "&'
                        f'IF({_c_ativa("R5")}="SIM",{orf},"")&{es})))')
        # estático
        fl = str(ws.cell(r, cab["FLUXO"]).value or "")
        sem_fluxo = fl in ("-", "")
        if sem_fluxo and str(ws.cell(r, cab["SETOR"]).value or "").strip().upper() != "PREPARAÇÃO":
            continue
        msg = []
        _o, _of, _ps = ws.cell(r, cab["NUM ORDEM"]).value, ws.cell(r, cab["OF-TRECHO"]).value, ws.cell(r, cab["POSIÇÃO"]).value
        _fora = (str(_o) not in ids) if _real(_o) else (f"{_of}|{_ps}" not in pares)
        if par["R5"][0] and _fora:
            st = ws.cell(r, cab["STATUS"]).value if "STATUS" in cab else ""
            if sem_fluxo:
                msg.append(f"SEM ROTEIRO (setor {ws.cell(r, cab['SETOR']).value}, status {st}): ordem sem fluxo/pasta, "
                           "não aparece em nenhuma lista e NÃO será impressa")
            else:
                msg.append(f"FORA DE LISTA (setor {ws.cell(r, cab['SETOR']).value}, fluxo {fl}): não aparece em Preparação nem Não Preparação")
        mxv = max(_num(ws.cell(r, cab["LARGURA (mm)"]).value), _num(ws.cell(r, cab["ALTURA (mm)"]).value))
        if (par["R1"][0] and fl.startswith("Perfiladeira U e C")
                and _esticador_py(ws.cell(r, cab["POSIÇÃO"]).value, ws.cell(r, cab["DESCRIÇÃO DO ITEM"]).value)
                and 0 < mxv <= _num(par["R1"][1])):
            msg.append(f"Esticador de {mxv:g} mm (≤ {_num(par['R1'][1]):g}) em {fl}: deveria ser Fluxo 2")
        if msg:
            achados.append(("Ordens x DXF", "; ".join(msg), str(ws.cell(r, cab["OF-TRECHO"]).value),
                            str(ws.cell(r, cab["POSIÇÃO"]).value), str(ws.cell(r, cab["NUM ORDEM"]).value), fl,
                            str(ws.cell(r, cab["PLANEJADOR"]).value or ""),
                            ("Fluxo 2" if any("Esticador" in m for m in msg) else
                             (_fluxo_por_tamanho(mxv) if sem_fluxo else "")), r))
    ws.conditional_formatting.add(f"A2:{L}{ws.max_row}", FormulaRule(
        formula=[f'ISNUMBER(SEARCH("⚠",${L}2))'], fill=_VERMELHO, font=_FONTE_VERM))
    if ws.auto_filter.ref:
        ws.auto_filter.ref = f"A1:{L}{ws.max_row}"
    return L, achados


def _focco(wb, ult_np, col_od, achados, n_od):
    ws = wb["ROTEIRIZAÇÃO FOCCO"]
    # limpa bloco anterior de avisos (reaplicação)
    ini = None
    for r in range(1, ws.max_row + 1):
        if str(ws.cell(r, 1).value or "").startswith("⚠ AVISOS DE ROTEIRIZAÇÃO"):
            ini = r
            break
    if ini:
        for r in range(ini, ws.max_row + 1):
            for c in range(1, 10):
                ws.cell(r, c).value = None
                ws.cell(r, c).fill = PatternFill(fill_type=None)
                ws.cell(r, c).font = Font()
    base = ini or (ws.max_row + 3)
    n_live = (f"COUNTIF('Não Preparação'!S7:S{ult_np},\"*⚠*\")+COUNTIF('Ordens x DXF'!{col_od}2:{col_od}{n_od},\"*⚠*\")")
    # faixa vermelha no topo (padrão do aviso de SEQUÊNCIA DIVERGENTE da Preparação)
    for rng in list(ws.merged_cells.ranges):
        if str(rng).startswith("D4"):
            ws.unmerge_cells(str(rng))
    ws.merge_cells("D4:I5")
    ws["D4"] = (f'=IF(({n_live})=0,"","⚠️ "&({n_live})&" aviso(s) de ROTEIRIZAÇÃO: veja a aba AVISOS ROTEIRIZAÇÃO '
                f'(aba, posição e motivo) e ajuste lá. Corrija antes de enviar ao FOCCO.")')
    ws["D4"].font = Font(bold=True, color="C00000")
    ws["D4"].alignment = Alignment(wrap_text=True, horizontal="left", vertical="center")
    if not achados:                                  # tudo certo: nada vermelho, nenhum bloco
        return None
    n = len(achados)
    pend = f"COUNTBLANK({_AVR}$H${_L0_AV}:$H${_L0_AV + n - 1})"
    ws.cell(base, 1, f'=IF({pend}=0,"","⚠ AVISOS DE ROTEIRIZAÇÃO — fora da lista de concatenar (ajuste na aba AVISOS ROTEIRIZAÇÃO; some sozinho ao ajustar)")')
    ws.cell(base, 1).font = Font(bold=True, color="C00000", size=12)
    cab = ["MOTIVO DO AVISO", "OBRA E TRECHO", "POSIÇÃO", "ORDEM", "FLUXO / SETOR ATUAL", "ABA DE ORIGEM", "PLANEJADOR"]
    for j, t in enumerate(cab, 1):
        c = ws.cell(base + 1, j, f'=IF({pend}=0,"","{t}")')
        c.alignment = Alignment(horizontal="center", wrap_text=True)
    ws.conditional_formatting.add(f"A{base + 1}:G{base + 1}", FormulaRule(
        formula=[f'$A{base + 1}<>""'], fill=_AZUL, font=Font(bold=True, color="FFFFFF")))
    for i, a_ in enumerate(achados):
        k = _L0_AV + i
        aba, msg, oft, pos, ordem, fl, plan = a_[:7]
        r = base + 2 + i
        for j, v in enumerate((msg, oft, pos, ordem, fl, aba, plan), 1):
            lit = '"' + str(v).replace('"', '""') + '"'
            c = ws.cell(r, j, f'=IF({_AVR}$H${k}="",{lit},"")')
            c.alignment = Alignment(wrap_text=(j == 1), vertical="top")
    ws.conditional_formatting.add(f"A{base + 2}:G{base + 1 + n}", FormulaRule(
        formula=[f'$A{base + 2}<>""'], fill=_VERMELHO, font=_FONTE_VERM))
    return base


def _aba_avisos(wb, achados, ws_od, cab_od):
    """Aba AVISOS ROTEIRIZAÇÃO: lista (aba, posição, ordem, motivo) + colunas amarelas para AJUSTAR.
    O ajuste digitado aqui vira o FLUXO / SEQUÊNCIA da linha na Ordens x DXF (e o aviso some)."""
    if NOME_AVISOS in wb.sheetnames:
        del wb[NOME_AVISOS]
    ws = wb.create_sheet(NOME_AVISOS, index=0)
    ws["A1"] = "AVISOS DE ROTEIRIZAÇÃO"
    ws["A1"].font = Font(bold=True, size=14, color="003366")
    if not achados:
        ws["A3"] = "Nenhum aviso: todas as ordens estão dentro das regras (aba REGRAS AVISOS)."
        ws["A3"].font = Font(color="595959")
        return
    ws.sheet_properties.tabColor = "C00000"
    ws["A2"] = ("Digite o ajuste nas células AMARELAS (FLUXO CORRETO e, se quiser, SEQUÊNCIA CORRETA). A linha da Ordens x DXF passa a "
                "usar o que você digitou e o aviso some. Preparação / ROTEIRIZAÇÃO FOCCO só incluem a ordem ao gerar o relatório de novo.")
    ws["A2"].font = Font(italic=True, color="595959")
    ws["A3"] = f"{len(achados)} aviso(s)"
    ws["A3"].font = Font(bold=True, color="C00000")
    cab = ["ABA", "POSIÇÃO", "NUM ORDEM", "OF-TRECHO", "MOTIVO DO AVISO", "FLUXO ATUAL", "SUGESTÃO",
           "FLUXO CORRETO (ajustar)", "SEQUÊNCIA CORRETA (opcional)", "SITUAÇÃO",
           "TEM FURO?", "TEM DOBRA?", "DESENVOLVIMENTO (mm)", "", "CORTE", "FURO", "DOBRA", "SEQUÊNCIA AUTOMÁTICA", "SEQUÊNCIA FINAL", "ENTRA NA PREPARAÇÃO?"]
    for j, t in enumerate(cab, 1):
        c = ws.cell(_L0_AV - 1, j, t)
        c.font = Font(bold=True, color="FFFFFF")
        c.fill = _AZUL
        c.alignment = Alignment(horizontal="center", vertical="center", wrap_text=True)
        c.border = _BORDA
    dv = DataValidation(type="list", formula1=f'"{_FLUXOS}"', allow_blank=True)
    ws.add_data_validation(dv)
    primeira = {}
    mapa0 = {_k(ws_od.cell(r, cab_od["NUM ORDEM"]).value, ws_od.cell(r, cab_od["OF-TRECHO"]).value, ws_od.cell(r, cab_od["POSIÇÃO"]).value): r
             for r in range(2, ws_od.max_row + 1)}
    base_info = {}
    if "BASE DE DADOS" in wb.sheetnames:
        wsb = wb["BASE DE DADOS"]
        cb = {c.value: c.column for c in wsb[1] if c.value}
        if "ORDEM" in cb:
            for rb in range(2, wsb.max_row + 1):
                o_ = str(wsb.cell(rb, cb["ORDEM"]).value)
                base_info.setdefault(o_, {"dobra": str(wsb.cell(rb, cb["DOBRA"]).value or "").strip().upper() if "DOBRA" in cb else "",
                                          "furo": str(wsb.cell(rb, cb["FURAÇÃO"]).value or "").strip().upper() if "FURAÇÃO" in cb else ""})
    dv_sn = DataValidation(type="list", formula1='"SIM,NÃO"', allow_blank=False)
    ws.add_data_validation(dv_sn)
    for k, a_ in enumerate(achados, _L0_AV):
        aba, msg, oft, pos, ordem, fl, plan = a_[:7]
        sug = a_[7] if len(a_) > 7 else ""
        for j, v in enumerate((aba, pos, int(ordem) if str(ordem).isdigit() else ordem, oft, msg, fl, sug), 1):
            c = ws.cell(k, j, v)
            c.border = _BORDA
            c.alignment = Alignment(wrap_text=(j == 5), vertical="top")
        for j in (8, 9):
            ws.cell(k, j).fill = _AMARELO
            ws.cell(k, j).border = _BORDA
        dv.add(f"H{k}")
        chave_ = _k(ordem, oft, pos)
        orow = mapa0.get(chave_)
        if orow:
            vf = str(ws_od.cell(orow, cab_od["TEM FURO?"]).value or "").upper() if "TEM FURO?" in cab_od else ""
            vd = str(ws_od.cell(orow, cab_od["DOBRA"]).value or "").strip().upper() if "DOBRA" in cab_od else ""
            bd = base_info.get(str(ordem), {})                       # sem DXF: a BASE DE DADOS (Focco) ainda diz se tem dobra/furação
            if vd in ("", "-", "NÃO", "NAO") and bd.get("dobra", "").startswith("DOBRADEIRA"):
                vd = bd["dobra"]
            if not vf.startswith("S") and bd.get("furo", "") == "SIM":
                vf = "SIM"
            dv_ = max(_num(ws_od.cell(orow, cab_od["LARGURA (mm)"]).value), _num(ws_od.cell(orow, cab_od["ALTURA (mm)"]).value))
            ws.cell(k, 11, "SIM" if vf.startswith("S") else "NÃO")
            ws.cell(k, 12, "NÃO" if vd in ("", "-", "NÃO", "NAO") else "SIM")
            ws.cell(k, 13, dv_)
        H = f"$H{k}"
        ws.cell(k, 15, f'=IF({H}="","",IFERROR(INDEX({_tab("B")},MATCH({H},{_TAB_F},0)),""))')
        ws.cell(k, 16, f'=IF({H}="","",IF(OR({H}="Fluxo 3",{H}="LASER"),O{k},IF(K{k}="SIM",IFERROR(INDEX({_tab("C")},MATCH({H},{_TAB_F},0)),"-"),"-")))')
        # Perfiladeira L / U e C é NÃO PREPARAÇÃO: não passa por máquina da Preparação (guilhotina/dobradeira) - a sequência é só o fluxo
        ws.cell(k, 17, f'=IF({H}="","",IF(OR(LEFT({H},12)="Perfiladeira",L{k}<>"SIM"),"-",IF(M{k}<={_c_valor("R6")},"DOBRADEIRA PQ",IF(M{k}<={_c_valor("R7")},"DOBRADEIRA 3M","DOBRADEIRA 6M"))))')
        ws.cell(k, 18, f'=IF({H}="","",IF(LEFT({H},12)="Perfiladeira",{H},O{k}&IF(AND(P{k}<>"-",P{k}<>O{k})," > "&P{k},"")&IF(Q{k}<>"-"," > "&Q{k},"")))')
        ws.cell(k, 19, f'=IF({H}="","",IF(I{k}<>"",I{k},R{k}))')
        ws.cell(k, 20, f'=IF(ISNUMBER(MATCH({H},{{"Fluxo 1","Fluxo 2","Fluxo 3","Fluxo 4","LASER"}},0)),"SIM","NÃO")')
        ws.cell(k, 10, f'=IF(H{k}="","⚠ pendente",IF(AND(OR(H{k}="Fluxo 1",H{k}="Fluxo 2",H{k}="Fluxo 4"),Q{k}<>"-",RIGHT(Q{k},2)<>RIGHT(O{k},2)),'
                       f'"⚠ "&Q{k}&" não combina com "&H{k}&" (escolha outro fluxo ou digite a sequência)",'
                       f'"✔ ajustado: "&H{k}&" | "&S{k}&IF(T{k}="SIM"," (entra na Preparação e na FOCCO)","")))')
        for jj in range(10, 21):
            ws.cell(k, jj).border = _BORDA
            if jj > 10:
                ws.cell(k, jj).fill = _AMARELO if jj in (11, 12) else _CINZA     # TEM FURO?/TEM DOBRA? editáveis (sem DXF não dá para medir)
        dv_sn.add(f"K{k}:L{k}")
        primeira.setdefault(chave_, k)
    ult = _L0_AV + len(achados) - 1
    ws.conditional_formatting.add(f"A{_L0_AV}:G{ult}", FormulaRule(
        formula=[f'$H{_L0_AV}=""'], fill=_VERMELHO, font=_FONTE_VERM))
    ws.conditional_formatting.add(f"J{_L0_AV}:J{ult}", FormulaRule(
        formula=[f'LEFT($J{_L0_AV},1)="⚠"'], fill=_VERMELHO, font=_FONTE_VERM))
    for col, w in zip("ABCDEFGHIJKLMNOPQRST", (16, 10, 12, 12, 70, 20, 12, 22, 40, 50, 10, 10, 14, 3, 20, 22, 18, 50, 50, 14)):
        ws.column_dimensions[col].width = w
    ws.freeze_panes = f"A{_L0_AV}"
    # liga a Ordens x DXF ao que for digitado aqui (se vazio, mantém o valor original)
    ligacoes = {}
    for chave, k in primeira.items():
        r = mapa0.get(chave)
        if not r:
            continue
        orig_vals = {n: ws_od.cell(r, cab_od[n]).value for n in cab_od}
        ligacoes[chave] = (k, r, orig_vals)
        for nome, colav in (("FLUXO", "H"), ("CORTE", "O"), ("FURO", "P"), ("DOBRA", "Q"), ("SEQUÊNCIA DE ROTEIRO", "S")):
            if nome not in cab_od:
                continue
            c = ws_od.cell(r, cab_od[nome])
            if isinstance(c.value, str) and c.value.startswith("="):
                continue
            orig = str(c.value or "").replace('"', '""')
            c.value = f'=IF({_AVR}$H${k}="","{orig}",{_AVR}{colav}{k})'
    _ligar_prep_focco(wb, ligacoes)


def _real(ordem):
    """True quando NUM ORDEM é um número de ordem do Focco (DXF sem ordem vem como '-' ou 'ORDEM MANUAL')."""
    return str(ordem).strip().isdigit()


def _k(ordem, oft, pos):
    """Chave de UMA linha: a própria ordem, ou OF-TRECHO|POSIÇÃO quando o DXF não tem ordem ('-' vale para várias peças)."""
    return str(ordem).strip() if _real(ordem) else f"{oft}|{pos}"


def _pares(ws):
    """Conjunto 'OF-TRECHO|POSIÇÃO' de uma aba de lista (cabeçalho nas primeiras linhas)."""
    for hr in range(1, 9):
        cab = {str(c.value): c.column for c in ws[hr] if c.value}
        if "POSIÇÃO" in cab and "OF-TRECHO" in cab:
            i_of, i_pos = cab["OF-TRECHO"] - 1, cab["POSIÇÃO"] - 1
            return {f"{r[i_of]}|{r[i_pos]}" for r in ws.iter_rows(min_row=hr + 1, max_col=max(i_of, i_pos) + 1, values_only=True)
                    if r[i_pos] not in (None, "")}
    return set()


def _lit(v):
    if isinstance(v, bool) or v is None:
        return '""'
    if isinstance(v, (int, float)):
        return repr(v)
    return '"' + str(v).replace('"', '""') + '"'


def _ligar_prep_focco(wb, ligacoes):
    """Linhas VIVAS no fim da Preparação e da ROTEIRIZAÇÃO FOCCO: ficam em branco até alguém escolher um fluxo da Preparação
    (Fluxo 1-4 / LASER) na aba AVISOS ROTEIRIZAÇÃO; aí a ordem aparece já com CORTE/FURO/DOBRA/SEQUÊNCIA e entra na concatenação."""
    if not ligacoes:
        return
    P = wb["Preparação"]
    cabp = {c.value: c.column for c in P[1] if c.value}
    ult = P.max_row
    while ult > 1 and P.cell(ult, 1).value in (None, ""):
        ult -= 1
    din = {"FLUXO": "H", "SEQUÊNCIA DE ROTEIRO": "S", "CORTE": "O", "FURO": "P", "DOBRA": "Q"}
    for i, (ordem, (k, _r, ov)) in enumerate(ligacoes.items(), 1):
        row = ult + i
        for c in range(1, P.max_column + 1):
            P.cell(row, c)._style = copy.copy(P.cell(ult, c)._style)
        gate = f'{_AVR}$T${k}="SIM"'
        for h, col in cabp.items():
            if h in din:
                v = f'{_AVR}{din[h]}{k}'
            else:
                src = "LOTE OF" if h == "LOTE" else h
                lit = "PREPARAÇÃO" if h == "CENTRO DE CUSTO" else ov.get(src)
                v = _lit(lit)
            P.cell(row, col, f'=IF({gate},{v},"")')
    if P.auto_filter.ref:
        P.auto_filter.ref = f"A1:{get_column_letter(P.max_column)}{ult + len(ligacoes)}"
    # ---- FOCCO ----
    F = wb["ROTEIRIZAÇÃO FOCCO"]
    n = len(ligacoes)
    fu = 7
    while F.cell(fu + 1, 4).value not in (None, ""):
        fu += 1
    ate = F.max_row
    if ate > fu:                                      # empurra o que estiver abaixo (total etc.) para baixo
        F.move_range(f"A{fu + 1}:I{ate}", rows=n)
    B = wb["BASE DE DADOS"]
    cb = {c.value: c.column for c in B[1] if c.value}
    dem = {}
    if "ORDEM" in cb and "DESC TECNICA DEMANDA" in cb:
        for r in range(2, B.max_row + 1):
            dem.setdefault(str(B.cell(r, cb["ORDEM"]).value), B.cell(r, cb["DESC TECNICA DEMANDA"]).value)
    A = wb["AUX_CONCATENAR"] if "AUX_CONCATENAR" in wb.sheetnames else None
    modelo = A.cell(fu, 1).value if A is not None else None
    for i, (ordem, (k, _r, ov)) in enumerate(ligacoes.items(), 1):
        row = fu + i
        for c in range(1, 8):
            F.cell(row, c)._style = copy.copy(F.cell(fu, c)._style)
        gate = f'{_AVR}$T${k}="SIM"'
        vals = (f'{_AVR}S{k}', _lit(ov.get("OF-TRECHO")), _lit(ov.get("POSIÇÃO")),
                _lit(int(ov.get("NUM ORDEM")) if _real(ov.get("NUM ORDEM")) else ov.get("NUM ORDEM")), f'{_AVR}H{k}',
                _lit(dem.get(str(ov.get("NUM ORDEM")))), _lit(ov.get("PLANEJADOR")))
        for c, v in enumerate(vals, 1):
            F.cell(row, c, f'=IF({gate},{v},"")')
        if A is not None and isinstance(modelo, str):
            f = re.sub(rf"(?<![0-9])A{fu - 1}(?![0-9])", f"A{row - 1}", modelo)
            f = re.sub(rf"D{fu}(?![0-9])", f"D{row}", f)
            A.cell(row, 1, f)
    novo = fu + n
    if F.auto_filter.ref:
        F.auto_filter.ref = f"A6:G{novo}"
    for ref in ("D2", "H2"):
        v = F[ref].value
        if isinstance(v, str):
            v = re.sub(rf"D7:D{fu}(?![0-9])", f"D7:D{novo}", v)
            v = re.sub(rf"(AUX_CONCATENAR'?!A){fu}(?![0-9])", rf"\g<1>{novo}", v)
            F[ref] = v


def _resumo(wb, achados):
    if "Resumo" not in wb.sheetnames:
        return
    ws = wb["Resumo"]
    for r in range(1, ws.max_row + 1):
        if str(ws.cell(r, 1).value or "").startswith("⚠️ Avisos de roteirização"):
            ws.cell(r, 2, len(achados))
            ws.cell(r, 1).font = Font(bold=True, color="C00000") if achados else Font()
            return
    r = ws.max_row + 2
    ws.cell(r, 1, "⚠️ Avisos de roteirização (aba REGRAS AVISOS)")
    ws.cell(r, 2, len(achados))
    if achados:
        ws.cell(r, 1).font = Font(bold=True, color="C00000")


def aplicar(wb, lote=None, log_fn=None):
    """Aplica avisos ajustáveis ao workbook gerado. Devolve a lista de achados."""
    log = log_fn or (lambda *_: None)
    for n in ("Não Preparação", "Ordens x DXF", "ROTEIRIZAÇÃO FOCCO", "Preparação"):
        if n not in wb.sheetnames:
            log(f"⚠ avisos_roteirizacao: aba '{n}' ausente — avisos não aplicados.")
            return None
    ws_r, _novo = _aba_regras(wb)
    par = _params(ws_r)
    _aba_avisos(wb, [], wb["Ordens x DXF"], {c.value: c.column for c in wb["Ordens x DXF"][1] if c.value})  # cria já (fórmulas referenciam)
    ult_np, ach_np = _nao_prep(wb, par)
    col_od, ach_od = _ordens_dxf(wb, par)
    achados = ach_od + ach_np
    _aba_avisos(wb, achados, wb["Ordens x DXF"], {c.value: c.column for c in wb["Ordens x DXF"][1] if c.value})
    _focco(wb, ult_np, col_od, achados, wb["Ordens x DXF"].max_row)
    _resumo(wb, achados)
    try:                                             # AVISOS é a 1ª aba e a que abre: só ela selecionada (duas selecionadas = abas agrupadas)
        wb.active = 0
        for _w in wb.worksheets:
            _w.sheet_view.tabSelected = (_w.title == NOME_AVISOS)
    except Exception:
        pass
    log(f"🟥 Avisos de roteirização: {len(achados)} ordem(ns) com aviso" if achados else "✔ Avisos de roteirização: nenhum")
    return achados
