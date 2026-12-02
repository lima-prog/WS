# -*- coding: utf-8 -*-
"""
Aba "Editar peça" do Corte Inteligente: edição MANUAL de peças avulsas.

Arraste os DXF (ou use "Adicionar DXF…"), escolha a peça, diga onde cortar — digitando as posições,
os tamanhos das partes, dividindo em N partes iguais ("ao meio" = 2) ou CLICANDO na própria peça — e gere
as partes. As partes saem na mesma pasta do DXF, com o mesmo nome de sempre (`nome[A] - …dxf`).
Não mexe no processamento automático por pasta.
"""
import math
import os

import ezdxf
from PyQt5.QtCore import Qt, QTimer, pyqtSignal
from PyQt5.QtGui import QBrush, QColor, QFont, QPainter, QPen
from PyQt5.QtWidgets import (QAbstractItemView, QCheckBox, QComboBox, QFileDialog, QFrame, QGraphicsScene,
                             QGraphicsView, QGroupBox, QHBoxLayout, QLabel, QLineEdit, QListWidget,
                             QListWidgetItem, QMessageBox, QPushButton, QSpinBox, QVBoxLayout, QWidget)

from corte import geometria as geo
from nucleo.estilo import (COR_BG, COR_BORDA, COR_PAINEL, COR_TEXTO, COR_TEXTO_SUB, COR_VERMELHO,
                           CORES_PARTES)

FOLGA_FURO = 30.0          # mesma folga padrão do corte automático (corte/regras.py)
MODOS = [("tam", "Tamanho das partes (mm) — digite só A, B é o resto"),
         ("pos", "Posições de corte (mm a partir da ponta esquerda)"),
         ("n", "Dividir em N partes iguais")]


def _numeros(texto):
    """'2500; 4000' / '2500 4000' / '2500,5' → [2500.0, 4000.0] (vírgula = decimal quando há só um número)."""
    t = str(texto or "").strip()
    if not t:
        return []
    t = t.replace(";", " ")
    partes = t.split() if " " in t else t.split(",")
    out = []
    for p in partes:
        try:
            out.append(float(p.strip().replace(",", ".")))
        except ValueError:
            continue
    return out


def carregar_peca(caminho, girar=True):
    """Lê o DXF como o corte automático faz (gira a peça vertical). Devolve dict da peça."""
    doc = ezdxf.readfile(caminho)
    prim = geo.primitivas_do_modelspace(doc.modelspace())
    if not prim:
        raise ValueError("nenhuma linha, arco, círculo ou polilinha encontrada no desenho")
    xmin, ymin, xmax, ymax = geo.caixa(prim)
    girou = False
    if girar and (ymax - ymin) > (xmax - xmin) + 1e-6:
        prim = geo.girar_90(prim, sentido_horario=False)
        xmin, ymin, xmax, ymax = geo.caixa(prim)
        prim = geo.transladar(prim, -xmin, -ymin)
        xmin, ymin, xmax, ymax = 0.0, 0.0, xmax - xmin, ymax - ymin
        girou = True
    furos = [{'center': (p[1], p[2]), 'radius': p[3]} for p in prim if p[0] == 'C']
    return {'caminho': caminho, 'nome': os.path.basename(caminho), 'prim': prim, 'x0': xmin, 'x1': xmax,
            'y0': ymin, 'y1': ymax, 'altura': ymax - ymin, 'furos': furos, 'girou': girou,
            'modo': 'tam', 'texto': '', 'n': 2, 'cortes': []}


def calcular_cortes(peca, modo, texto, n):
    """Cortes (mm a partir da ponta esquerda) para o modo escolhido. Valores fora da peça são descartados."""
    comp = peca['x1'] - peca['x0']
    if modo == 'pos':
        c = _numeros(texto)
    elif modo == 'tam':
        c, acc = [], 0.0
        for t in _numeros(texto):
            acc += t
            c.append(acc)
    else:
        n = max(2, int(n or 2))
        c = [comp * k / n for k in range(1, n)]
    return sorted({round(v, 3) for v in c if 1e-6 < v < comp - 1e-6})


def furo_no_corte(peca, corte):
    x = peca['x0'] + corte
    return any(abs(f['center'][0] - x) < max(FOLGA_FURO, f['radius'] + 5) for f in peca['furos'])


def partes_do_corte(peca, cortes):
    pos = [peca['x0']] + [peca['x0'] + c for c in sorted(cortes)] + [peca['x1']]
    return [(pos[i], pos[i + 1]) for i in range(len(pos) - 1)]


