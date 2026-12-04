# -*- coding: utf-8 -*-
"""
Verificação automática do Espelhar: para cada DXF acha o desenho (PDF primeiro; se não achar, DWG) e compara a forma da peça
com o desenho, vendo se o DXF está IGUAL ao desenho ou ESPELHADO em relação a ele.

Como compara: o DXF e o desenho viram "imagens de traços" (contorno + furos) normalizadas pelo tamanho; o DXF é testado em 8 posições
(4 giros de 90° x com/sem espelho) contra cada conjunto de traços do desenho. O melhor resultado sem espelho e o melhor com espelho
dizem se o DXF é igual ou espelhado em relação ao desenho. Peça simétrica dá os dois iguais -> "indiferente".

Limites (avisados ao usuário): só enxerga o que está desenhado como linhas vetoriais no PDF (PDF escaneado/imagem não serve) e só compara
quando o desenho mostra a peça na mesma vista do DXF (peça plana). Se a vista do desenho for outra (ex.: perfil dobrado), devolve
"não consegui comparar" e o arquivo NÃO é alterado.
"""
import os
import re
import shutil
import tempfile

import numpy as np

N = 96                      # lado da imagem de comparação
LIMITE_CONFIANCA = 0.55     # abaixo disso a comparação não é confiável
MARGEM = 0.03               # diferença mínima entre "igual" e "espelhado" para decidir


def _norm(s):
    return re.sub(r"[^A-Z0-9]", "", str(s or "").upper())


# ── achar o desenho de cada DXF ─────────────────────────────────────────────────────────────────

def indexar_desenhos(pasta):
    """Lista os PDF e DWG da pasta (e subpastas) com o nome normalizado."""
    idx = {"pdf": [], "dwg": [], "texto": {}}
    if not pasta or not os.path.isdir(pasta):
        return idx
    for raiz, _d, arqs in os.walk(pasta):
        for a in arqs:
            baixo = a.lower()
            if baixo.endswith((".pdf", ".dwg")):
                chave = "pdf" if baixo.endswith(".pdf") else "dwg"
                idx[chave].append((os.path.join(raiz, a), _norm(os.path.splitext(a)[0])))
    return idx


def _chaves_do_dxf(nome_dxf):
    base = os.path.splitext(os.path.basename(nome_dxf))[0]
    partes = [base] + [p for p in re.split(r"\s+-\s+", base)]
    chaves = []
    for p in partes:
        n = _norm(p)
        if len(n) >= 3 and n not in chaves:
            chaves.append(n)
    return chaves


def _melhor_por_nome(chaves, lista):
    melhor, nota = None, 0
    for caminho, norm in lista:
        for c in chaves:
            if c in norm or (len(norm) >= 4 and norm in c):
                n = min(len(c), len(norm))
                if n > nota:
                    melhor, nota = caminho, n
    return melhor if nota >= 4 else None


def _texto_pdf(caminho, cache):
    if caminho in cache:
        return cache[caminho]
    try:
        import fitz
        with fitz.open(caminho) as d:
            t = _norm(" ".join(d[i].get_text() for i in range(min(2, len(d)))))
    except Exception:
        t = ""
    cache[caminho] = t
    return t


def achar_desenho(nome_dxf, idx):
    """Devolve (caminho, tipo) do desenho: PDF pelo nome; senão PDF pelo texto interno; senão DWG pelo nome. (None, None) se não achar."""
    chaves = _chaves_do_dxf(nome_dxf)
    pdf = _melhor_por_nome(chaves, idx["pdf"])
    if pdf:
        return pdf, "pdf"
    chaves_longas = [c for c in chaves if len(c) >= 5]
    if chaves_longas:
        for caminho, _n in idx["pdf"][:600]:
            t = _texto_pdf(caminho, idx["texto"])
            if any(c in t for c in chaves_longas):
                return caminho, "pdf"
    dwg = _melhor_por_nome(chaves, idx["dwg"])
    if dwg:
        return dwg, "dwg"
    return None, None


# ── traços do DXF e do desenho ──────────────────────────────────────────────────────────────────

