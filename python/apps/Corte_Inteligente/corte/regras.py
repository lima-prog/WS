# -*- coding: utf-8 -*-
"""
Regras do Corte Inteligente ("Edições especiais").

Há um PADRÃO GERAL (tamanhos de barra, parte mínima, folga de furo, se gira peça vertical) e uma lista
de REGRAS POR PEÇA: "quando o nome do DXF tiver X, faça Y". A 1ª regra ativa que combinar vale; o que a
regra não preencher vem do padrão geral.

Fica gravado em `corte_regras.json` na pasta de dados (a mesma do servidor — todo mundo enxerga as
mesmas regras).
"""
import json
import os
from dataclasses import dataclass, field

from nucleo.caminhos import RAIZ_DADOS

CAMINHO_REGRAS = os.path.join(RAIZ_DADOS, "corte_regras.json")

ACOES = {
    "normal":        "Cortar normalmente",
    "nao_cortar":    "Não cortar (peça inteira)",
    "posicoes":      "Cortar nestas posições (mm)",
    "partes_iguais": "Dividir em N partes iguais",
}
GIRAR = {
    "auto":    "Automático (vertical → horizontal)",
    "horario": "Automático, sentido horário",
    "nao":     "Nunca girar",
}

PADRAO_INICIAL = {
    "tamanhos": [6000, 5590, 5500],
    "parte_minima": 500,
    "folga_furo": 30,
    "girar": "auto",
    # aproveitamento de chapas (planejamento global dos cortes, ver corte/planejamento.py)
    "aproveitar": True,          # planeja os cortes de todas as peças juntas
    "esp_min": 9.5,              # só para espessura >= isto (abaixo a chapa é "sob demanda": não há o que aproveitar)
    "comp_chapa": 6000,          # comprimento da chapa em estoque (mm)
    "folga_partes": 0,           # espaço entre partes na mesma chapa (mm)
    "emenda_extra": False,       # aceita UMA emenda a mais se isso reduzir chapas
    "usar_inteiras": False,      # peças inteiras (<= chapa) também preenchem sobras
}


@dataclass
class Config:
    """Configuração efetiva para UM arquivo (padrão geral + regra que combinou)."""
    tamanhos: list = field(default_factory=lambda: list(PADRAO_INICIAL["tamanhos"]))
    parte_minima: float = PADRAO_INICIAL["parte_minima"]
    folga_furo: float = PADRAO_INICIAL["folga_furo"]
    girar: str = "auto"
    acao: str = "normal"
    posicoes: list = field(default_factory=list)
    n_partes: int = 0
    obs: str = ""
    regra_texto: str = ""      # descrição da regra aplicada (vai pro log)
    tamanhos_proprios: bool = False   # a regra definiu tamanhos de barra só para esta peça


def _numeros(texto):
    """'6000; 5590, 5500' → [6000.0, 5590.0, 5500.0] (aceita vírgula decimal quando separado por ';' ou espaço)."""
    t = str(texto or "").strip()
    if not t:
        return []
    t = t.replace(";", " ")
    partes = t.split() if " " in t else t.split(",")
    out = []
    for p in partes:
        p = p.strip().replace(",", ".")
        if not p:
            continue
        try:
            out.append(float(p))
        except ValueError:
            continue
    return out


def _opcional(v, tipo=float):
    if v in (None, ""):
        return None
    try:
        return tipo(str(v).replace(",", "."))
    except ValueError:
        return None


def carregar(caminho=None):
    """{'padrao': {...}, 'regras': [ {...}, ... ]} — com valores de fábrica se o arquivo não existir."""
    caminho = caminho or CAMINHO_REGRAS
    dados = {"padrao": dict(PADRAO_INICIAL), "regras": []}
    try:
        with open(caminho, "r", encoding="utf-8") as f:
            lido = json.load(f)
        if isinstance(lido.get("padrao"), dict):
            dados["padrao"].update(lido["padrao"])
        if isinstance(lido.get("regras"), list):
            dados["regras"] = [r for r in lido["regras"] if isinstance(r, dict)]
    except FileNotFoundError:
        pass
    except Exception:
        # arquivo estragado: não derruba o Corte, usa o padrão de fábrica
        pass
    return dados


def salvar(dados, caminho=None):
    caminho = caminho or CAMINHO_REGRAS
    tmp = caminho + ".tmp"
    with open(tmp, "w", encoding="utf-8") as f:
        json.dump(dados, f, ensure_ascii=False, indent=2)
    os.replace(tmp, caminho)


