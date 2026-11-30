# -*- coding: utf-8 -*-
"""
Geometria do Corte Inteligente (sem tela, sem banco): só contas com o desenho.

O desenho da peça é reduzido a 3 tipos de primitivas, todas em mm:

    ('L', (x1, y1), (x2, y2))                 reta
    ('A', cx, cy, r, ang_ini, ang_fim)        arco, sempre ANTI-HORÁRIO, ang_fim > ang_ini (graus)
    ('C', cx, cy, r)                          círculo (furo)

Polilinhas (LWPOLYLINE / POLYLINE 2D) viram retas + arcos: o "bulge" (o arco da contra-flecha de
uma viga, por exemplo) NÃO é mais tratado como reta. Isso permite girar a peça 90°, cortar numa
posição X qualquer e medir o contorno exato (arcos incluídos).
"""
import math

EPS = 1e-9


# ── leitura do DXF ──────────────────────────────────────────────────────────
def _f(v, padrao=0.0):
    try:
        return float(v)
    except (TypeError, ValueError):
        return padrao


def arco_do_bulge(p1, p2, bulge):
    """Arco (cx, cy, r, ang_ini, ang_fim) de um segmento de polilinha com bulge, ou None se for reta."""
    if abs(bulge) < 1e-9:
        return None
    dx, dy = p2[0] - p1[0], p2[1] - p1[1]
    corda = math.hypot(dx, dy)
    if corda < 1e-9:
        return None
    mx, my = (p1[0] + p2[0]) / 2, (p1[1] + p2[1]) / 2
    # distância do centro ao meio da corda (positiva = centro à esquerda de p1→p2)
    desloc = (corda / 2) * (1 - bulge * bulge) / (2 * bulge)
    nx, ny = -dy / corda, dx / corda
    cx, cy = mx + nx * desloc, my + ny * desloc
    r = math.hypot(p1[0] - cx, p1[1] - cy)
    a1 = math.degrees(math.atan2(p1[1] - cy, p1[0] - cx))
    a2 = math.degrees(math.atan2(p2[1] - cy, p2[0] - cx))
    ini, fim = (a1, a2) if bulge > 0 else (a2, a1)     # bulge<0 = horário: inverte para ficar anti-horário
    while fim <= ini:
        fim += 360.0
    return (cx, cy, r, ini, fim)


def _vertices_polilinha(e):
    t = e.dxftype()
    if t == "LWPOLYLINE":
        v = [(_f(p[0]), _f(p[1]), _f(p[2])) for p in e.get_points("xyb")]
        return v, bool(e.closed)
    v = [(_f(x.dxf.location[0]), _f(x.dxf.location[1]), _f(getattr(x.dxf, "bulge", 0.0))) for x in e.vertices]
    return v, bool(getattr(e, "is_closed", False))


def primitivas_do_modelspace(msp):
    """Lista de primitivas do desenho. Tipos que não sejam LINE/CIRCLE/ARC/POLYLINE são ignorados
    (como já era antes)."""
    prim = []
    for e in msp:
        t = e.dxftype()
        try:
            if t == "LINE":
                prim.append(("L", (_f(e.dxf.start.x), _f(e.dxf.start.y)), (_f(e.dxf.end.x), _f(e.dxf.end.y))))
            elif t == "CIRCLE":
                prim.append(("C", _f(e.dxf.center.x), _f(e.dxf.center.y), _f(e.dxf.radius)))
            elif t == "ARC":
                ini, fim = _f(e.dxf.start_angle), _f(e.dxf.end_angle)
                while fim <= ini:
                    fim += 360.0
                prim.append(("A", _f(e.dxf.center.x), _f(e.dxf.center.y), _f(e.dxf.radius), ini, fim))
            elif t in ("LWPOLYLINE", "POLYLINE"):
                v, fechada = _vertices_polilinha(e)
                n = len(v)
                for i in range(n if fechada else n - 1):
                    x1, y1, b = v[i]
                    x2, y2, _ = v[(i + 1) % n]
                    arco = arco_do_bulge((x1, y1), (x2, y2), b)
                    if arco is None:
                        if math.hypot(x2 - x1, y2 - y1) > EPS:
                            prim.append(("L", (x1, y1), (x2, y2)))
                    else:
                        prim.append(("A",) + arco)
        except Exception:
            continue
    return prim


# ── medidas ─────────────────────────────────────────────────────────────────
def _angulo_dentro(ang, ini, fim):
    """O ângulo `ang` (graus) está no arco anti-horário ini→fim?"""
    a = (ang - ini) % 360.0
    return a <= (fim - ini) + 1e-9


def extremos_arco(a):
    """Pontos extremos (esquerda/direita/baixo/cima) do arco, além das pontas — para o retângulo envolvente."""
    _, cx, cy, r, ini, fim = a
    pts = [(cx + r * math.cos(math.radians(ini)), cy + r * math.sin(math.radians(ini))),
           (cx + r * math.cos(math.radians(fim)), cy + r * math.sin(math.radians(fim)))]
    for ang, (dx, dy) in ((0, (1, 0)), (90, (0, 1)), (180, (-1, 0)), (270, (0, -1))):
        if _angulo_dentro(ang, ini, fim):
            pts.append((cx + r * dx, cy + r * dy))
    return pts


