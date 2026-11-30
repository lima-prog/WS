# -*- coding: utf-8 -*-
"""
Planejamento do aproveitamento de chapas (Corte Inteligente) — sem tela, sem DXF: só contas.

O problema: várias peças compridas (maiores que a chapa) precisam ser emendadas em partes A, B, C…
Cada parte tem de caber numa chapa (comprimento S, ex.: 6000 mm) e o ponto de corte pode ser
escolhido (fora de furos, com parte mínima). Quanto melhor o ponto de corte, mais as partes de peças
DIFERENTES se completam dentro da mesma chapa e menos sobra sobra. Exemplo (S = 6000):

    peça de 9500 → 6000 + 3500          peça de 8500 → 6000 + 2500
    cada parte numa chapa:  4 chapas    mas 3500 + 2500 = 6000 cabem JUNTAS: 3 chapas, sem sobra.

Modelo (declarado no relatório): só o COMPRIMENTO entra na conta — cada parte ocupa a chapa na largura
toda (partes lado a lado, em 2 dimensões, não são consideradas; isso é conservador: um plano que cabe
assim sempre cabe). A quantidade (Q do nome do DXF) multiplica as partes.

O mínimo de emendas é sempre respeitado: a peça de L mm tem ceil(L/S) partes (≤ 6 m: inteira; ≤ 12 m:
A e B; ≤ 18 m: A, B e C…), a menos que se permita uma emenda a mais.
"""
import math
import time
from dataclasses import dataclass, field

EPS = 1e-6


@dataclass
class PecaPlano:
    nome: str
    qtd: int
    comprimento: float
    furos: list                      # [(posição relativa ao início, meia-zona proibida)]
    parte_minima: float
    cortes_padrao: list              # cortes (posições relativas) do corte "de sempre"
    otimizavel: bool = True
    cortes: list = field(default_factory=list)       # resultado


# ── contas básicas ──────────────────────────────────────────────────────────
def comprimentos(comp, cortes):
    pos = [0.0] + sorted(cortes) + [comp]
    return [pos[i + 1] - pos[i] for i in range(len(pos) - 1)]


def corte_viavel(c, furos):
    return all(abs(hc - c) >= z - EPS for hc, z in furos)


def cortes_validos(comp, cortes, S, pm, furos):
    if any(c <= EPS or c >= comp - EPS for c in cortes):
        return False
    if not all(corte_viavel(c, furos) for c in cortes):
        return False
    return all(pm - EPS <= p <= S + EPS for p in comprimentos(comp, cortes))