def segmentos_dxf(doc):
    """Segmentos (x1, y1, x2, y2) de tudo o que é geometria no modelspace (arcos e círculos viram vários segmentos)."""
    from ezdxf import path as ezpath
    segs = []
    for e in doc.modelspace():
        try:
            p = ezpath.make_path(e)
            pts = [(v.x, v.y) for v in p.flattening(0.4)]
        except Exception:
            continue
        segs.extend((a[0], a[1], b[0], b[1]) for a, b in zip(pts, pts[1:]))
    return np.array(segs, dtype=float).reshape(-1, 4)


def _bezier(p0, p1, p2, p3, n=8):
    t = np.linspace(0, 1, n + 1)[:, None]
    p0, p1, p2, p3 = (np.array(p, dtype=float) for p in (p0, p1, p2, p3))
    pts = (1 - t) ** 3 * p0 + 3 * (1 - t) ** 2 * t * p1 + 3 * (1 - t) * t ** 2 * p2 + t ** 3 * p3
    return pts


def _segmentos_pagina(pagina):
    """Traços vetoriais da página (y para CIMA, como no DXF - o PDF vem com y para baixo e isso inverteria o espelho)."""
    segs = []
    for d in pagina.get_drawings():
        for it in d["items"]:
            tipo = it[0]
            if tipo == "l":
                pts = [(it[1].x, it[1].y), (it[2].x, it[2].y)]
            elif tipo == "c":
                pts = [tuple(p) for p in _bezier((it[1].x, it[1].y), (it[2].x, it[2].y), (it[3].x, it[3].y), (it[4].x, it[4].y))]
            elif tipo == "re":
                r = it[1]
                pts = [(r.x0, r.y0), (r.x1, r.y0), (r.x1, r.y1), (r.x0, r.y1), (r.x0, r.y0)]
            elif tipo == "qu":
                q = it[1]
                pts = [(q.ul.x, q.ul.y), (q.ur.x, q.ur.y), (q.lr.x, q.lr.y), (q.ll.x, q.ll.y), (q.ul.x, q.ul.y)]
            else:
                continue
            segs.extend((a[0], -a[1], b[0], -b[1]) for a, b in zip(pts, pts[1:]))
    return np.array(segs, dtype=float).reshape(-1, 4), float(pagina.rect.width * pagina.rect.height)


class _Cand(np.ndarray):
    """Conjunto de traços do desenho; `xadrez` = a vista traz a hachura de chapa xadrez (diagonais dentro do contorno)."""
    xadrez = False

    def __array_finalize__(self, obj):
        self.xadrez = getattr(obj, "xadrez", False)


def _tem_hachura(segs, lado):
    """Hachura de chapa xadrez = muitos traços inclinados (nem horizontais nem verticais) e COMPRIDOS dentro do contorno. Setas de cota
    e letras do texto também são inclinadas, mas curtas - por isso o filtro de comprimento."""
    if len(segs) < 12 or lado <= 0:
        return False
    dx, dy = segs[:, 2] - segs[:, 0], segs[:, 3] - segs[:, 1]
    comp = np.hypot(dx, dy)
    ang = np.degrees(np.arctan2(dy, dx)) % 90
    return int(((ang > 15) & (ang < 75) & (comp >= lado * 0.04)).sum()) >= 12


def _componentes(segs, tol=0.6):
    """Agrupa os segmentos que se tocam (extremidades a menos de tol). Devolve lista de arrays de índices."""
    n = len(segs)
    pai = list(range(n))

    def achar(i):
        while pai[i] != i:
            pai[i] = pai[pai[i]]
            i = pai[i]
        return i

    celulas = {}
    for i, (x1, y1, x2, y2) in enumerate(segs):
        for x, y in ((x1, y1), (x2, y2)):
            cx, cy = int(round(x / tol)), int(round(y / tol))
            for dx in (-1, 0, 1):
                for dy in (-1, 0, 1):
                    for j in celulas.get((cx + dx, cy + dy), ()):
                        a, b = achar(i), achar(j)
                        if a != b:
                            pai[a] = b
            celulas.setdefault((cx, cy), []).append(i)
    grupos = {}
    for i in range(n):
        grupos.setdefault(achar(i), []).append(i)
    return [np.array(v) for v in grupos.values()]