def _combina(regra, nome):
    if not regra.get("ativa", True):
        return False
    alvo = str(nome).upper()
    termos = [t.strip().upper() for t in str(regra.get("nome_tem", "")).replace(",", ";").split(";") if t.strip()]
    return bool(termos) and any(t in alvo for t in termos)


def config_para(nome_arquivo, dados=None):
    """Config efetiva para o arquivo (`nome_arquivo` com ou sem extensão)."""
    dados = dados if dados is not None else carregar()
    pad = dict(PADRAO_INICIAL)
    pad.update(dados.get("padrao", {}))
    cfg = Config(
        tamanhos=[float(x) for x in (pad.get("tamanhos") or PADRAO_INICIAL["tamanhos"])],
        parte_minima=float(pad.get("parte_minima") or PADRAO_INICIAL["parte_minima"]),
        folga_furo=float(pad.get("folga_furo") if pad.get("folga_furo") is not None else PADRAO_INICIAL["folga_furo"]),
        girar=pad.get("girar") if pad.get("girar") in GIRAR else "auto",
    )
    stem = os.path.splitext(os.path.basename(nome_arquivo))[0]
    for regra in dados.get("regras", []):
        if not _combina(regra, stem):
            continue
        acao = regra.get("acao") if regra.get("acao") in ACOES else "normal"
        cfg.acao = acao
        valor = _numeros(regra.get("valor", ""))
        if acao == "normal" and valor:
            cfg.tamanhos = valor
            cfg.tamanhos_proprios = True
        elif acao == "posicoes":
            cfg.posicoes = sorted(v for v in valor if v > 0)
        elif acao == "partes_iguais" and valor:
            cfg.n_partes = max(1, int(round(valor[0])))
        pm = _opcional(regra.get("parte_minima"))
        if pm is not None:
            cfg.parte_minima = pm
        ff = _opcional(regra.get("folga_furo"))
        if ff is not None:
            cfg.folga_furo = ff
        if regra.get("girar") in GIRAR:
            cfg.girar = regra["girar"]
        cfg.obs = str(regra.get("obs", "") or "")
        cfg.regra_texto = f"“{regra.get('nome_tem', '')}” → {ACOES[acao]}" + (f" ({regra.get('valor')})" if regra.get("valor") else "")
        break
    return cfg


def aproveitamento(dados=None):
    """Parâmetros do aproveitamento de chapas (com valores de fábrica para o que faltar)."""
    dados = dados if dados is not None else carregar()
    pad = dict(PADRAO_INICIAL)
    pad.update(dados.get("padrao", {}))
    try:
        return {
            "aproveitar": bool(pad.get("aproveitar", True)),
            "esp_min": float(pad.get("esp_min", 9.5)),
            "comp_chapa": float(pad.get("comp_chapa", 6000)),
            "folga_partes": float(pad.get("folga_partes", 0)),
            "emenda_extra": bool(pad.get("emenda_extra", False)),
            "usar_inteiras": bool(pad.get("usar_inteiras", False)),
        }
    except (TypeError, ValueError):
        return {"aproveitar": True, "esp_min": 9.5, "comp_chapa": 6000.0, "folga_partes": 0.0,
                "emenda_extra": False, "usar_inteiras": False}


def detectar_espessura(caminho_pasta):
    """Espessura (mm) lida do nome da pasta ou das pastas acima: '9,50 ZAR 400', 'Fluxo 1 [9,50]',
    '9_5_A572'. Devolve float ou None."""
    import re
    pasta = os.path.abspath(caminho_pasta)
    for _ in range(4):
        nome = os.path.basename(pasta)
        if not nome:
            break
        m = re.search(r"\[\s*(\d+)[,.](\d+)\s*\]", nome)
        if m:
            return float(f"{m.group(1)}.{m.group(2)}")
        m = re.match(r"^\s*(\d+),(\d+)", nome)
        if m:
            return float(f"{m.group(1)}.{m.group(2)}")
        m = re.match(r"^\s*(\d+)_(\d+)(?:_|\s|$)", nome)
        if m:
            return float(f"{m.group(1)}.{m.group(2)}")
        m = re.match(r"^\s*(\d+)_[A-Za-z]", nome)       # '3_CIVIL-300' = 3 mm
        if m:
            return float(m.group(1))
        pasta = os.path.dirname(pasta)
    return None