class _Nulo:
    """Visualizador vazio: o ProcessadorDXF só precisa dele para logs do corte automático."""
    def adicionar_log(self, *_a, **_k):
        pass


def gerar_partes(peca):
    """Grava as partes ao lado do DXF original. Devolve a lista [{'nome','comprimento','furos'}]."""
    from corte.processador import ProcessadorDXF
    partes = partes_do_corte(peca, peca['cortes'])
    proc = ProcessadorDXF(_Nulo(), None)
    return proc._gerar_arquivos_partes(peca['caminho'], partes, peca['prim'], peca['furos'], peca['x0'], peca['x1'])


# ── widgets ──────────────────────────────────────────────────────────────────

class _ListaDrop(QListWidget):
    """Lista que aceita arrastar DXF (ou pastas) do Explorer."""

    def __init__(self, ao_soltar, parent=None):
        super().__init__(parent)
        self.setAcceptDrops(True)
        self._ao_soltar = ao_soltar
        self.setSelectionMode(QAbstractItemView.SingleSelection)

    def dragEnterEvent(self, ev):
        ev.acceptProposedAction() if ev.mimeData().hasUrls() else super().dragEnterEvent(ev)

    def dragMoveEvent(self, ev):
        ev.acceptProposedAction() if ev.mimeData().hasUrls() else super().dragMoveEvent(ev)

    def dropEvent(self, ev):
        if not ev.mimeData().hasUrls():
            return super().dropEvent(ev)
        caminhos = [u.toLocalFile() for u in ev.mimeData().urls() if u.isLocalFile()]
        ev.acceptProposedAction()                    # devolve o controle ao Explorer ANTES de processar
        if caminhos:
            QTimer.singleShot(0, lambda: self._soltou(caminhos))

    def _soltou(self, caminhos):
        try:
            self._ao_soltar(caminhos)
        except Exception:                            # noqa: BLE001 — soltar arquivo nunca derruba o programa
            try:
                from nucleo.logging_config import logger
                logger.exception("Erro ao tratar arquivo(s) solto(s) na edição de peça")
            except Exception:
                pass