def _caixa(segs):
    xs = np.concatenate([segs[:, 0], segs[:, 2]])
    ys = np.concatenate([segs[:, 1], segs[:, 3]])
    return xs.min(), ys.min(), xs.max(), ys.max()


def candidatos_do_desenho(segs, area_pagina):
    """Conjuntos de traços que podem ser a peça: cada contorno grande + o que está dentro dele (furos, linhas de dobra)."""
    if len(segs) == 0:
        return []
    comps = _componentes(segs)
    info = []
    for idx in comps:
        x0, y0, x1, y1 = _caixa(segs[idx])
        info.append((idx, (x0, y0, x1, y1), (x1 - x0) * (y1 - y0), max(x1 - x0, y1 - y0)))
    lado_pag = np.sqrt(area_pagina)
    cands = []
    for idx, (x0, y0, x1, y1), area, lado in sorted(info, key=lambda t: -t[3]):
        if lado < lado_pag * 0.04 or area > area_pagina * 0.55:        # ignora ponto/risco e a moldura do carimbo
            continue
        if min(x1 - x0, y1 - y0) < lado * 0.005 and len(idx) < 3:      # linha solta (cota)
            continue
        dentro = [idx]
        for idx2, (a0, b0, a1, b1), *_r in info:
            if idx2 is idx:
                continue
            cx, cy = (a0 + a1) / 2, (b0 + b1) / 2
            if x0 <= cx <= x1 and y0 <= cy <= y1 and (a1 - a0) <= (x1 - x0) and (b1 - b0) <= (y1 - y0):
                dentro.append(idx2)
        interior = segs[np.concatenate(dentro[1:])] if len(dentro) > 1 else np.zeros((0, 4))
        hach = _tem_hachura(interior, lado)
        if len(dentro) > 1:
            c1 = segs[idx].view(_Cand)                    # só o contorno (sem hachura de xadrez, cotas e texto que caem dentro)
            c1.xadrez = hach
            cands.append(c1)
        c2 = segs[np.concatenate(dentro)].view(_Cand)
        c2.xadrez = hach
        cands.append(c2)
        if len(cands) >= 24:
            break
    return cands


# ── comparação ──────────────────────────────────────────────────────────────────────────────────

def _transformar(segs, giro, espelho):
    s = segs.copy()
    if espelho:
        s[:, [0, 2]] *= -1
    for _ in range(giro):                                   # giro de 90 graus anti-horário: (x, y) -> (-y, x)
        s = np.stack([-s[:, 1], s[:, 0], -s[:, 3], s[:, 2]], axis=1)
    return s


def _rasterizar(segs):
    x0, y0, x1, y1 = _caixa(segs)
    lado = max(x1 - x0, y1 - y0) or 1.0
    esc = (N - 6) / lado
    ox = 3 + ((N - 6) - (x1 - x0) * esc) / 2
    oy = 3 + ((N - 6) - (y1 - y0) * esc) / 2
    img = np.zeros((N, N), dtype=bool)
    for a, b, c, d in segs:
        n = max(2, int(np.hypot(c - a, d - b) * esc * 2))
        t = np.linspace(0, 1, n)
        xs = ((a + (c - a) * t) - x0) * esc + ox
        ys = ((b + (d - b) * t) - y0) * esc + oy
        img[np.clip(ys.round().astype(int), 0, N - 1), np.clip(xs.round().astype(int), 0, N - 1)] = True
    return img


def _dilatar(img, r=2):
    out = img.copy()
    for dx in range(-r, r + 1):
        for dy in range(-r, r + 1):
            out |= np.roll(np.roll(img, dx, axis=0), dy, axis=1)
    return out


def _nota(a, b, b_dil, a_dil):
    if a.sum() == 0 or b.sum() == 0:
        return 0.0
    return float(((a & b_dil).sum() / a.sum() + (b & a_dil).sum() / b.sum()) / 2)