def caixa(prim):
    """(xmin, ymin, xmax, ymax) EXATA (arcos incluídos — a contra-flecha entra na altura)."""
    xs, ys = [], []
    for p in prim:
        if p[0] == "L":
            xs += [p[1][0], p[2][0]]; ys += [p[1][1], p[2][1]]
        elif p[0] == "C":
            xs += [p[1] - p[3], p[1] + p[3]]; ys += [p[2] - p[3], p[2] + p[3]]
        elif p[0] == "A":
            for x, y in extremos_arco(p):
                xs.append(x); ys.append(y)
    if not xs:
        return 0.0, 0.0, 0.0, 0.0
    return min(xs), min(ys), max(xs), max(ys)


# ── transformações ──────────────────────────────────────────────────────────
def girar_90(prim, sentido_horario=False):
    """Gira o desenho 90° em torno da origem. Anti-horário: (x,y)→(-y,x); horário: (x,y)→(y,-x)."""
    if sentido_horario:
        f = lambda x, y: (y, -x)
        dang = -90.0
    else:
        f = lambda x, y: (-y, x)
        dang = 90.0
    out = []
    for p in prim:
        if p[0] == "L":
            out.append(("L", f(*p[1]), f(*p[2])))
        elif p[0] == "C":
            cx, cy = f(p[1], p[2])
            out.append(("C", cx, cy, p[3]))
        else:
            cx, cy = f(p[1], p[2])
            ini, fim = p[4] + dang, p[5] + dang
            out.append(("A", cx, cy, p[3], ini, fim))
    return out


def transladar(prim, dx, dy):
    out = []
    for p in prim:
        if p[0] == "L":
            out.append(("L", (p[1][0] + dx, p[1][1] + dy), (p[2][0] + dx, p[2][1] + dy)))
        elif p[0] == "C":
            out.append(("C", p[1] + dx, p[2] + dy, p[3]))
        else:
            out.append(("A", p[1] + dx, p[2] + dy, p[3], p[4], p[5]))
    return out


# ── cortar numa faixa vertical  xa ≤ x ≤ xb ──────────────────────────────────
def aparar_reta(p1, p2, xa, xb):
    """Parte da reta p1-p2 dentro da faixa [xa, xb] (Liang-Barsky), ou None."""
    x1, y1 = p1
    x2, y2 = p2
    dx = x2 - x1
    t0, t1 = 0.0, 1.0
    if abs(dx) < EPS:
        if not (xa - 1e-9 <= x1 <= xb + 1e-9):
            return None
    else:
        ta, tb = (xa - x1) / dx, (xb - x1) / dx
        if ta > tb:
            ta, tb = tb, ta
        t0, t1 = max(t0, ta), min(t1, tb)
        if t1 - t0 < 1e-12:
            return None
    q0 = (x1 + (x2 - x1) * t0, y1 + (y2 - y1) * t0)
    q1 = (x1 + (x2 - x1) * t1, y1 + (y2 - y1) * t1)
    if math.hypot(q1[0] - q0[0], q1[1] - q0[1]) < 1e-9:
        return None
    return q0, q1


def aparar_arco(a, xa, xb):
    """Pedaços do arco que ficam dentro da faixa [xa, xb]: lista de arcos (mesmo centro/raio)."""
    _, cx, cy, r, ini, fim = a
    if r < EPS:
        return []
    quebras = [ini, fim]
    for xc in (xa, xb):
        c = (xc - cx) / r
        if -1.0 <= c <= 1.0:
            base = math.degrees(math.acos(c))
            for ang in (base, -base):
                k = (ang - ini) % 360.0
                if k < (fim - ini):
                    quebras.append(ini + k)
    quebras = sorted(set(round(q, 9) for q in quebras))
    pedacos = []   # [ini, fim] já unindo pedaços vizinhos
    for q0, q1 in zip(quebras[:-1], quebras[1:]):
        if q1 - q0 < 1e-7:
            continue
        mid = math.radians((q0 + q1) / 2)
        xm = cx + r * math.cos(mid)
        if xa - 1e-7 <= xm <= xb + 1e-7:
            if pedacos and abs(pedacos[-1][1] - q0) < 1e-7:
                pedacos[-1][1] = q1
            else:
                pedacos.append([q0, q1])
    return [("A", cx, cy, r, q0, q1) for q0, q1 in pedacos]


def y_na_posicao(prim, xc):
    """Todos os Y onde a vertical x=xc cruza o contorno (retas e arcos)."""
    ys = []
    for p in prim:
        if p[0] == "L":
            (x1, y1), (x2, y2) = p[1], p[2]
            if abs(x2 - x1) < EPS:
                if abs(x1 - xc) < 1e-9:
                    ys += [y1, y2]
            else:
                t = (xc - x1) / (x2 - x1)
                if -1e-9 <= t <= 1 + 1e-9:
                    ys.append(y1 + t * (y2 - y1))
        elif p[0] == "A":
            _, cx, cy, r, ini, fim = p
            c = (xc - cx) / r if r > EPS else 2
            if -1.0 <= c <= 1.0:
                base = math.degrees(math.acos(c))
                for ang in (base, -base):
                    if _angulo_dentro(ang, ini, fim):
                        ys.append(cy + r * math.sin(math.radians(ang)))
    return ys


def recortar_primitivas(prim, xa, xb):
    """Primitivas que sobram na faixa [xa, xb]. Círculos (furos) ficam se o centro estiver na faixa."""
    out = []
    for p in prim:
        if p[0] == "L":
            r = aparar_reta(p[1], p[2], xa, xb)
            if r:
                out.append(("L", r[0], r[1]))
        elif p[0] == "C":
            if xa - 1e-9 <= p[1] <= xb + 1e-9:
                out.append(p)
        else:
            out.extend(aparar_arco(p, xa, xb))
    return out