class _VistaPeca(QGraphicsView):
    """Desenho da peça com as linhas de corte. Clique = novo corte; clique com o botão direito perto de um corte = remove."""
    clicou = pyqtSignal(float)          # mm a partir da ponta esquerda
    removeu = pyqtSignal(float)

    def __init__(self, parent=None):
        super().__init__(parent)
        self.setScene(QGraphicsScene(self))
        self.setRenderHints(QPainter.Antialiasing)
        self.setBackgroundBrush(QBrush(QColor(COR_BG)))
        self.setStyleSheet(f"border:1px solid {COR_BORDA}; border-radius:6px;")
        self.setMouseTracking(True)
        self.peca = None
        self.cortes = []
        self.lbl_cursor = None

    def mostrar(self, peca, cortes):
        self.peca, self.cortes = peca, list(cortes)
        self._desenhar()

    def _desenhar(self):
        sc = self.scene()
        sc.clear()
        self.lbl_cursor = None
        p = self.peca
        if not p:
            return
        comp, alt = p['x1'] - p['x0'], p['altura']
        x0, y0 = p['x0'], p['y0']
        # y do desenho para baixo -> inverte para a peça ficar "em pé" como no CAD
        def Y(y):
            return alt - (y - y0)

        def X(x):
            return x - x0
        fs = max(int(alt * 0.16), int(comp * 0.017), 8)       # tamanho de letra em unidades do desenho (peça comprida = letra maior)
        sc.setSceneRect(-comp * 0.02, -fs * 3.2, comp * 1.04, alt + fs * 6.4)
        fundo = sc.addRect(0, 0, comp, alt, QPen(Qt.NoPen), QBrush(QColor(COR_PAINEL)))
        fundo.setZValue(0)
        # faixas coloridas das partes
        pos = [0.0] + list(self.cortes) + [comp]
        for i in range(len(pos) - 1):
            cor = QColor(CORES_PARTES[i % len(CORES_PARTES)])
            cor.setAlpha(60)
            sc.addRect(pos[i], 0, pos[i + 1] - pos[i], alt, QPen(Qt.NoPen), QBrush(cor)).setZValue(1)
            letra = chr(65 + i)
            t = sc.addText(f"[{letra}] {pos[i + 1] - pos[i]:.0f} mm")
            t.setFont(QFont("Segoe UI", fs, QFont.Bold))
            t.setDefaultTextColor(QColor(COR_TEXTO))
            t.setZValue(5)
            t.setPos((pos[i] + pos[i + 1]) / 2 - t.boundingRect().width() / 2, alt + fs * 0.5)
        # contorno
        pen = QPen(QColor(COR_TEXTO), max(1.0, fs * 0.08))
        for pr in p['prim']:
            if pr[0] == 'L':
                sc.addLine(X(pr[1][0]), Y(pr[1][1]), X(pr[2][0]), Y(pr[2][1]), pen).setZValue(3)
            elif pr[0] == 'C':
                _, cx, cy, r = pr
                sc.addEllipse(X(cx) - r, Y(cy) - r, 2 * r, 2 * r, QPen(QColor(COR_TEXTO_SUB), pen.widthF())).setZValue(3)
            else:
                _, cx, cy, r, a1, a2 = pr
                n = max(8, int((a2 - a1) / 3))
                pts = [(cx + r * math.cos(math.radians(a1 + (a2 - a1) * k / n)),
                        cy + r * math.sin(math.radians(a1 + (a2 - a1) * k / n))) for k in range(n + 1)]
                for (xa, ya), (xb, yb) in zip(pts, pts[1:]):
                    sc.addLine(X(xa), Y(ya), X(xb), Y(yb), pen).setZValue(3)
        # linhas de corte
        for c in self.cortes:
            ruim = furo_no_corte(p, c)
            cor = QColor(COR_VERMELHO if ruim else "#1003AA")
            sc.addLine(c, -fs * 0.6, c, alt + fs * 0.6, QPen(cor, max(2.0, fs * 0.12), Qt.DashLine)).setZValue(6)
            t = sc.addText(f"✂ {c:.0f}" + ("  ⚠ furo" if ruim else ""))
            t.setFont(QFont("Segoe UI", fs, QFont.Bold))
            t.setDefaultTextColor(cor)
            t.setPos(c + comp * 0.004, -fs * 3.1)
            t.setZValue(6)
        # régua (mm) em cima
        passo = _passo_regua(comp)
        v = 0.0
        while v <= comp + 1e-6:
            sc.addLine(v, -fs * 0.4, v, 0, QPen(QColor(COR_TEXTO_SUB), max(1.0, fs * 0.05))).setZValue(2)
            t = sc.addText(f"{v:.0f}")
            t.setFont(QFont("Segoe UI", max(6, int(fs * 0.75))))
            t.setDefaultTextColor(QColor(COR_TEXTO_SUB))
            t.setPos(v - t.boundingRect().width() / 2, -fs * 1.9)
            t.setZValue(2)
            v += passo
        self.fitInView(sc.sceneRect(), Qt.KeepAspectRatio)

    def resizeEvent(self, ev):
        super().resizeEvent(ev)
        if self.peca:
            self.fitInView(self.scene().sceneRect(), Qt.KeepAspectRatio)

    def _mm(self, ev):
        return self.mapToScene(ev.pos()).x()

    def mousePressEvent(self, ev):
        if not self.peca:
            return
        comp = self.peca['x1'] - self.peca['x0']
        x = self._mm(ev)
        if not (0 < x < comp):
            return
        if ev.button() == Qt.RightButton:
            if self.cortes:
                prox = min(self.cortes, key=lambda c: abs(c - x))
                if abs(prox - x) <= comp * 0.03:
                    self.removeu.emit(prox)
        elif ev.button() == Qt.LeftButton:
            self.clicou.emit(float(round(x)))

    def mouseMoveEvent(self, ev):
        if self.peca:
            x = self._mm(ev)
            comp = self.peca['x1'] - self.peca['x0']
            self.setToolTip(f"{x:.0f} mm — clique para cortar aqui" if 0 < x < comp else "")
        super().mouseMoveEvent(ev)


def _passo_regua(comp):
    for p in (50, 100, 200, 250, 500, 1000, 2000):
        if comp / p <= 14:
            return p
    return 2000


# ── aba ──────────────────────────────────────────────────────────────────────