def _preencher(img):
    """Silhueta: preenche o que o contorno fecha (flood fill a partir da borda). Se o contorno tem fresta e o preenchimento vaza,
    devolve None (aí só vale a comparação por traços)."""
    n = img.shape[0]
    livre = ~img
    fora = np.zeros_like(img)
    pilha = [(0, 0)]
    if not livre[0, 0]:
        return None
    fora[0, 0] = True
    while pilha:
        y, x = pilha.pop()
        for dy, dx in ((1, 0), (-1, 0), (0, 1), (0, -1)):
            yy, xx = y + dy, x + dx
            if 0 <= yy < n and 0 <= xx < n and livre[yy, xx] and not fora[yy, xx]:
                fora[yy, xx] = True
                pilha.append((yy, xx))
    sil = ~fora
    return sil if sil.sum() > img.sum() * 1.5 else None


def _iou(a, b):
    u = (a | b).sum()
    return float((a & b).sum() / u) if u else 0.0


def _nota_sil(a_img, b_img):
    sa, sb = _preencher(_dilatar(a_img, 1)), _preencher(_dilatar(b_img, 1))
    if sa is None or sb is None:
        return 0.0
    return _iou(sa, sb)


def _cantos(segs):
    p = np.concatenate([segs[:, :2], segs[:, 2:]])
    return np.unique(p.round(3), axis=0)


def _nota_cantos(dxf_t, cand):
    """Fração dos cantos do DXF (já girado/espelhado) que existem no desenho, com o desenho posto na mesma escala (pelo maior lado da
    caixa) - tolerância de ~0,4 % do maior lado (poucos mm numa peça de 1,4 m). Pega diferenças que a silhueta não vê."""
    a0 = _caixa(dxf_t); c0 = _caixa(cand)
    la = max(a0[2] - a0[0], a0[3] - a0[1]) or 1.0
    lc = max(c0[2] - c0[0], c0[3] - c0[1]) or 1.0
    esc = la / lc
    pa = _cantos(dxf_t) - np.array([a0[0], a0[1]])
    pc = (_cantos(cand) - np.array([c0[0], c0[1]])) * esc
    tol = la * 0.004
    ok = 0
    for q in pa:
        if np.min(np.hypot(pc[:, 0] - q[0], pc[:, 1] - q[1])) <= tol:
            ok += 1
    return ok / len(pa)


def comparar(segs_dxf, cands, refinar=True, com_cand=False):
    """Melhor nota SEM espelho e COM espelho do DXF contra o desenho. Devolve (nota_igual, nota_espelhado).
    Etapa 1 (grade pequena): escolhe o conjunto de traços do desenho que melhor casa com o DXF. Etapa 2 (grade grande, silhueta):
    refaz a comparação só com esse conjunto, para enxergar diferenças pequenas (ex.: recortes de 74 x 89 mm numa peça de 1,4 m)."""
    global N
    if len(segs_dxf) == 0 or not cands:
        return (0.0, 0.0, None) if com_cand else (0.0, 0.0)
    rd = {(g, e): _rasterizar(_transformar(segs_dxf, g, e)) for g in range(4) for e in (False, True)}
    rd_dil = {k: _dilatar(v) for k, v in rd.items()}
    melhor, melhor_max, melhor_c = (0.0, 0.0), -1.0, None
    for c in cands:
        rc = _rasterizar(c)
        rc_dil = _dilatar(rc)
        ni = max(_nota(rd[(g, False)], rc, rc_dil, rd_dil[(g, False)]) for g in range(4))
        ne = max(_nota(rd[(g, True)], rc, rc_dil, rd_dil[(g, True)]) for g in range(4))
        if max(ni, ne) > melhor_max:
            melhor_max, melhor, melhor_c = max(ni, ne), (ni, ne), c
    if refinar and melhor_c is not None and melhor_max >= LIMITE_CONFIANCA * 0.8:
        N0, N = N, 320
        try:
            rc = _rasterizar(melhor_c)
            si = max(_nota_sil(_rasterizar(_transformar(segs_dxf, g, False)), rc) for g in range(4))
            se = max(_nota_sil(_rasterizar(_transformar(segs_dxf, g, True)), rc) for g in range(4))
        finally:
            N = N0
        if max(si, se) > 0:
            if abs(si - se) < MARGEM:                   # silhueta quase igual (recortes pequenos): desempata pelos cantos
                vi = max(_nota_cantos(_transformar(segs_dxf, g, False), melhor_c) for g in range(4))
                ve = max(_nota_cantos(_transformar(segs_dxf, g, True), melhor_c) for g in range(4))
                if abs(vi - ve) >= 0.15:
                    b = max(si, se); d = (vi - ve) / 2
                    r = (min(1.0, max(0.0, b + d)), min(1.0, max(0.0, b - d)))
                    return r + (melhor_c,) if com_cand else r
            return (si, se, melhor_c) if com_cand else (si, se)
    return melhor + (melhor_c,) if com_cand else melhor


