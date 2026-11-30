# -*- coding: utf-8 -*-
"""
Tela "Edições especiais" do Corte Inteligente: padrão geral + regras por peça.
Os dados ficam em corte/regras.py (arquivo corte_regras.json na pasta de dados).
"""
from PyQt5.QtCore import Qt
from PyQt5.QtWidgets import (QDialog, QCheckBox, QDoubleSpinBox, QVBoxLayout, QHBoxLayout, QLabel, QLineEdit, QPushButton, QComboBox,
                             QGroupBox, QTableWidget, QTableWidgetItem, QHeaderView, QAbstractItemView,
                             QMessageBox, QSpinBox, QFormLayout)

from nucleo.estilo import ESTILO_GERAL, COR_TEXTO_SUB
from corte import regras as R

COLUNAS = ["Ativa", "Quando o nome do DXF tiver…", "O que fazer", "Valor", "Parte mín.",
           "Folga furo", "Girar", "Observação"]
AJUDA = (
    "<b>Como funciona:</b> ao processar, o programa olha o nome de cada DXF. A <b>primeira regra ativa</b> "
    "(de cima para baixo) cujo texto aparecer no nome vale para aquela peça; o que a regra deixar em branco "
    "segue o <b>padrão geral</b>. Vários textos na mesma regra: separe com <b>;</b> (ex.: <i>VIGA;V12</i>).<br>"
    "<b>Valor:</b> em <i>Cortar normalmente</i> = tamanhos de barra só dessa peça (ex.: <i>3000; 6000</i>, vazio = padrão); "
    "em <i>Cortar nestas posições</i> = distâncias em mm a partir da ponta esquerda (ex.: <i>2500; 5500</i>); "
    "em <i>Dividir em N partes iguais</i> = o número N (ex.: <i>4</i>).<br>"
    "<b>Peça vertical:</b> por padrão ela é girada 90° e cortada deitada (vale também para peças com arco de contra-flecha "
    "e vigas com pontas em ângulo). As partes saem deitadas. Use <i>Girar → Nunca girar</i> numa regra para exceções."
)