class AbaEdicaoPeca(QWidget):
    def __init__(self, parent=None):
        super().__init__(parent)
        self.pecas = []
        self._atual = None
        self._lendo = False
        self._montar()

    def _montar(self):
        raiz = QHBoxLayout(self)
        raiz.setContentsMargins(10, 10, 10, 10)
        raiz.setSpacing(10)

        # ── esquerda: peças
        esq = QWidget()
        esq.setFixedWidth(290)
        le = QVBoxLayout(esq)
        le.setContentsMargins(0, 0, 0, 0)
        grp = QGroupBox("Peças para editar")
        lg = QVBoxLayout(grp)
        dica = QLabel("Arraste aqui os DXF (ou uma pasta) que quer editar.")
        dica.setWordWrap(True)
        dica.setStyleSheet(f"color:{COR_TEXTO_SUB}; font-size:10px;")
        self.lista = _ListaDrop(self._adicionar_caminhos)
        self.lista.currentRowChanged.connect(self._escolheu)
        b_add = QPushButton("📁 Adicionar DXF…")
        b_add.setObjectName("btn_limpar")
        b_add.clicked.connect(self._procurar)
        b_rem = QPushButton("Remover da lista")
        b_rem.setObjectName("btn_limpar")
        b_rem.clicked.connect(self._remover)
        lg.addWidget(dica)
        lg.addWidget(self.lista, 1)
        lg.addWidget(b_add)
        lg.addWidget(b_rem)
        le.addWidget(grp, 1)
        self.chk_girar = QCheckBox("Girar peça vertical")
        self.chk_girar.setChecked(True)
        self.chk_girar.setToolTip("Como no corte automático. Vale para as peças adicionadas depois de mudar isto.")
        le.addWidget(self.chk_girar)
        raiz.addWidget(esq)

        # ── direita: edição
        dir_ = QWidget()
        ld = QVBoxLayout(dir_)
        ld.setContentsMargins(0, 0, 0, 0)
        ld.setSpacing(8)
        self.lbl_info = QLabel("Arraste um DXF para começar.")
        self.lbl_info.setStyleSheet(f"color:{COR_TEXTO}; font-size:12px; font-weight:bold;")
        self.lbl_info.setWordWrap(True)
        ld.addWidget(self.lbl_info)

        self.vista = _VistaPeca()
        self.vista.clicou.connect(self._clicou_na_peca)
        self.vista.removeu.connect(self._removeu_corte)
        ld.addWidget(self.vista, 1)
        dicav = QLabel("Clique na peça para cortar naquele ponto · botão direito perto de um corte remove · "
                       "ou digite as medidas abaixo.")
        dicav.setStyleSheet(f"color:{COR_TEXTO_SUB}; font-size:10px;")
        ld.addWidget(dicav)

        painel = QFrame()
        painel.setStyleSheet(f"background:{COR_PAINEL}; border:1px solid {COR_BORDA}; border-radius:6px;")
        lp = QVBoxLayout(painel)
        l1 = QHBoxLayout()
        self.cmb_modo = QComboBox()
        for k, t in MODOS:
            self.cmb_modo.addItem(t, k)
        self.cmb_modo.currentIndexChanged.connect(self._mudou_modo)
        self.txt_valor = QLineEdit()
        self.txt_valor.textChanged.connect(self._recalcular)
        self.spn_n = QSpinBox()
        self.spn_n.setRange(2, 50)
        self.spn_n.setValue(2)
        self.spn_n.valueChanged.connect(self._recalcular)
        l1.addWidget(self.cmb_modo, 2)
        l1.addWidget(self.txt_valor, 2)
        l1.addWidget(self.spn_n)
        lp.addLayout(l1)
        l2 = QHBoxLayout()
        b_meio = QPushButton("✂ Cortar ao meio")
        b_meio.setObjectName("btn_limpar")
        b_meio.clicked.connect(self._ao_meio)
        b_limpa = QPushButton("Sem corte")
        b_limpa.setObjectName("btn_limpar")
        b_limpa.clicked.connect(self._sem_corte)
        b_todas = QPushButton("Aplicar este corte a todas as peças")
        b_todas.setObjectName("btn_limpar")
        b_todas.clicked.connect(self._aplicar_a_todas)
        l2.addWidget(b_meio)
        l2.addWidget(b_limpa)
        l2.addWidget(b_todas)
        l2.addStretch(1)
        lp.addLayout(l2)
        self.lbl_partes = QLabel("")
        self.lbl_partes.setWordWrap(True)
        self.lbl_partes.setStyleSheet(f"color:{COR_TEXTO}; font-size:11px; border:none;")
        self.lbl_partes.setTextFormat(Qt.RichText)
        lp.addWidget(self.lbl_partes)
        ld.addWidget(painel)

        l3 = QHBoxLayout()
        self.btn_gerar = QPushButton("▶  Gerar partes desta peça")
        self.btn_gerar.setObjectName("btn_processar")
        self.btn_gerar.clicked.connect(lambda: self._gerar([self._atual]))
        self.btn_gerar_todas = QPushButton("Gerar de todas as peças com corte")
        self.btn_gerar_todas.setObjectName("btn_limpar")
        self.btn_gerar_todas.clicked.connect(lambda: self._gerar(self.pecas))
        l3.addWidget(self.btn_gerar)
        l3.addWidget(self.btn_gerar_todas)
        l3.addStretch(1)
        ld.addLayout(l3)
        self.lbl_status = QLabel("")
        self.lbl_status.setWordWrap(True)
        self.lbl_status.setStyleSheet(f"color:{COR_TEXTO_SUB}; font-size:10px;")
        ld.addWidget(self.lbl_status)
        raiz.addWidget(dir_, 1)
        self._habilitar(False)
        self._mudou_modo()

    # ── lista de peças ──
    def _procurar(self):
        arqs, _ = QFileDialog.getOpenFileNames(self, "Escolher DXF", "", "DXF (*.dxf *.DXF)")
        if arqs:
            self._adicionar_caminhos(arqs)

    def _adicionar_caminhos(self, caminhos):
        todos = []
        for c in caminhos:
            if os.path.isdir(c):
                todos += [os.path.join(c, f) for f in sorted(os.listdir(c)) if f.lower().endswith('.dxf')]
            elif c.lower().endswith('.dxf') and os.path.isfile(c):
                todos.append(c)
        erros = []
        for c in todos:
            if any(p['caminho'] == c for p in self.pecas):
                continue
            try:
                p = carregar_peca(c, girar=self.chk_girar.isChecked())
            except Exception as e:
                erros.append(f"{os.path.basename(c)}: {e}")
                continue
            self.pecas.append(p)
            self.lista.addItem(QListWidgetItem(self._rotulo(p)))
        if erros:
            QMessageBox.warning(self, "Alguns arquivos não abriram", "\n".join(erros[:10]))
        if self.pecas and self.lista.currentRow() < 0:
            self.lista.setCurrentRow(0)

    def _rotulo(self, p):
        marca = f"  ✂ {len(p['cortes']) + 1} partes" if p['cortes'] else ""
        return f"{p['nome']}{marca}"

    def _atualizar_rotulo(self, p):
        i = self.pecas.index(p)
        self.lista.item(i).setText(self._rotulo(p))

    def _remover(self):
        i = self.lista.currentRow()
        if i < 0:
            return
        self.lista.blockSignals(True)
        self.lista.takeItem(i)
        self.pecas.pop(i)
        self.lista.blockSignals(False)
        self._atual = None
        if self.pecas:
            self.lista.setCurrentRow(min(i, len(self.pecas) - 1))
        else:
            self._escolheu(-1)

    def _escolheu(self, i):
        self._atual = self.pecas[i] if 0 <= i < len(self.pecas) else None
        self._habilitar(self._atual is not None)
        p = self._atual
        if not p:
            self.vista.mostrar(None, [])
            self.lbl_info.setText("Arraste um DXF para começar.")
            self.lbl_partes.setText("")
            return
        self._lendo = True
        k = [x[0] for x in MODOS].index(p['modo'])
        self.cmb_modo.setCurrentIndex(k)
        self.txt_valor.setText(p['texto'])
        self.spn_n.setValue(p['n'])
        self._lendo = False
        self._mudou_modo(recalcular=False)
        comp = p['x1'] - p['x0']
        self.lbl_info.setText(
            f"📄 {p['nome']}   |   {comp:.0f} × {p['altura']:.0f} mm   |   {len(p['furos'])} furo(s)"
            + ("   |   ↻ girada 90° (estava na vertical)" if p['girou'] else ""))
        self._mostrar()

    def _habilitar(self, ligado):
        for w in (self.cmb_modo, self.txt_valor, self.spn_n, self.btn_gerar, self.btn_gerar_todas):
            w.setEnabled(ligado)

    # ── edição ──
    def _modo(self):
        return self.cmb_modo.currentData()

    def _mudou_modo(self, *_a, recalcular=True):
        m = self._modo()
        self.txt_valor.setVisible(m in ('pos', 'tam'))
        self.spn_n.setVisible(m == 'n')
        self.txt_valor.setPlaceholderText("ex.: 2500; 4000" if m == 'pos' else "tamanho de A, ex.: 7500 (B = o que sobrar) — ou 3000; 2500 para A e B")
        if recalcular:
            self._recalcular()

    def _recalcular(self, *_a):
        p = self._atual
        if not p or self._lendo:
            return
        p['modo'], p['texto'], p['n'] = self._modo(), self.txt_valor.text(), self.spn_n.value()
        p['cortes'] = calcular_cortes(p, p['modo'], p['texto'], p['n'])
        self._mostrar()

    def _definir_posicoes(self, cortes):
        """Escreve os cortes no modo 'Posições' (usado por clique/ao meio)."""
        p = self._atual
        self._lendo = True
        self.cmb_modo.setCurrentIndex([x[0] for x in MODOS].index('pos'))
        self.txt_valor.setText("; ".join(f"{c:g}" for c in sorted(cortes)))
        self._lendo = False
        self._mudou_modo(recalcular=False)
        self._recalcular()
        return p

    def _clicou_na_peca(self, mm):
        p = self._atual
        if not p:
            return
        base = list(p['cortes'])
        if p['modo'] != 'pos':          # clique parte dos cortes já calculados e passa para o modo Posições
            pass
        if all(abs(mm - c) > 0.5 for c in base):
            base.append(mm)
        self._definir_posicoes(base)

    def _removeu_corte(self, c):
        p = self._atual
        if p:
            self._definir_posicoes([x for x in p['cortes'] if abs(x - c) > 1e-6])

    def _ao_meio(self):
        p = self._atual
        if p:
            self._definir_posicoes([round((p['x1'] - p['x0']) / 2.0, 1)])

    def _sem_corte(self):
        if self._atual:
            self._definir_posicoes([])

    def _aplicar_a_todas(self):
        base = self._atual
        if not base:
            return
        for p in self.pecas:
            if p is base:
                continue
            p['modo'], p['texto'], p['n'] = base['modo'], base['texto'], base['n']
            p['cortes'] = calcular_cortes(p, p['modo'], p['texto'], p['n'])
            self._atualizar_rotulo(p)
        self.lbl_status.setText("Corte aplicado às demais peças (posições fora do tamanho de cada uma são ignoradas).")

    def _mostrar(self):
        p = self._atual
        if not p:
            return
        self.vista.mostrar(p, p['cortes'])
        partes = partes_do_corte(p, p['cortes'])
        if len(partes) == 1:
            self.lbl_partes.setText("Sem corte: a peça fica inteira.")
        else:
            txt = "  ·  ".join(f"[{chr(65 + i)}] {b - a:.0f} mm" for i, (a, b) in enumerate(partes))
            ruins = [c for c in p['cortes'] if furo_no_corte(p, c)]
            aviso = (f"   <span style='color:{COR_VERMELHO}'>⚠ corte em {', '.join(f'{c:.0f}' for c in ruins)} "
                     f"passa por furo</span>") if ruins else ""
            self.lbl_partes.setText(f"{len(partes)} partes: {txt}{aviso}")
        self._atualizar_rotulo(p)

    # ── gerar ──
    def _gerar(self, lista):
        alvo = [p for p in lista if p and p['cortes']]
        if not alvo:
            QMessageBox.information(self, "Nada a gerar", "Defina pelo menos um corte (clique na peça ou digite as medidas).")
            return
        com_furo = [p['nome'] for p in alvo if any(furo_no_corte(p, c) for c in p['cortes'])]
        if com_furo:
            r = QMessageBox.question(
                self, "Corte passa por furo",
                "Estas peças têm corte passando por furo:\n\n" + "\n".join(com_furo[:10]) + "\n\nGerar mesmo assim?",
                QMessageBox.Yes | QMessageBox.No, QMessageBox.No)
            if r != QMessageBox.Yes:
                return
        feitos, erros = [], []
        for p in alvo:
            try:
                feitos += [x['nome'] for x in gerar_partes(p)]
            except Exception as e:
                erros.append(f"{p['nome']}: {e}")
        msg = f"✅ {len(feitos)} arquivo(s) gerado(s) ao lado do DXF original."
        if erros:
            msg += "\n⚠ " + "\n⚠ ".join(erros)
        self.lbl_status.setText(msg)
        (QMessageBox.warning if erros else QMessageBox.information)(
            self, "Partes geradas" if not erros else "Gerado com avisos", msg + ("\n\n" + "\n".join(feitos[:12]) if feitos else ""))

    def ocupado(self):
        return False