def _segmentos_do_desenho(caminho, tipo, log=None):
    """Traços do desenho (PDF direto; DWG convertido para DXF pelo ODA File Converter, se estiver instalado)."""
    if tipo == "pdf":
        import fitz
        todos = []
        with fitz.open(caminho) as d:
            for i in range(min(3, len(d))):
                segs, area = _segmentos_pagina(d[i])
                if len(segs):
                    todos.append(candidatos_do_desenho(segs, area))
        return [c for lista in todos for c in lista]
    # DWG
    import ezdxf
    from ezdxf.addons import odafc
    if not odafc.is_installed():
        raise RuntimeError("DWG: o ODA File Converter não está instalado neste PC (necessário para ler DWG)")
    tmp = tempfile.mkdtemp(prefix="esp_dwg_")
    try:
        doc = odafc.readfile(caminho)
        segs = segmentos_dxf(doc)
        if len(segs) == 0:
            return []
        xs = np.concatenate([segs[:, 0], segs[:, 2]]); ys = np.concatenate([segs[:, 1], segs[:, 3]])
        area = (xs.max() - xs.min()) * (ys.max() - ys.min()) * 4
        return candidatos_do_desenho(segs, max(area, 1.0))
    finally:
        shutil.rmtree(tmp, ignore_errors=True)


def verificar(doc_dxf, nome_dxf, idx, desenho_mostra_face_xadrez=False):
    """Resultado da verificação de um DXF.
    status: 'precisa_espelhar' | 'ja_espelhado' | 'simetrica' | 'sem_desenho' | 'nao_comparou'
    Convenção: a engenharia libera o DXF pela face lisa (xadrez para baixo) - o desenho mostra a peça do mesmo jeito. Então DXF IGUAL ao
    desenho = ainda precisa espelhar; DXF ESPELHADO em relação ao desenho = já está pronto para o corte (xadrez para cima).
    Se o desenho mostrar a face xadrez, `desenho_mostra_face_xadrez=True` inverte essa leitura."""
    caminho, tipo = achar_desenho(nome_dxf, idx)
    if not caminho:
        return {"status": "sem_desenho", "desenho": None, "detalhe": "desenho não encontrado nos PDF/DWG da pasta"}
    try:
        cands = _segmentos_do_desenho(caminho, tipo)
    except Exception as ex:
        return {"status": "nao_comparou", "desenho": caminho, "detalhe": str(ex)}
    segs = segmentos_dxf(doc_dxf)
    ni, ne, cand = comparar(segs, cands, com_cand=True)
    det = f"nota igual={ni:.2f} / espelhada={ne:.2f}"
    hachurado = bool(getattr(cand, "xadrez", False))
    if hachurado and not desenho_mostra_face_xadrez:
        desenho_mostra_face_xadrez = True                    # a vista do desenho traz a hachura do xadrez: ela mostra a face xadrez
        det += " | vista com hachura de xadrez (face xadrez)"
    if max(ni, ne) < LIMITE_CONFIANCA:
        return {"status": "nao_comparou", "desenho": caminho, "detalhe": "o desenho não mostra a peça na mesma vista do DXF (" + det + ")"}
    if abs(ni - ne) < MARGEM:
        return {"status": "simetrica", "desenho": caminho, "detalhe": "peça simétrica: espelhar não muda nada (" + det + ")"}
    igual = ni > ne
    if desenho_mostra_face_xadrez:
        igual = not igual
    return {"status": "precisa_espelhar" if igual else "ja_espelhado", "desenho": caminho, "detalhe": det}
