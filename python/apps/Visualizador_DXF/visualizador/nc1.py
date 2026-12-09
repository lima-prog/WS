# -*- coding: utf-8 -*-
"""
Leitor de NC1 (DSTV) para o Visualizador DXF.

Converte o NC1 num documento ezdxf EM MEMORIA (nada é gravado em disco), assim o
Visualizador desenha e analisa a peça com o mesmo código que usa para DXF.

Suportado: cabeçalho (perfil, código, comprimento, altura, espessuras, marca),
bloco BO (furos redondos), AK (contorno externo) e IK (contornos internos).
Chapa (código B): face "v", comprimento x altura. Outros perfis: faces v/o/u
desenhadas uma acima da outra (v no meio, o em cima, u embaixo).
NÃO suportado (ignorado): furo oblongo (rasgo), raio nos cantos do AK/IK,
marcações (SI), roscas, o sufixo de referência (u/o/s...) nas coordenadas.
"""
import os
import re
import ezdxf

_NUM = re.compile(r'^[-+]?\d+(?:\.\d+)?')
_BLOCOS = {"BO", "AK", "IK", "SI", "SC", "PU", "KO", "TO", "UE", "PR", "KA", "IK", "EN"}


def eh_nc1(caminho):
    return str(caminho).lower().endswith(".nc1")


def _num(tok):
    m = _NUM.match(tok.strip())
    return float(m.group(0)) if m else None


def _ler_texto(caminho):
    for enc in ("utf-8", "cp1252", "latin-1"):
        try:
            with open(caminho, "r", encoding=enc) as f:
                return f.read().splitlines()
        except UnicodeDecodeError:
            continue
    return []


def parse_nc1(caminho):
    """Devolve dict: meta (cabeçalho), furos [(face,x,y,d)], contornos [(tipo,face,[(x,y)])]."""
    linhas = _ler_texto(caminho)
    meta = {"arquivo": os.path.basename(caminho), "aviso": []}
    i = 0
    n = len(linhas)
    while i < n and linhas[i].strip().upper() != "ST":
        i += 1
    cab = []
    i += 1
    while i < n and len(cab) < 20:
        t = linhas[i].strip()
        i += 1
        if not t or t.startswith("**"):
            continue
        if t.upper() in _BLOCOS:
            i -= 1
            break
        cab.append(t)
    def g(k, conv=None):
        v = cab[k] if k < len(cab) else ""
        return _num(v) if conv else v
    meta.update({"ordem": g(0), "desenho": g(1), "marca": g(3), "material": g(4), "qtd": g(5), "perfil": g(6),
                 "codigo": g(7).upper(), "comprimento": g(8, 1), "altura": g(9, 1), "largura_aba": g(10, 1),
                 "esp_aba": g(11, 1), "esp_alma": g(12, 1)})
    furos, contornos = [], []
    bloco = None
    atual = None
    while i < n:
        t = linhas[i].strip()
        i += 1
        if not t or t.startswith("**"):
            continue
        if t.upper() in _BLOCOS and not t[0].islower():
            bloco = t.upper()
            if bloco == "EN":
                break
            atual = None
            continue
        tok = t.split()
        face = tok[0][0].lower() if tok and tok[0][0].isalpha() else None
        if face is None:
            continue
        nums = [_num(x) for x in tok[1:]]
        if bloco == "BO" and len(nums) >= 3 and None not in nums[:3]:
            furos.append((face, nums[0], nums[1], abs(nums[2])))
        elif bloco in ("AK", "IK") and len(nums) >= 2 and None not in nums[:2]:
            if atual is None:
                atual = [bloco, face, []]
                contornos.append(atual)
            atual[2].append((nums[0], nums[1]))
            if len(nums) >= 3 and nums[2] and abs(nums[2]) > 1e-9 and "raio nos cantos do contorno ignorado" not in meta["aviso"]:
                meta["aviso"].append("raio nos cantos do contorno ignorado")
    meta["furos"], meta["contornos"] = furos, contornos
    return meta


def nc1_para_doc(caminho):
    """(doc ezdxf em memória, meta). Levanta ValueError se o NC1 não tiver dimensões nem contorno."""
    meta = parse_nc1(caminho)
    L, H = meta.get("comprimento"), meta.get("altura")
    contornos, furos = meta["contornos"], meta["furos"]
    if not (L and H) and not contornos:
        raise ValueError("NC1 sem comprimento/altura no cabeçalho e sem contorno (AK).")
    doc = ezdxf.new()
    doc.header["$INSUNITS"] = 4
    msp = doc.modelspace()
    chapa = meta["codigo"] in ("B", "")
    # deslocamento vertical de cada face (chapa: só "v")
    fw = meta.get("largura_aba") or 0
    off = {"v": 0.0}
    if not chapa:
        off["o"] = (H or 0) + 20.0
        off["u"] = -(fw or 0) - 20.0
    faces_ret = {"v": H or 0, "o": fw, "u": fw}
    usados = {"v"} | {f for f, *_ in furos if f in off}
    ak_faces = {c[1] for c in contornos if c[0] == "AK"}
    for f in sorted(usados):
        if f in ak_faces or not L or not faces_ret.get(f):
            continue
        y0 = off[f]
        msp.add_lwpolyline([(0, y0), (L, y0), (L, y0 + faces_ret[f]), (0, y0 + faces_ret[f])], close=True)
    for tipo, face, pts in contornos:
        if face not in off or len(pts) < 2:
            continue
        y0 = off[face]
        msp.add_lwpolyline([(x, y + y0) for x, y in pts], close=True)
    ignorados = 0
    for face, x, y, d in furos:
        if face not in off:
            ignorados += 1
            continue
        msp.add_circle((x, y + off[face]), d / 2.0)
    if ignorados:
        meta["aviso"].append(f"{ignorados} furo(s) em face h/outra não desenhado(s)")
    meta["n_furos"] = len(furos) - ignorados
    return doc, meta


def resumo(meta):
    p = [meta.get("perfil") or "", f"marca {meta.get('marca')}" if meta.get("marca") else "",
         f"{meta.get('comprimento'):g} x {meta.get('altura'):g} mm" if meta.get("comprimento") and meta.get("altura") else "",
         f"{meta.get('n_furos', len(meta.get('furos', [])))} furo(s)"]
    return "  |  ".join(x for x in p if x)