class DialogoRegrasCorte(QDialog):
    def __init__(self, parent=None, caminho=None):
        super().__init__(parent)
        self.setWindowTitle("Edições especiais — Corte Inteligente")
        self.setStyleSheet(ESTILO_GERAL)
        self.resize(1280, 760)
        self._caminho = caminho
        dados = R.carregar(caminho)
        lay = QVBoxLayout(self)

        ajuda = QLabel(AJUDA)
        ajuda.setWordWrap(True)
        ajuda.setTextFormat(Qt.RichText)
        ajuda.setStyleSheet(f"color:{COR_TEXTO_SUB}; font-size:11px;")
        lay.addWidget(ajuda)

        # padrão geral
        grp = QGroupBox("Padrão geral (vale para toda peça que não tiver regra)")
        fl = QFormLayout(grp)
        pad = dados["padrao"]
        self.ed_tamanhos = QLineEdit("; ".join(f"{float(t):g}" for t in pad.get("tamanhos", [])))
        self.ed_tamanhos.setToolTip("Tamanhos de barra, do preferido ao menos preferido. Ex.: 6000; 5590; 5500")
        self.sp_parte = QSpinBox(); self.sp_parte.setRange(0, 20000); self.sp_parte.setValue(int(pad.get("parte_minima", 500)))
        self.sp_folga = QSpinBox(); self.sp_folga.setRange(0, 1000); self.sp_folga.setValue(int(pad.get("folga_furo", 30)))
        self.cb_girar = QComboBox()
        for k, v in R.GIRAR.items():
            self.cb_girar.addItem(v, k)
        self.cb_girar.setCurrentIndex(max(0, self.cb_girar.findData(pad.get("girar", "auto"))))
        fl.addRow("Tamanhos de barra (mm):", self.ed_tamanhos)
        fl.addRow("Parte mínima (mm):", self.sp_parte)
        fl.addRow("Folga em volta de furo (mm):", self.sp_folga)
        fl.addRow("Peça na vertical:", self.cb_girar)
        linha_grupos = QHBoxLayout()
        linha_grupos.addWidget(grp, 1)

        # aproveitamento de chapas
        ap = R.aproveitamento(dados)
        grp2 = QGroupBox("Aproveitamento de chapas (planeja os cortes de todas as peças da pasta juntas)")
        f2 = QFormLayout(grp2)
        self.chk_aprov = QCheckBox("Ligado")
        self.chk_aprov.setChecked(ap["aproveitar"])
        self.sp_esp_min = QDoubleSpinBox(); self.sp_esp_min.setRange(0, 100); self.sp_esp_min.setDecimals(2); self.sp_esp_min.setValue(ap["esp_min"])
        self.sp_esp_min.setToolTip("Abaixo desta espessura a chapa é sob demanda: não há estoque para aproveitar.")
        self.sp_chapa = QSpinBox(); self.sp_chapa.setRange(500, 30000); self.sp_chapa.setValue(int(ap["comp_chapa"]))
        self.sp_gap = QSpinBox(); self.sp_gap.setRange(0, 500); self.sp_gap.setValue(int(ap["folga_partes"]))
        self.chk_extra = QCheckBox("Aceitar UMA emenda a mais quando isso reduzir chapas (mais solda, menos sobra)")
        self.chk_extra.setChecked(ap["emenda_extra"])
        self.chk_inteiras = QCheckBox("Peças inteiras (até o tamanho da chapa) também preenchem sobras")
        self.chk_inteiras.setChecked(ap["usar_inteiras"])
        f2.addRow("Aproveitamento:", self.chk_aprov)
        f2.addRow("Chapa em estoque a partir de (mm de espessura):", self.sp_esp_min)
        f2.addRow("Comprimento da chapa (mm):", self.sp_chapa)
        f2.addRow("Folga entre partes na mesma chapa (mm):", self.sp_gap)
        f2.addRow("", self.chk_extra)
        f2.addRow("", self.chk_inteiras)
        linha_grupos.addWidget(grp2, 1)
        lay.addLayout(linha_grupos)

        # regras
        lay.addWidget(QLabel("<b>Regras por peça</b>"))
        self.tab = QTableWidget(0, len(COLUNAS))
        self.tab.setHorizontalHeaderLabels(COLUNAS)
        self.tab.setSelectionBehavior(QAbstractItemView.SelectRows)
        self.tab.setSelectionMode(QAbstractItemView.SingleSelection)
        h = self.tab.horizontalHeader()
        h.setSectionResizeMode(QHeaderView.Interactive)
        h.setStretchLastSection(True)
        for i, w in enumerate((50, 230, 250, 150, 90, 90, 240)):
            self.tab.setColumnWidth(i, w)
        lay.addWidget(self.tab, 1)
        for r in dados["regras"]:
            self._add_linha(r)

        # botões
        bl = QHBoxLayout()
        b_add = QPushButton("+ Nova regra"); b_add.clicked.connect(lambda: self._add_linha({}, selecionar=True))
        b_del = QPushButton("Remover"); b_del.clicked.connect(self._remover)
        b_up = QPushButton("▲ Subir"); b_up.clicked.connect(lambda: self._mover(-1))
        b_dn = QPushButton("▼ Descer"); b_dn.clicked.connect(lambda: self._mover(1))
        b_ok = QPushButton("Salvar"); b_ok.setObjectName("btn_processar"); b_ok.clicked.connect(self._salvar)
        b_no = QPushButton("Cancelar"); b_no.setObjectName("btn_limpar"); b_no.clicked.connect(self.reject)
        for b in (b_add, b_del, b_up, b_dn):
            bl.addWidget(b)
        bl.addStretch()
        bl.addWidget(b_no); bl.addWidget(b_ok)
        lay.addLayout(bl)
        self.lbl_onde = QLabel(f"Gravado em: {caminho or R.CAMINHO_REGRAS}")
        self.lbl_onde.setStyleSheet(f"color:{COR_TEXTO_SUB}; font-size:10px;")
        lay.addWidget(self.lbl_onde)

    # ── tabela ────────────────────────────────────────────────────────────
    def _add_linha(self, r, selecionar=False):
        i = self.tab.rowCount()
        self.tab.insertRow(i)
        it = QTableWidgetItem()
        it.setFlags(Qt.ItemIsUserCheckable | Qt.ItemIsEnabled | Qt.ItemIsSelectable)
        it.setCheckState(Qt.Checked if r.get("ativa", True) else Qt.Unchecked)
        self.tab.setItem(i, 0, it)
        self.tab.setItem(i, 1, QTableWidgetItem(str(r.get("nome_tem", ""))))
        cb = QComboBox()
        for k, v in R.ACOES.items():
            cb.addItem(v, k)
        cb.setCurrentIndex(max(0, cb.findData(r.get("acao", "normal"))))
        self.tab.setCellWidget(i, 2, cb)
        self.tab.setItem(i, 3, QTableWidgetItem(str(r.get("valor", "") or "")))
        self.tab.setItem(i, 4, QTableWidgetItem("" if r.get("parte_minima") in (None, "") else f"{float(r['parte_minima']):g}"))
        self.tab.setItem(i, 5, QTableWidgetItem("" if r.get("folga_furo") in (None, "") else f"{float(r['folga_furo']):g}"))
        cg = QComboBox()
        cg.addItem("(padrão geral)", "")
        for k, v in R.GIRAR.items():
            cg.addItem(v, k)
        cg.setCurrentIndex(max(0, cg.findData(r.get("girar", ""))))
        self.tab.setCellWidget(i, 6, cg)
        self.tab.setItem(i, 7, QTableWidgetItem(str(r.get("obs", "") or "")))
        if selecionar:
            self.tab.selectRow(i)
            self.tab.editItem(self.tab.item(i, 1))

    def _remover(self):
        i = self.tab.currentRow()
        if i >= 0:
            self.tab.removeRow(i)

    def _mover(self, d):
        i = self.tab.currentRow()
        j = i + d
        if i < 0 or not (0 <= j < self.tab.rowCount()):
            return
        a, b = self._ler_linha(i), self._ler_linha(j)
        self._escrever_linha(i, b)
        self._escrever_linha(j, a)
        self.tab.selectRow(j)

    def _escrever_linha(self, i, r):
        self.tab.item(i, 0).setCheckState(Qt.Checked if r.get("ativa", True) else Qt.Unchecked)
        self.tab.item(i, 1).setText(str(r.get("nome_tem", "")))
        self.tab.cellWidget(i, 2).setCurrentIndex(max(0, self.tab.cellWidget(i, 2).findData(r.get("acao", "normal"))))
        self.tab.item(i, 3).setText(str(r.get("valor", "") or ""))
        self.tab.item(i, 4).setText("" if r.get("parte_minima") in (None, "") else f"{float(r['parte_minima']):g}")
        self.tab.item(i, 5).setText("" if r.get("folga_furo") in (None, "") else f"{float(r['folga_furo']):g}")
        self.tab.cellWidget(i, 6).setCurrentIndex(max(0, self.tab.cellWidget(i, 6).findData(r.get("girar", ""))))
        self.tab.item(i, 7).setText(str(r.get("obs", "") or ""))

    def _ler_linha(self, i):
        t = lambda c: (self.tab.item(i, c).text() if self.tab.item(i, c) else "").strip()
        return {
            "ativa": self.tab.item(i, 0).checkState() == Qt.Checked,
            "nome_tem": t(1),
            "acao": self.tab.cellWidget(i, 2).currentData(),
            "valor": t(3),
            "parte_minima": t(4),
            "folga_furo": t(5),
            "girar": self.tab.cellWidget(i, 6).currentData() or "",
            "obs": t(7),
        }

    # ── salvar ────────────────────────────────────────────────────────────
    def dados(self):
        tam = R._numeros(self.ed_tamanhos.text())
        return {
            "padrao": {"tamanhos": [int(x) if float(x).is_integer() else x for x in tam] or list(R.PADRAO_INICIAL["tamanhos"]),
                       "parte_minima": self.sp_parte.value(), "folga_furo": self.sp_folga.value(),
                       "girar": self.cb_girar.currentData(),
                       "aproveitar": self.chk_aprov.isChecked(), "esp_min": self.sp_esp_min.value(),
                       "comp_chapa": self.sp_chapa.value(), "folga_partes": self.sp_gap.value(),
                       "emenda_extra": self.chk_extra.isChecked(), "usar_inteiras": self.chk_inteiras.isChecked()},
            "regras": [self._ler_linha(i) for i in range(self.tab.rowCount())],
        }

    def _validar(self, dados):
        for n, r in enumerate(dados["regras"], 1):
            if not r["nome_tem"]:
                return f"Regra {n}: preencha o texto que deve aparecer no nome do DXF."
            v = R._numeros(r["valor"])
            if r["acao"] == "posicoes" and not v:
                return f"Regra {n}: informe as posições de corte em mm (ex.: 2500; 5500)."
            if r["acao"] == "partes_iguais" and (not v or v[0] < 2):
                return f"Regra {n}: informe em quantas partes dividir (2 ou mais)."
            for campo in ("parte_minima", "folga_furo"):
                if r[campo] and R._opcional(r[campo]) is None:
                    return f"Regra {n}: '{campo.replace('_', ' ')}' precisa ser um número."
        return None

    def _salvar(self):
        d = self.dados()
        erro = self._validar(d)
        if erro:
            QMessageBox.warning(self, "Confira a regra", erro)
            return
        try:
            R.salvar(d, self._caminho)
        except Exception as e:
            QMessageBox.critical(self, "Erro ao salvar", f"Não consegui gravar as regras:\n{e}")
            return
        self.accept()
