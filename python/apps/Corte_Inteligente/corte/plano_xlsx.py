# -*- coding: utf-8 -*-
"""Planilha do plano de aproveitamento de chapas (gerada pelo Corte Inteligente na própria pasta dos DXFs)."""
import os
from datetime import datetime

from openpyxl import Workbook
from openpyxl.styles import Alignment, Font, PatternFill
from openpyxl.utils import get_column_letter

AZUL = PatternFill("solid", fgColor="1003AA")
CINZA = PatternFill("solid", fgColor="E6E6E6")
VERDE = PatternFill("solid", fgColor="DFF3E3")
BRANCO = Font(color="FFFFFF", bold=True)


def _cabecalho(ws, linha, titulos):
    for c, t in enumerate(titulos, 1):
        cel = ws.cell(row=linha, column=c, value=t)
        cel.fill, cel.font = AZUL, BRANCO
        cel.alignment = Alignment(horizontal="center", vertical="center", wrap_text=True)


def _larguras(ws, larguras):
    for i, w in enumerate(larguras, 1):
        ws.column_dimensions[get_column_letter(i)].width = w


def _texto_partes(partes):
    return "  +  ".join(f"{nome}{'[' + letra + ']' if letra else ''} {ln:.0f}" for nome, letra, ln in partes)


def gerar(caminho_pasta, espessura, S, ap, pecas, res, inteiras, emendas_antes, emendas_depois):
    """Grava `Plano_Chapas_<pasta>.xlsx` dentro da pasta e devolve o caminho."""
    o, p = res["otimizado"], res["padrao"]
    wb = Workbook()

    # ── Resumo ──
    ws = wb.active
    ws.title = "Resumo"
    ws["A1"] = "Plano de aproveitamento de chapas — Corte Inteligente"
    ws["A1"].font = Font(bold=True, size=14)
    linhas = [
        ("Pasta", caminho_pasta),
        ("Gerado em", datetime.now().strftime("%d/%m/%Y %H:%M")),
        ("Espessura (mm)", espessura),
        ("Comprimento da chapa (mm)", S),
        ("Folga entre partes na chapa (mm)", ap["folga_partes"]),
        ("Uma emenda a mais permitida?", "sim" if ap["emenda_extra"] else "não (mínimo de emendas)"),
        ("Peças inteiras preenchem sobras?", "sim" if ap["usar_inteiras"] else "não"),
        ("Peças maiores que a chapa", len(pecas)),
        ("", ""),
        ("Chapas — corte de sempre", p["n_chapas"]),
        ("Chapas — corte planejado", o["n_chapas"]),
        ("Chapas economizadas", p["n_chapas"] - o["n_chapas"]),
        ("Sobra total — corte de sempre (m)", round(p["sobra_total"] / 1000, 2)),
        ("Sobra total — corte planejado (m)", round(o["sobra_total"] / 1000, 2)),
        ("Emendas — corte de sempre", emendas_antes),
        ("Emendas — corte planejado", emendas_depois),
    ]
    for i, (k, v) in enumerate(linhas, 3):
        ws.cell(row=i, column=1, value=k).font = Font(bold=True)
        ws.cell(row=i, column=2, value=v)
    n = len(linhas) + 4
    notas = [
        "Como ler: o plano considera só o COMPRIMENTO das peças — cada parte ocupa a chapa na largura toda; partes lado a lado "
        "(em 2 dimensões) não entram na conta. Um plano que cabe assim sempre cabe na chapa.",
        "A quantidade (Qn do nome do DXF) multiplica as partes. Cortes ficam fora de furos e respeitam a parte mínima.",
        "'Corte de sempre' = onde o Corte Inteligente cortaria sem planejar (6000 mm e o resto, ou 5590/5500 se houver furo).",
    ]
    for i, t in enumerate(notas):
        c = ws.cell(row=n + i, column=1, value=t)
        c.alignment = Alignment(wrap_text=True, vertical="top")
        ws.merge_cells(start_row=n + i, start_column=1, end_row=n + i, end_column=2)
        ws.row_dimensions[n + i].height = 48
    _larguras(ws, [46, 80])

    # ── Plano de chapas ──
    ws2 = wb.create_sheet("Plano de chapas")
    _cabecalho(ws2, 1, ["Chapas iguais", "O que vai em cada chapa (comprimento em mm)", "Usado (mm)", "Sobra (mm)"])
    for i, ch in enumerate(sorted(o["chapas"], key=lambda c: (c["sobra"], -c["qtd"])), 2):
        ws2.cell(row=i, column=1, value=ch["qtd"]).alignment = Alignment(horizontal="center")
        ws2.cell(row=i, column=2, value=_texto_partes(ch["partes"]))
        ws2.cell(row=i, column=3, value=round(ch["usado"], 1))
        c = ws2.cell(row=i, column=4, value=round(ch["sobra"], 1))
        if ch["sobra"] < 1:
            c.fill = VERDE
    ws2.freeze_panes = "A2"
    _larguras(ws2, [14, 110, 14, 14])

    # ── Cortes por peça ──
    ws3 = wb.create_sheet("Cortes por peça")
    _cabecalho(ws3, 1, ["Peça (arquivo)", "Qtd", "Comprimento (mm)", "Partes", "Cortes planejados (mm do início)",
                        "Cortes de sempre (mm do início)", "Mudou?", "Observação"])
    for i, pc in enumerate(sorted(pecas, key=lambda x: x.nome), 2):
        from corte.planejamento import comprimentos
        partes = " + ".join(f"{x:.0f}" for x in comprimentos(pc.comprimento, pc.cortes))
        mudou = sorted(pc.cortes) != sorted(pc.cortes_padrao)
        obs = "" if pc.otimizavel else "regra especial: corte manual mantido"
        vals = [pc.nome, pc.qtd, round(pc.comprimento, 1), partes,
                "; ".join(f"{c:.0f}" for c in sorted(pc.cortes)), "; ".join(f"{c:.0f}" for c in sorted(pc.cortes_padrao)),
                "sim" if mudou else "não", obs]
        for c, v in enumerate(vals, 1):
            cel = ws3.cell(row=i, column=c, value=v)
            if mudou:
                cel.fill = VERDE
    ws3.freeze_panes = "A2"
    _larguras(ws3, [52, 6, 18, 42, 30, 30, 9, 40])

    if inteiras:
        ws4 = wb.create_sheet("Peças inteiras usadas")
        _cabecalho(ws4, 1, ["Peça (arquivo)", "Comprimento (mm)", "Qtd"])
        for i, (nome, ln, q) in enumerate(inteiras, 2):
            ws4.cell(row=i, column=1, value=nome); ws4.cell(row=i, column=2, value=round(ln, 1)); ws4.cell(row=i, column=3, value=q)
        _larguras(ws4, [52, 18, 8])

    base = os.path.basename(os.path.normpath(caminho_pasta)) or "pasta"
    seguro = "".join(ch if ch.isalnum() or ch in " _-[],." else "_" for ch in base).strip()
    destino = os.path.join(caminho_pasta, f"Plano_Chapas_{seguro}.xlsx")
    tmp = destino + ".tmp"
    wb.save(tmp)
    os.replace(tmp, destino)
    return destino