def empacotar(itens, S, gap=0.0, detalhar=False):
    """Best-Fit Decreasing com chapas em GRUPOS de chapas idênticas (a quantidade não explode a conta).
    itens: [(comprimento, quantidade, etiqueta)].
    Devolve (n_chapas, soma_dos_quadrados_das_sobras, grupos) onde grupo = [sobra, n, conteudo|None]."""
    cap = S + gap
    grupos = []
    for ln, q, tag in sorted(itens, key=lambda t: -t[0]):
        tam = ln + gap
        while q > 0:
            melhor = None
            for g in grupos:
                if g[0] + 1e-9 >= tam and (melhor is None or g[0] < melhor[0]):
                    melhor = g
            if melhor is not None:
                m = min(q, melhor[1])
                if m < melhor[1]:
                    melhor[1] -= m
                    novo = [melhor[0], m, list(melhor[2]) if detalhar else None]
                    grupos.append(novo)
                    melhor = novo
                melhor[0] -= tam
                if detalhar:
                    melhor[2].append((tag, ln))
                q -= m
            else:
                por = max(1, int((cap + 1e-9) // tam)) if tam <= cap + 1e-9 else 1
                cheias, resto = divmod(q, por)
                if cheias:
                    grupos.append([max(0.0, cap - por * tam), cheias, [(tag, ln)] * por if detalhar else None])
                if resto:
                    grupos.append([max(0.0, cap - resto * tam), 1, [(tag, ln)] * resto if detalhar else None])
                q = 0
    n = sum(g[1] for g in grupos)
    sq = sum(g[1] * g[0] * g[0] for g in grupos)
    return n, sq, grupos


# ── candidatos de corte ─────────────────────────────────────────────────────
def _posicoes_candidatas(comp, S, pm, furos, alvos, passo):
    """Posições relativas (mm) onde vale a pena testar um corte."""
    cand = set()
    for t in alvos:                      # "a parte tem tamanho t" ou "a outra parte tem tamanho t"
        cand.add(round(t, 3))
        cand.add(round(comp - t, 3))
    k = passo
    while k < comp:
        cand.add(float(k))
        k += passo
    for hc, z in furos:                  # encostado na zona proibida do furo
        cand.add(round(hc - z, 3))
        cand.add(round(hc + z, 3))
    return sorted(c for c in cand if EPS < c < comp - EPS and corte_viavel(c, furos))


def _chave(custo):
    return (custo[0], round(-custo[1], 1), custo[2])


class Planejador:
    def __init__(self, pecas, S, gap=0.0, permitir_extra=False, inteiras=None, passo=50.0, tempo_max=25.0):
        self.pecas = pecas
        self.S = float(S)
        self.gap = float(gap)
        self.extra = permitir_extra
        self.inteiras = inteiras or []        # [(nome, comp, qtd)] peças inteiras usadas como preenchimento
        self.passo = float(passo)
        self.tempo_max = tempo_max

    # itens de todas as peças menos a peça `i`
    def _itens(self, estado, excluir=None):
        itens = []
        for i, p in enumerate(self.pecas):
            if i == excluir:
                continue
            for j, ln in enumerate(comprimentos(p.comprimento, estado[i])):
                itens.append((ln, p.qtd, (i, j)))
        for k, (nome, ln, q) in enumerate(self.inteiras):
            itens.append((ln, q, ("inteira", k)))
        return itens

    def _custo(self, estado, base_itens, i):
        p = self.pecas[i]
        itens = base_itens + [(ln, p.qtd, (i, j)) for j, ln in enumerate(comprimentos(p.comprimento, estado[i]))]
        n, sq, _ = empacotar(itens, self.S, self.gap)
        emendas = sum(len(c) * self.pecas[x].qtd for x, c in estado.items())
        return (n, sq, emendas)

    def _custo_total(self, estado):
        n, sq, _ = empacotar(self._itens(estado), self.S, self.gap)
        return (n, sq, sum(len(c) * self.pecas[x].qtd for x, c in estado.items()))

    def planejar(self):
        t0 = time.time()
        pecas = self.pecas
        estado = {i: sorted(p.cortes_padrao) for i, p in enumerate(pecas)}
        otim = [i for i, p in enumerate(pecas) if p.otimizavel and p.comprimento > self.S + EPS]
        otim.sort(key=lambda i: -(pecas[i].qtd * pecas[i].comprimento))
        rodada = 0
        melhorou = True
        while melhorou and rodada < 8 and time.time() - t0 < self.tempo_max:
            melhorou = False
            rodada += 1
            for i in otim:
                if time.time() - t0 > self.tempo_max:
                    break
                if self._melhorar_peca(i, estado):
                    melhorou = True
        for i, p in enumerate(pecas):
            p.cortes = list(estado[i])
        return estado

    def _melhorar_peca(self, i, estado):
        p = self.pecas[i]
        base = self._itens(estado, excluir=i)
        atual = self._custo(estado, base, i)
        melhorou = False
        if not cortes_validos(p.comprimento, estado[i], self.S, p.parte_minima, p.furos):
            rep = self._reparar(p, max(len(estado[i]) + 1, math.ceil(p.comprimento / self.S - 1e-9)))
            if rep is not None:
                estado[i] = rep
                atual = self._custo(estado, base, i)
                melhorou = True
        # alvos: sobras que já existem nas outras chapas + o tamanho cheio da chapa + tamanhos de outras partes
        _, _, grupos = empacotar(base, self.S, self.gap)
        alvos = {self.S}
        for g in grupos:
            if g[0] > p.parte_minima - EPS:
                alvos.add(round(g[0], 3))
        for ln, q, _ in base:
            alvos.add(round(self.S - ln - self.gap, 3))
        alvos = sorted(a for a in alvos if a >= p.parte_minima - EPS)
        cands = _posicoes_candidatas(p.comprimento, self.S, p.parte_minima, p.furos, alvos, self.passo)

        def tentar(cortes):
            nonlocal atual, melhorou
            if not cortes_validos(p.comprimento, cortes, self.S, p.parte_minima, p.furos):
                return
            c = self._custo({**estado, i: sorted(cortes)}, base, i)
            if _chave(c) < _chave(atual):
                estado[i] = sorted(cortes)
                atual = c
                melhorou = True

        # um corte de cada vez (os outros ficam onde estão), duas passadas
        for _ in range(2):
            alterou = False
            for j in range(len(estado[i])):
                antes = list(estado[i])
                for c in cands:
                    novos = list(estado[i]); novos[j] = c
                    tentar(novos)
                if estado[i] != antes:
                    alterou = True
            if not alterou:
                break
        # duas emendas vizinhas deslizam juntas (a parte do meio mantém o tamanho) — só com 3+ partes
        if len(estado[i]) >= 2:
            for j in range(len(estado[i]) - 1):
                for c in cands:
                    d = c - estado[i][j]
                    if abs(d) < EPS:
                        continue
                    novos = list(estado[i]); novos[j] += d; novos[j + 1] += d
                    tentar(novos)
        # uma emenda a mais, só se permitido e se reduzir chapas
        if self.extra:
            k0 = len(estado[i])
            if (k0 + 2) * p.parte_minima <= p.comprimento:
                melhor_extra = None
                for c in cands:
                    novos = sorted(estado[i] + [c])
                    if cortes_validos(p.comprimento, novos, self.S, p.parte_minima, p.furos):
                        custo = self._custo({**estado, i: novos}, base, i)
                        if custo[0] < atual[0] and (melhor_extra is None or _chave(custo) < _chave(melhor_extra[0])):
                            melhor_extra = (custo, novos)
                if melhor_extra:
                    estado[i] = melhor_extra[1]
                    atual = melhor_extra[0]
                    melhorou = True
        return melhorou

    def _reparar(self, p, k):
        """Corte de partida VÁLIDO: divide em k partes iguais e empurra cada corte para fora de furos."""
        for kk in (k, k + 1):
            cortes = []
            for j in range(1, kk):
                alvo = p.comprimento * j / kk
                escolhido = None
                for d in range(0, 2001, 5):
                    for c in (alvo + d, alvo - d):
                        if EPS < c < p.comprimento - EPS and corte_viavel(c, p.furos):
                            escolhido = c
                            break
                    if escolhido is not None:
                        break
                if escolhido is None:
                    cortes = None
                    break
                cortes.append(round(escolhido, 3))
            if cortes is not None and cortes_validos(p.comprimento, sorted(cortes), self.S, p.parte_minima, p.furos):
                return sorted(cortes)
        return None

    # ── resultado ───────────────────────────────────────────────────────
    def resultado(self, estado=None):
        estado = estado if estado is not None else {i: p.cortes for i, p in enumerate(self.pecas)}
        n, sq, grupos = empacotar(self._itens(estado), self.S, self.gap, detalhar=True)
        chapas = []
        for rest, qtd, conteudo in sorted(grupos, key=lambda g: (g[0], -g[1])):
            partes = []
            usado = 0.0
            for tag, ln in conteudo:
                usado += ln
                if tag[0] == "inteira":
                    partes.append((self.inteiras[tag[1]][0], "", ln))
                else:
                    partes.append((self.pecas[tag[0]].nome, chr(65 + tag[1]), ln))
            chapas.append({"qtd": qtd, "partes": partes, "usado": usado, "sobra": self.S - usado - self.gap * max(0, len(partes) - 1)})
        return {"n_chapas": n, "sobra_total": sum(c["qtd"] * c["sobra"] for c in chapas), "chapas": chapas}


def planejar(pecas, S, gap=0.0, permitir_extra=False, inteiras=None, passo=50.0, tempo_max=25.0):
    """Planeja os cortes. Preenche `p.cortes` de cada peça e devolve
    {'otimizado': resultado, 'padrao': resultado} (padrão = o corte de sempre, para comparar)."""
    pl = Planejador(pecas, S, gap, permitir_extra, inteiras, passo, tempo_max)
    padrao = pl.resultado({i: sorted(p.cortes_padrao) for i, p in enumerate(pecas)})
    estado = pl.planejar()
    otimizado = pl.resultado(estado)
    # nunca piora: se por algum motivo ficou pior que o padrão, volta ao padrão
    if _chave((otimizado["n_chapas"], 0, 0))[0] > padrao["n_chapas"]:
        for p in pecas:
            p.cortes = sorted(p.cortes_padrao)
        otimizado = padrao
    return {"otimizado": otimizado, "padrao": padrao}
