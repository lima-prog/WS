# -*- coding: utf-8 -*-
"""
Agrupador de DBF para o Relatório de Ordens (portado do Validador de Fluxos — aba "Agrupador / Base", só a parte de agrupar DBF):
busca automática por obra nas pastas raiz, leitura de vários formatos (Excel/CSV/TXT/.xlsb/.dbf/zip),
padronização no esquema de 95 colunas e "Listar PCT" (OCR de print). Sem Qt: pode ser usado em threads.
"""
import os
import atexit
import io
import re
import sys
import json
import time
import zipfile
import shutil
import tempfile
import threading
import subprocess
import unicodedata
from concurrent.futures import ThreadPoolExecutor
from functools import lru_cache
from datetime import datetime, date, timedelta
from html.parser import HTMLParser

import openpyxl
import pandas as pd

try:
    from pyxlsb import open_workbook as open_xlsb
except ImportError:
    open_xlsb = None


# ═══════════════════════════════════════════════════════════════════
# ESQUEMA PADRÃO DA DBF (mesmas 95 colunas da ferramenta HTML)
# ═══════════════════════════════════════════════════════════════════
ESQUEMA_DBF = [
    "NUM_COM", "NUM_DIS", "TRA_PEZ", "MAR_PEZ", "DES_PEZ", "POS_PEZ", "QTA_PEZ",
    "NOM_PRO", "LUN_PRO", "LAR_PRO", "SPE_PRO", "MAT_PRO", "PUN_LIS", "SUN_LIS",
    "IDENTIFICADOR", "ESPESSURA", "Desenho", "Descrição", "Material", "Chapas",
    "Peso", "Qtd", "MARCA+TRECHO", "adcionar1", "adcionar2", "ÚLTIMO_PROCESSO",
    "REVISÃO", "FUR", "DESENVOLVIMENTO", "VOLUME", "Identifier", "END_MARCA",
    "GRUPO LIC", "ACABAMENTO", "TIPO PINTURA",
    "COR PINTURA1", "COR PINTURA2", "COR PINTURA3",
    "COMP B - PINT LIQ 1", "COMP C - PINT LIQ 1", "COMP B - PINT LIQ 2",
    "COMP C - PINT LIQ 2", "COMP B - PINT LIQ 3", "COMP C - PINT LIQ 3",
    "PESO_ESP_SV_1", "MICRAGEM1", "PESO_ESP_SV_2", "MICRAGEM2",
    "PESO_ESP_SV_3", "MICRAGEM3", "Grupo FOCCO", "Peso Total", "Pintura Total",
    "QTD_PINTURA_1", "QTD_PINTURA_2", "QTD_PINTURA_3",
    "QTD - COMP B - PINT LIQ 1", "QTD - COMP C - PINT LIQ 1",
    "QTD - COMP B - PINT LIQ 2", "QTD - COMP C - PINT LIQ 2",
    "QTD - COMP B - PINT LIQ 3", "QTD - COMP C - PINT LIQ 3", "PINT_DIF",
    "Desenho FOCCO", "Tempo Rep", "Descrição Focco", "Material Focco",
    "Almoxarifado", "LINHA", "TRECHO", "TIPO LINHA", "PREFIXO_CONJUNTO",
    "PREFIXO PEÇA", "COMP", "LARGURA", "ALTURA", "AREA UNIT", "AREA TOTAL",
    "PESO UNIT", "PESO TOTAL", "TIPO MAT", "ESP ALMA", "ESP FLANGE",
    "TEKLA COD FOCCO", "PERFIL TEKLA", "POLIVIGA", "DESENHISTA", "PROJETISTA",
    "FLG_REC", "TIPO_GEOM", "RECORTE", "DIAM_FURO", "FURO_OBL", "QTD_FUROS",
    "Unid Med",
]

# Nomes alternativos (DBFs antigas usam o cabecalho "amigavel")
ALIAS_DBF = {
    'NUM_DIS': ['N LIBERACAO', 'Nº LIBERAÇÃO'],
    'TRA_PEZ': ['ULT. PROCESSO 1', 'ÚLT. PROCESSO 1'],
    'MAR_PEZ': ['MARCA'],
    'DES_PEZ': ['PRODUTO ACABADO'],
    'POS_PEZ': ['POSICAO', 'POSIÇÃO'],
    'QTA_PEZ': ['QTD PC TT GERAL', 'QTD PÇ TT GERAL'],
    'NOM_PRO': ['MATERIA-PRIMA', 'MATÉRIA-PRIMA'],
    'LUN_PRO': ['COMPRIMENTO (mm)'],
    'LAR_PRO': ['LARGURA (mm)'],
    'SPE_PRO': ['ESPESSURA (mm)'],
    'MAT_PRO': ['COMPOSICAO MP 1', 'COMPOSIÇÃO MP 1'],
    'PUN_LIS': ['PESO UNIT (KG)'],
    'SUN_LIS': ['AREA (mm)', 'ÁREA (mm)'],
    'IDENTIFICADOR': ['GEOMETRIA PERFIL'],
    'ESPESSURA': ['ESPESSURA GERAL (mm)'],
    'Desenho': ['N DESENHO', 'Nº DESENHO'],
    'Descrição': ['DESC. OBJETO/MARCA'],
    'Material': ['COMPOSICAO MP 2', 'COMPOSIÇÃO MP 2'],
    'Chapas': ['FORMATO CHAPA'],
    'Peso': ['PESO TT (KG)'],
    'Qtd': ['QTD PC TT MP', 'QTD PÇ TT MP'],
    'ÚLTIMO_PROCESSO': ['ULTIMO PROCESSO', 'ÚLTIMO PROCESSO', 'ULT. PROCESSO 2', 'ÚLT. PROCESSO 2'],
    'FUR': ['FURACAO', 'FURAÇÃO'],
    'Peso Total': ['PESO TT (KG)_V2', 'PESO TOTAL_V2'],
    'TRECHO': ['OF-TRECHO'],
    'DESENHISTA': ['DESENHISTA'],
    'PROJETISTA': ['PROJETISTA'],
}



# ═══════════════════════════════════════════════════════════════════
# UTILITÁRIOS DE TEXTO
# ═══════════════════════════════════════════════════════════════════
_RE_ESPACOS = re.compile(r'\s+')
_RE_NAO_ALNUM = re.compile(r'[^A-Z0-9]')


def _norm_cru(v):
    if v is None:
        return ''
    s = str(v).replace('\u00a0', ' ')
    s = unicodedata.normalize('NFD', s)
    s = ''.join(c for c in s if unicodedata.category(c) != 'Mn')
    return _RE_ESPACOS.sub(' ', s).strip().upper()


@lru_cache(maxsize=1 << 18)
def _norm_c(tipo, v):                      # a chave leva o TIPO: 1, 1.0 e True têm o mesmo hash mas viram textos diferentes
    return _norm_cru(v)


@lru_cache(maxsize=1 << 18)
def _squash_c(tipo, v):
    return _RE_NAO_ALNUM.sub('', _norm_cru(v))


def norm(v):
    try:
        return _norm_c(type(v), v)         # os mesmos textos/números se repetem muito nas DBF: memoriza o resultado
    except TypeError:
        return _norm_cru(v)


def squash(v):
    try:
        return _squash_c(type(v), v)
    except TypeError:
        return _RE_NAO_ALNUM.sub('', _norm_cru(v))


def find_col(header, *nomes):
    H = [norm(h) for h in header]
    Hs = [squash(h) for h in header]
    for n in nomes:
        nn = norm(n)
        if nn in H:
            return H.index(nn)
    for n in nomes:
        a = squash(n)
        if a and a in Hs:
            return Hs.index(a)
    for n in nomes:
        a = squash(n)
        if len(a) >= 5:
            for i, h in enumerate(Hs):
                if h and a in h:
                    return i
    return -1


def parse_br(v):
    if v is None or v == '':
        return 0.0
    s = str(v).strip()
    if not s:
        return 0.0
    if ',' in s and '.' not in s:
        s = s.replace(',', '.')
    elif '.' in s and ',' in s:
        s = s.replace('.', '').replace(',', '.')
    try:
        return float(s)
    except ValueError:
        return 0.0


# ═══════════════════════════════════════════════════════════════════
# LEITURA MULTIFORMATO DE ARQUIVOS DE DBF
# ═══════════════════════════════════════════════════════════════════
def ext_of(path):
    return os.path.splitext(path)[1].lower().lstrip('.')


def _parece_html(path):
    """Varios exports de ERP (FOCCO inclusive) salvam uma tabela HTML com
    extensao .xls/.xlsx — o Excel abre numa boa, mas as libs de planilha
    nao. Sniff dos primeiros bytes pra detectar isso antes de tentar abrir
    como binario de verdade."""
    try:
        with open(path, 'rb') as f:
            head = f.read(1000)
        for enc in ('utf-8', 'latin1'):
            try:
                s = head.decode(enc, errors='ignore').lower()
                if '<html' in s or '<!doctype' in s or '<table' in s:
                    return True
                break
            except Exception:
                continue
    except Exception:
        pass
    return False


class _ExtratorTabelasHTML(HTMLParser):
    """Extrai <table>...</table> de um HTML usando so a biblioteca padrao
    do Python (nada de lxml/html5lib) — export de ERP costuma vir com
    HTML tosco, mas isso aqui e tolerante o bastante pra esses casos."""

    def __init__(self):
        super().__init__(convert_charrefs=True)
        self.tabelas = []
        self._pilha_tabela = []   # cada item: lista de linhas da tabela atual
        self._linha_atual = None
        self._celula_atual = None
        self._em_celula = False

    def handle_starttag(self, tag, attrs):
        if tag == 'table':
            self._pilha_tabela.append([])
        elif tag == 'tr' and self._pilha_tabela:
            self._linha_atual = []
        elif tag in ('td', 'th') and self._pilha_tabela:
            self._em_celula = True
            self._celula_atual = []
        elif tag == 'br' and self._em_celula:
            self._celula_atual.append(' ')

    def handle_endtag(self, tag):
        if tag == 'table' and self._pilha_tabela:
            self.tabelas.append(self._pilha_tabela.pop())
        elif tag == 'tr' and self._linha_atual is not None:
            if self._pilha_tabela:
                self._pilha_tabela[-1].append(self._linha_atual)
            self._linha_atual = None
        elif tag in ('td', 'th') and self._em_celula:
            texto = ''.join(self._celula_atual).replace('\xa0', ' ').strip()
            if self._linha_atual is not None:
                self._linha_atual.append(texto if texto else None)
            self._em_celula = False
            self._celula_atual = None

    def handle_data(self, data):
        if self._em_celula and self._celula_atual is not None:
            self._celula_atual.append(data)


def _html_para_tabelas(path):
    with open(path, 'rb') as f:
        raw = f.read()
    for enc in ('utf-8', 'latin1'):
        try:
            texto = raw.decode(enc)
            break
        except UnicodeDecodeError:
            continue
    else:
        texto = raw.decode('utf-8', errors='ignore')

    parser = _ExtratorTabelasHTML()
    parser.feed(texto)
    tabelas = [t for t in parser.tabelas if t]
    if not tabelas:
        raise RuntimeError('nenhuma <table> encontrada no arquivo HTML')
    # normaliza largura das linhas (linhas mais curtas ficam com None no resto)
    out = []
    for i, rows in enumerate(tabelas):
        largura = max((len(r) for r in rows), default=0)
        rows_norm = [r + [None] * (largura - len(r)) for r in rows]
        out.append((f'Tabela {i + 1}' if len(tabelas) > 1 else 'HTML', rows_norm))
    return out


def ler_arquivo_tabular(path):
    """Le qualquer formato suportado -> lista de (nome_aba, linhas) onde
    linhas e uma lista de listas (uma por linha), sem cabecalho fixo."""
    ext = ext_of(path)

    # Exports de ERP as vezes vem com extensao de Excel mas conteudo HTML —
    # sniffar antes de decidir qual biblioteca usar.
    if ext in ('xlsx', 'xlsm', 'xls', 'csv', 'txt') and _parece_html(path):
        return _html_para_tabelas(path)

    if ext in ('xlsx', 'xlsm'):
        wb = openpyxl.load_workbook(path, data_only=True, read_only=True)
        try:
            out = []
            for name in wb.sheetnames:
                ws = wb[name]
                rows = [list(r) for r in ws.iter_rows(values_only=True)]
                out.append((name, rows))
        finally:
            wb.close()                  # read_only mantém o arquivo aberto até fechar: sem isso o Windows trava o arquivo
        return out
    if ext == 'xls':
        # .xls binario legado (BIFF8) — precisa do engine xlrd
        try:
            planilhas = pd.read_excel(path, sheet_name=None, header=None, engine='xlrd')
        except ImportError:
            raise RuntimeError('xlrd nao instalado — pip install xlrd para ler .xls antigo')
        return [(nome, df.where(df.notna(), None).values.tolist()) for nome, df in planilhas.items()]
    if ext == 'xlsb':
        if open_xlsb is None:
            raise RuntimeError('pyxlsb nao instalado — nao consigo ler .xlsb')
        out = []
        with open_xlsb(path) as wb:
            for name in wb.sheets:
                with wb.get_sheet(name) as sheet:
                    rows = [[c.v for c in r] for r in sheet.rows()]
                out.append((name, rows))
        return out
    if ext in ('csv', 'txt', 'tsv', 'prn'):
        sep = '\t' if ext == 'tsv' else None
        for _enc in ('utf-8', 'latin1'):
            try:
                _r = _ler_csv_rapido(path, sep, _enc)
            except UnicodeDecodeError:
                continue
            except Exception:
                _r = None
            if _r is not None:
                return [(os.path.basename(path), _r)]
            break
        try:
            df = pd.read_csv(path, sep=sep, engine='python', header=None,
                              dtype=str, keep_default_na=False, encoding='utf-8')
        except UnicodeDecodeError:
            df = pd.read_csv(path, sep=sep, engine='python', header=None,
                              dtype=str, keep_default_na=False, encoding='latin1')
        return [(os.path.basename(path), df.values.tolist())]
    if ext == 'dbf':
        try:
            from dbfread import DBF
        except ImportError:
            raise RuntimeError('dbfread nao instalado — pip install dbfread para ler .dbf (dBase)')
        table = DBF(path, encoding='latin1', ignore_missing_memofile=True)
        header = table.field_names
        rows = [header] + [[rec.get(f) for f in header] for rec in table]
        return [(os.path.basename(path), rows)]
    raise RuntimeError(f'formato ".{ext}" nao suportado')


CHAVES_DBF = ['MAR_PEZ', 'NUM_COM', 'POS_PEZ', 'DES_PEZ', 'NUM_DIS', 'QTA_PEZ',
              'PESO TOTAL', 'MARCA+TRECHO', 'GRUPO LIC']


def _ler_planilha_alvo_rapido(path):
    """Mesmo resultado de escolher_planilha_dbf(ler_arquivo_tabular(path)), mas SÓ lê inteira a aba escolhida
    (pontua as demais só pelas primeiras 500 linhas, que é tudo que a escolha usa). None = não se aplica."""
    ext = ext_of(path)
    if ext in ('xlsx', 'xlsm'):
        if _parece_html(path):
            return None
        wb = openpyxl.load_workbook(path, data_only=True, read_only=True)
        try:
            nomes = list(wb.sheetnames)
            if len(nomes) == 1:
                alvo = nomes[0]
            else:
                topo = [(n, [list(r) for r in wb[n].iter_rows(values_only=True, max_row=500)]) for n in nomes]
                esc = escolher_planilha_dbf(topo)
                if not esc:
                    return None
                alvo = esc['nome']
            rows = [list(r) for r in wb[alvo].iter_rows(values_only=True)]
        finally:
            wb.close()
        return escolher_planilha_dbf([(alvo, rows)])
    if ext == 'xlsb' and open_xlsb is not None:
        from itertools import islice
        with open_xlsb(path) as wb:
            nomes = list(wb.sheets)
            if len(nomes) == 1:
                alvo = nomes[0]
            else:
                topo = []
                for n in nomes:
                    with wb.get_sheet(n) as sh:
                        topo.append((n, [[c.v for c in r] for r in islice(sh.rows(), 500)]))
                esc = escolher_planilha_dbf(topo)
                if not esc:
                    return None
                alvo = esc['nome']
            with wb.get_sheet(alvo) as sh:
                rows = [[c.v for c in r] for r in sh.rows()]
        return escolher_planilha_dbf([(alvo, rows)])
    return None


def _ler_csv_rapido(path, sep, enc):
    """pd.read_csv no motor C (muito mais rápido que o 'python'); o separador automático é detectado como o pandas faz
    (csv.Sniffer na 1ª linha). Qualquer problema -> None (quem chama cai no caminho antigo)."""
    import csv as _csv
    if sep is None:
        with open(path, 'r', encoding=enc, errors='strict') as f:
            linha = ''
            for linha in f:
                if linha.strip():
                    break
        try:
            sep = _csv.Sniffer().sniff(linha).delimiter
        except Exception:
            return None
        if not sep or len(sep) != 1:
            return None
    df = pd.read_csv(path, sep=sep, engine='c', header=None, dtype=str, keep_default_na=False, encoding=enc)
    return df.values.tolist()


def achar_cabecalho(rows, chaves=CHAVES_DBF, limite=30):
    melhor, score = -1, 0
    for i in range(min(limite, len(rows))):
        cel = [squash(v) for v in (rows[i] or [])]
        sc = sum(1 for k in chaves if squash(k) in cel)
        if sc > score:
            score, melhor = sc, i
        if sc >= 2:
            break
    if melhor >= 0 and score > 0:
        return melhor
    for i in range(min(limite, len(rows))):
        if sum(1 for v in (rows[i] or []) if norm(v) != '') >= 3:
            return i
    return 0


def escolher_planilha_dbf(planilhas):
    """Escolhe a aba/tabela mais provavel de ser a DBF dentro do arquivo."""
    melhor, melhor_score = None, -10**9
    for nome, rows in planilhas:
        if not rows:
            continue
        hi = achar_cabecalho(rows)
        cel = [squash(v) for v in (rows[hi] or [])]
        score = sum(1 for k in CHAVES_DBF if squash(k) in cel)
        score += min(len(rows), 500) / 500.0  # desempata por tamanho
        if norm(nome).find('CONSOLIDAD') >= 0:
            score -= 30
        if score > melhor_score:
            melhor_score, melhor = score, {'nome': nome, 'rows': rows, 'hi': hi}
    return melhor


def linha_eh_cabecalho(row, nomes_conhecidos):
    cel = [squash(v) for v in (row or []) if squash(v)]
    if len(cel) < 4:
        return False
    return sum(1 for v in cel if v in nomes_conhecidos) >= 6


NOMES_CONHECIDOS = set(squash(c) for c in ESQUEMA_DBF)
for _k, _vs in ALIAS_DBF.items():
    for _v in _vs:
        NOMES_CONHECIDOS.add(squash(_v))

IE = {c: i for i, c in enumerate(ESQUEMA_DBF) if c not in {}}
# indices fixos (primeira ocorrencia de cada nome, ESQUEMA_DBF nao repete nomes)
IE = {}
for i, c in enumerate(ESQUEMA_DBF):
    if c not in IE:
        IE[c] = i


def mapear_esquema(hdr_rows):
    norms = [[norm(v) for v in h] for h in hdr_rows]
    squs = [[squash(v) for v in h] for h in hdr_rows]
    usados = set()

    def busca(nome):
        n, q = norm(nome), squash(nome)
        for H in norms:
            for i, v in enumerate(H):
                if v == n and i not in usados:
                    return i
        if q:
            for H in squs:
                for i, v in enumerate(H):
                    if v == q and i not in usados:
                        return i
        return -1

    mapa = []
    for c in ESQUEMA_DBF:
        i = busca(c)
        if i < 0:
            for a in ALIAS_DBF.get(c, []):
                i = busca(a)
                if i >= 0:
                    break
        if i >= 0:
            usados.add(i)
        mapa.append(i)
    return mapa


def _vazio(v):
    """True pra None, string vazia, e NaN (float ou numpy) — protege contra
    qualquer formato que vaze NaN como float em vez de None."""
    if v is None:
        return True
    if isinstance(v, float) and v != v:  # NaN e a unica coisa que nao é igual a si mesma
        return True
    return False


def _recuperar_num_com_de_data(num_com_bruto, num_dis):
    """Quando o OF (ex.: "2001-7-22") parece uma data válida, o Excel às
    vezes converte a célula pra data de verdade sem querer, e o que sobra
    é um número de série gigante (ex.: 37094) em vez do texto certo.
    Detecta isso e recupera o texto original comparando com o que está
    embutido na NUM_DIS (que não sofre essa conversão, por estar dentro
    de um texto maior)."""
    try:
        serial = float(num_com_bruto)
    except (TypeError, ValueError):
        return None
    if serial != int(serial) or not (1 <= serial <= 200000):
        return None
    try:
        data = datetime(1899, 12, 30) + timedelta(days=int(serial))
    except OverflowError:
        return None
    candidato = f'{data.year}-{data.month}-{data.day}'
    if num_dis and candidato in str(num_dis):
        return candidato
    return None


def normalizar_dbf(rows):
    """Le linhas brutas de uma planilha e devolve no ESQUEMA_DBF padrao."""
    hi = achar_cabecalho(rows)
    hdr_rows = [[('' if _vazio(v) else str(v)) for v in (rows[hi] or [])]]
    p = hi + 1
    while p < len(rows) and len(hdr_rows) < 3 and linha_eh_cabecalho(rows[p], NOMES_CONHECIDOS):
        hdr_rows.append([('' if _vazio(v) else str(v)) for v in (rows[p] or [])])
        p += 1
    mapa = mapear_esquema(hdr_rows)
    iPT, iP, iPOS, iMAR = IE['Peso Total'], IE['Peso'], IE['POS_PEZ'], IE['MAR_PEZ']
    iNUMCOM, iNUMDIS = IE['NUM_COM'], IE['NUM_DIS']
    out = []
    for k in range(p, len(rows)):
        r = rows[k] or []
        if linha_eh_cabecalho(r, NOMES_CONHECIDOS):
            continue
        nr = [('' if (i < 0 or i >= len(r) or _vazio(r[i])) else str(r[i]).strip()) for i in mapa]
        # limpa "nan"/"NaN" literal que eventualmente vaze como texto de alguma
        # planilha de origem (mesma causa: NaN virando string antes da gente ver)
        nr = ['' if v.lower() == 'nan' else v for v in nr]
        # corrige NUM_COM que o Excel converteu pra data sem querer
        recuperado = _recuperar_num_com_de_data(nr[iNUMCOM], nr[iNUMDIS])
        if recuperado:
            nr[iNUMCOM] = recuperado
        # linha e "vazia de verdade" se nenhuma coluna que identifica a peça
        # tem conteudo — nao olha as 95 colunas, porque linhas de template
        # sem peça nenhuma ainda carregam resíduo de fórmula (ex.: GRUPO LIC
        # cai em "Verificar", Peso Total em "0.0", TRECHO em um código de
        # erro tipo "0xf") mesmo estando vazias na prática.
        colunas_identificam_peca = (iNUMCOM, IE['NUM_DIS'], iMAR, iPOS, IE['DES_PEZ'])
        if not any(nr[i].strip() for i in colunas_identificam_peca):
            continue
        out.append(nr)
    return out, hi


def _ler_um_dbf(p):
    entry = {'path': p, 'nome': os.path.basename(p), 'status': 'lendo', 'rows': None, 'msg': ''}
    try:
        alvo = None
        try:
            alvo = _ler_planilha_alvo_rapido(p)
        except Exception:
            alvo = None
        if not alvo:
            planilhas = ler_arquivo_tabular(p)
            alvo = escolher_planilha_dbf(planilhas)
        if not alvo:
            raise RuntimeError('nenhuma planilha com dados')
        rows, hi = normalizar_dbf(alvo['rows'])
        if not rows:
            raise RuntimeError('0 linhas de dados reconhecidas')
        entry['rows'] = rows
        entry['status'] = 'ok'
        entry['msg'] = f'{len(rows)} linhas · aba "{alvo["nome"]}"'
    except Exception as e:
        entry['status'] = 'erro'
        entry['msg'] = str(e)
    return entry


def _ler_dbfs(paths):
    """Le uma lista de arquivos de DBF e devolve as entries prontas pra
    lista da tela (na MESMA ordem dos caminhos) — le varios arquivos ao mesmo tempo
    (rede/disco) e roda em thread separada, nao mexe em nada do Qt."""
    paths = list(paths)
    if len(paths) <= 1:
        return [_ler_um_dbf(p) for p in paths]
    with ThreadPoolExecutor(max_workers=min(8, len(paths))) as ex:
        return list(ex.map(_ler_um_dbf, paths))


EXT_DBF_BUSCA_PRIORIDADE = {'.csv': 0, '.xlsx': 1, '.xlsm': 1, '.xlsb': 1, '.xls': 2, '.txt': 2, '.tsv': 2, '.dbf': 3}
_PASTA_TEMP_BUSCA = None  # criada sob demanda, fica pro resto da sessao do app


def _pasta_temp_busca():
    global _PASTA_TEMP_BUSCA
    if _PASTA_TEMP_BUSCA is None or not os.path.isdir(_PASTA_TEMP_BUSCA):
        _PASTA_TEMP_BUSCA = tempfile.mkdtemp(prefix='ppcp_dbf_busca_')
    return _PASTA_TEMP_BUSCA


def _nome_bate_obra(nome_base, obra_lower):
    """Confere se o nome do arquivo (sem extensao) e da obra pedida — nao
    e so prefixo solto, senao "2058-102-02_L1" bateria por engano com
    "2058-102-02_L111" (arquivo diferente, mesma raiz de nome)."""
    nb = nome_base.lower()
    if nb == obra_lower:
        return True
    if nb.startswith(obra_lower) and nb[len(obra_lower):len(obra_lower) + 1] in ('_', '-', ' '):
        return True
    return False


def _listar_pasta_segura(pasta):
    """os.scandir + já separa arquivo de subpasta num passo só (evita
    uma chamada de stat() extra por item, que em rede é mais uma
    viagem de ida e volta) — devolve [] se a pasta não puder ser lida
    (sem permissão, caiu a rede etc.), sem derrubar a busca inteira."""
    try:
        with os.scandir(pasta) as it:
            return list(it)
    except OSError:
        return []


def _processar_uma_pasta(pasta):
    """Olha só o conteúdo DIRETO de uma pasta (não desce nas subpastas,
    nem abre os .zip aqui — isso roda em paralelo à parte, junto com os
    .zip achados nas OUTRAS pastas do mesmo nível, ver
    _escanear_raiz_completa) — devolve (achados_desta_pasta,
    lista_de_subpastas_pra_descer, lista_de_zips_pra_abrir)."""
    achados_aqui = []
    subpastas = []
    zips = []
    prioridade_pasta = 0 if os.path.basename(pasta).strip().upper() == 'DBF' else 1
    for entry in _listar_pasta_segura(pasta):
        try:
            eh_pasta = entry.is_dir(follow_symlinks=False)
        except OSError:
            continue
        if eh_pasta:
            subpastas.append(entry.path)
            continue
        base, ext = os.path.splitext(entry.name)
        if ext.lower() == '.zip':
            zips.append(entry.path)
            continue
        prioridade_ext = EXT_DBF_BUSCA_PRIORIDADE.get(ext.lower())
        if prioridade_ext is None:
            continue
        achados_aqui.append(((prioridade_pasta, prioridade_ext), base, entry.path))
    return achados_aqui, subpastas, zips


def _escanear_raiz_completa(raiz, max_workers=24):
    """Varre a raiz inteira (recursivo, pastas + dentro de .zip) — I/O
    puro de disco/rede, sem processar obra nenhuma ainda. Devolve uma
    lista "crua" de candidatos (prioridade, nome_base, caminho_ou_zip)
    pra quem chama CACHEAR e reusar em várias buscas de obra sem
    repetir essa varredura cara (importante em rede/Drive, onde só
    listar a árvore de pastas já é lento).

    Varre nível por nível (não pasta por pasta como os.walk) — em cada
    nível, TODAS as pastas daquele nível são listadas ao mesmo tempo
    num pool de threads, em vez de uma de cada vez. Numa pasta de rede
    (SMB, Drive mapeado...), cada "abrir pasta" é uma viagem de ida e
    volta pela rede — listar 20 pastas ao mesmo tempo é muito mais
    rápido que listar 20 pastas uma atrás da outra, mesmo que o total
    Também abre em paralelo todos os .zip achados dentro de um mesmo
    nível — em vez de abrir um zip de cada vez (dentro do processamento
    de cada pasta), todos os zips daquele nível são abertos ao mesmo
    tempo entre si também."""
    if not os.path.isdir(raiz):
        return []
    achados = []
    nivel_atual = [raiz]
    with ThreadPoolExecutor(max_workers=max_workers) as ex:
        while nivel_atual:
            proximo_nivel = []
            todos_zips_do_nivel = []
            for achados_pasta, subpastas, zips in ex.map(_processar_uma_pasta, nivel_atual):
                achados.extend(achados_pasta)
                proximo_nivel.extend(subpastas)
                todos_zips_do_nivel.extend(zips)
            if todos_zips_do_nivel:
                for achados_zip in ex.map(_escanear_zip_completo, todos_zips_do_nivel):
                    achados.extend(achados_zip)
            nivel_atual = proximo_nivel
    return achados


def _escanear_zip_completo(caminho_zip):
    """Só lista o que tem dentro do .zip (barato) — a extração de
    verdade (cara) só acontece depois, pros poucos arquivos que
    baterem com a obra (ver _filtrar_e_extrair)."""
    achados = []
    try:
        with zipfile.ZipFile(caminho_zip) as z:
            for nome_interno in z.namelist():
                if nome_interno.endswith('/'):
                    continue
                base, ext = os.path.splitext(os.path.basename(nome_interno))
                prioridade_ext = EXT_DBF_BUSCA_PRIORIDADE.get(ext.lower())
                if prioridade_ext is None:
                    continue
                pasta_pai = os.path.basename(os.path.dirname(nome_interno)).strip().upper()
                prioridade_pasta = 0 if pasta_pai == 'DBF' else 1
                achados.append(((prioridade_pasta, prioridade_ext), base, ('__zip__', caminho_zip, nome_interno)))
    except (zipfile.BadZipFile, OSError):
        pass
    return achados


_CACHE_EXTRAIDOS = {}   # (zip, membro) -> (mtime do zip, arquivo já extraído): não extrai de novo na mesma sessão


def _filtrar_e_extrair(achados, obra_lower):
    """Filtra a lista já escaneada (barato, só em memória) e SÓ AGORA
    extrai do .zip os poucos arquivos que realmente bateram com a
    obra — nunca extrai o zip inteiro."""
    candidatos = []
    for prioridade, base, caminho in achados:
        if not _nome_bate_obra(base, obra_lower):
            continue
        if isinstance(caminho, tuple) and caminho and caminho[0] == '__zip__':
            _, caminho_zip, nome_interno = caminho
            try:
                mt = os.path.getmtime(caminho_zip)
            except OSError:
                continue
            ch = (caminho_zip, nome_interno)
            ja = _CACHE_EXTRAIDOS.get(ch)
            if ja and ja[0] == mt and os.path.isfile(ja[1]):
                destino = ja[1]
            else:
                # uma subpasta por zip/membro: o nome do arquivo continua igual, mas zips diferentes não se sobrescrevem
                pasta_dest = os.path.join(_pasta_temp_busca(), '%x' % (abs(hash(ch)) & 0xFFFFFFFF))
                destino = os.path.join(pasta_dest, os.path.basename(nome_interno))
                try:
                    os.makedirs(pasta_dest, exist_ok=True)
                    with zipfile.ZipFile(caminho_zip) as z, z.open(nome_interno) as origem, open(destino, 'wb') as saida:
                        shutil.copyfileobj(origem, saida)
                except (zipfile.BadZipFile, OSError, KeyError):
                    continue
                _CACHE_EXTRAIDOS[ch] = (mt, destino)
            candidatos.append((prioridade, base.lower(), destino))
        else:
            candidatos.append((prioridade, base.lower(), caminho))
    return candidatos


def _candidatos_em_pasta(pasta, obra_lower):
    """Varre uma pasta (recursivo) procurando arquivos de DBF cujo nome
    bate com a obra. Prioriza os que estao numa subpasta "DBF" (o padrao
    real: .../<obra>/<obra-trecho>/DBF/<arquivo>) e, entre formatos
    diferentes do mesmo arquivo (ex.: .csv e .dbf lado a lado), prefere
    o mais facil de ler (.csv/.xlsx antes de .dbf). Qualquer .zip
    encontrado pelo caminho (nao só a pasta inteira da obra zipada, mas
    tambem um lote especifico zipado dentro da pasta) é aberto e
    procurado por dentro tambem. Usada pra pasta pequena e já
    direcionada (a subpasta da própria obra) — pra escanear uma raiz
    GRANDE inteira, prefira _escanear_raiz_completa + _filtrar_e_extrair,
    que permite cachear a varredura entre várias buscas."""
    return _filtrar_e_extrair(_escanear_raiz_completa(pasta), obra_lower)


def _candidatos_em_zip(caminho_zip, obra_lower):
    """Mesma busca, mas dentro de um .zip — extrai os que baterem pra uma
    pasta temporaria (a lib de leitura precisa de um caminho de arquivo
    de verdade, nao consegue ler direto de dentro do zip)."""
    return _filtrar_e_extrair(_escanear_zip_completo(caminho_zip), obra_lower)


def _melhor_por_arquivo(candidatos):
    """Entre candidatos com o MESMO nome base (o mesmo arquivo em formatos
    diferentes, ex.: .csv e .dbf lado a lado), fica só com o de maior
    prioridade. Depois, pra essa MESMA obra buscada: se tiver pelo menos
    um resultado em CSV, os que sobraram em formato pior são descartados
    — mesmo com nome base diferente (comum quando a mesma peça está
    espelhada em mais de uma pasta raiz com nome levemente diferente) —
    fica só com o(s) CSV. Sem nenhum CSV no meio, mantém o comportamento
    de sempre (cada nome base diferente conta como arquivo diferente,
    ex.: lotes diferentes de uma obra "solta")."""
    melhores = {}
    for prioridade, nome_base, caminho in candidatos:
        atual = melhores.get(nome_base)
        if atual is None or prioridade < atual[0]:
            melhores[nome_base] = (prioridade, caminho)
    if not melhores:
        return []
    melhor_prioridade_ext = min(p[0][1] for p in melhores.values())
    if melhor_prioridade_ext == 0:  # 0 = .csv, sempre o formato preferido
        return [c[1] for c in melhores.values() if c[0][1] == 0]
    return [c[1] for c in melhores.values()]


def diagnosticar_pasta_raiz(raiz):
    """Ferramenta de depuração pra quando a busca não acha nada numa
    pasta que devia ter a obra — mostra exatamente o que o Python
    consegue enxergar ali, sem adivinhar. Útil pra pastas de rede/Drive
    que às vezes escondem coisa do app sem dar erro nenhum."""
    linhas = [f'Caminho testado: {raiz}']
    if not os.path.isdir(raiz):
        linhas.append('✕ Esse caminho NÃO é uma pasta acessível agora (pode ter caído a rede, '
                       'o Drive não estar sincronizado, ou o caminho estar errado).')
        return linhas
    linhas.append('✓ A pasta abre normalmente.')
    try:
        entradas = sorted(os.listdir(raiz))
    except OSError as e:
        linhas.append(f'✕ A pasta abre mas não consigo LISTAR o conteúdo dela: {e}')
        return linhas
    pastas = [e for e in entradas if os.path.isdir(os.path.join(raiz, e))]
    arquivos = [e for e in entradas if not os.path.isdir(os.path.join(raiz, e))]
    linhas.append(f'\nDentro dela, vejo {len(pastas)} pasta(s) e {len(arquivos)} arquivo(s) direto no primeiro nível:')
    for p in pastas[:40]:
        linhas.append(f'  📁 {p}')
    if len(pastas) > 40:
        linhas.append(f'  … e mais {len(pastas) - 40} pasta(s)')
    for a in arquivos[:40]:
        marcador = ' ← é um .zip' if a.lower().endswith('.zip') else ''
        linhas.append(f'  📄 {a}{marcador}')
    if len(arquivos) > 40:
        linhas.append(f'  … e mais {len(arquivos) - 40} arquivo(s)')

    zips = [a for a in arquivos if a.lower().endswith('.zip')]
    if zips:
        linhas.append(f'\nTestando os .zip encontrados nesse primeiro nível:')
        for z in zips[:10]:
            caminho_zip = os.path.join(raiz, z)
            if not zipfile.is_zipfile(caminho_zip):
                linhas.append(f'  ✕ {z} — não abre como zip válido (pode estar corrompido ou ainda '
                               f'baixando/sincronizando pelo Drive)')
                continue
            try:
                with zipfile.ZipFile(caminho_zip) as zf:
                    nomes = zf.namelist()
                linhas.append(f'  ✓ {z} — abre normalmente, {len(nomes)} item(ns) dentro')
                for n in nomes[:15]:
                    linhas.append(f'      {n}')
                if len(nomes) > 15:
                    linhas.append(f'      … e mais {len(nomes) - 15} item(ns)')
            except (zipfile.BadZipFile, OSError) as e:
                linhas.append(f'  ✕ {z} — encontrado mas deu erro ao abrir: {e}')
    return linhas


def _candidatos_rapidos_bruto(raiz, prefixo_obra):
    """Devolve a lista "crua" (sem filtrar por obra ainda) do atalho
    rápido — a subpasta ou .zip com o número da obra direto na raiz —
    ou None se nem um nem outro existir (aí quem chamou precisa cair
    pra varredura lenta da raiz inteira)."""
    pasta_obra = os.path.join(raiz, prefixo_obra)
    zip_obra = os.path.join(raiz, prefixo_obra + '.zip')
    if os.path.isdir(pasta_obra):
        return _escanear_raiz_completa(pasta_obra)
    if os.path.isfile(zip_obra):
        return _escanear_zip_completo(zip_obra)
    return None


def _listar_raiz_nivel1(raiz):
    """Lista só o primeiro nível da raiz (não recursivo) — usado pra
    reconhecer o padrão comum em pastas de backup/Drive onde a pasta OU
    o .zip da obra já ficam DIRETO na raiz com o código completo da
    obra-trecho no nome (ex.: "2113-4-21_L1", "2113-4-21_L1.zip"), sem
    uma subpasta intermediária só com o número solto da obra. Rápido
    mesmo numa raiz com milhares de itens, porque é UMA listagem só —
    não desce em nenhuma subpasta."""
    try:
        with os.scandir(raiz) as it:
            return list(it)
    except OSError:
        return []


def _candidatos_por_prefixo_na_raiz(entradas_raiz, obra_lower):
    """Entre as entradas do primeiro nível da raiz (já listadas por
    _listar_raiz_nivel1), acha as que baterem com o texto da obra —
    pasta ou .zip — e devolve os achados CRUS de dentro delas (quem
    chama ainda precisa passar por _filtrar_e_extrair, igual o atalho A
    — aqui só evita descer nas milhares de outras pastas que não têm
    nada a ver com a obra buscada)."""
    candidatos = []
    for entry in entradas_raiz:
        eh_zip = entry.name.lower().endswith('.zip')
        nome_sem_ext = entry.name[:-4] if eh_zip else entry.name
        if not _nome_bate_obra(nome_sem_ext, obra_lower):
            continue
        try:
            eh_pasta = (not eh_zip) and entry.is_dir(follow_symlinks=False)
        except OSError:
            continue
        if eh_pasta:
            candidatos.extend(_escanear_raiz_completa(entry.path))
        elif eh_zip:
            candidatos.extend(_escanear_zip_completo(entry.path))
    return candidatos


# ─────────────────────────────────────────────────────────────────────────────
# LISTAR PCT — lê um print (imagem) da planilha do pacote e lista as obras da coluna OF-TRECHO.
# Porta do "Listar PCT" (HTML do SISTEMA PPCPM). A leitura (OCR) roda no próprio PC:
#   1º RapidOCR (pip install rapidocr-onnxruntime — só pip, já traz o modelo, funciona offline);
#   2º pytesseract (só se o Tesseract estiver instalado no Windows).
# ─────────────────────────────────────────────────────────────────────────────
_RE_PCT_1 = re.compile(r'(?<![\d.,/-])(\d{4})-(\d{1,3})-(\d{2})(?![\d.,/])')
_RE_PCT_2 = re.compile(r'(?<![\d.,/-])(\d{4})-(\d{1,3})(\d{2})(?![\d.,/-])')   # traço sumiu na leitura: 2151-321 → 2151-3-21


def pct_obras_do_texto(txt):
    """Acha OF-TRECHO (4 dígitos-1 a 3 dígitos-2 dígitos, ex.: 2057-100-03) num texto, na ordem em que aparecem, sem repetir.
    Devolve no formato do campo de obras do Validador: '2057-100-03' (sem espaços)."""
    t = re.sub(r'[ \t]*[-–—~_][ \t]*', '-', str(txt))
    achados = []
    for rx in (_RE_PCT_1, _RE_PCT_2):
        for m in rx.finditer(t):
            achados.append((m.start(), f'{m.group(1)}-{m.group(2)}-{m.group(3)}'))
    achados.sort(key=lambda x: x[0])
    saida = []
    for _, o in achados:
        if o not in saida:
            saida.append(o)
    return saida


def _pct_dist1(a, b):
    """0 = iguais, 1 = diferem em 1 caractere (troca/falta/sobra), 2 = mais que isso."""
    if a == b:
        return 0
    if abs(len(a) - len(b)) > 1:
        return 2
    i = j = d = 0
    while i < len(a) and j < len(b):
        if a[i] == b[j]:
            i += 1
            j += 1
            continue
        d += 1
        if d > 1:
            return 2
        if len(a) > len(b):
            i += 1
        elif len(a) < len(b):
            j += 1
        else:
            i += 1
            j += 1
    return d + (len(a) - i) + (len(b) - j)


def pct_corrigir(lista, conhecidas):
    """Corrige leituras erradas do OCR usando as OF-TRECHO conhecidas (ex.: 2170-22-01 lido errado vira 2170-2-01
    se 2170-2-01 for conhecida — só quando existe UMA candidata que difere em 1 caractere no trecho do meio)."""
    kn = {}
    for c in conhecidas or []:
        v = re.sub(r'\s+', '', str(c))
        m = re.fullmatch(r'(\d{4})-(\d{1,3})-(\d{2})', v)
        if m:
            kn[v] = m.groups()
    if not kn:
        return list(lista)
    saida = []
    for o in lista:
        v = re.sub(r'\s+', '', str(o))
        m = re.fullmatch(r'(\d{4})-(\d{1,3})-(\d{2})', v)
        fim = o
        if m and v not in kn:
            c = [k for k in kn.values() if k[0] == m.group(1) and k[2] == m.group(3) and _pct_dist1(k[1], m.group(2)) == 1]
            if len(c) == 1:
                fim = f'{c[0][0]}-{c[0][1]}-{c[0][2]}'
        if fim not in saida:
            saida.append(fim)
    return saida


def _pct_palavras_ocr(caminho):
    """Lê a imagem e devolve [(texto, x0, y0, x1, y1), ...]. Tenta RapidOCR e depois pytesseract."""
    erros = []
    if ocr_disponivel():
        return _ocr_servidor_ler(caminho)
    erros.append('RapidOCR não instalado')
    try:
        import pytesseract
        from PIL import Image
        d = pytesseract.image_to_data(Image.open(caminho), output_type=pytesseract.Output.DICT)
        pal = []
        for i, t in enumerate(d['text']):
            if str(t).strip():
                pal.append((str(t), d['left'][i], d['top'][i], d['left'][i] + d['width'][i], d['top'][i] + d['height'][i]))
        return pal
    except Exception as e:
        erros.append(f'Tesseract indisponível ({e.__class__.__name__})')
    raise RuntimeError('Não achei um leitor de imagens (OCR) neste computador.\n'
                       'Instale com:  pip install rapidocr-onnxruntime\n(' + '; '.join(erros) + ')')


def _pasta_ocr():
    """Pasta própria do leitor de imagens (fora do Python do programa, pra NÃO mexer em numpy/opencv dele)."""
    base = os.environ.get('LOCALAPPDATA') or os.path.join(os.path.expanduser('~'), '.cache')
    return os.path.join(base, 'ppcp_dxf_ferramentas', 'ocr_libs')


def ocr_disponivel():
    """True se o leitor de imagens (RapidOCR) já está instalado (na pasta própria ou no Python do programa)."""
    import importlib.util as _iu
    if os.path.isdir(os.path.join(_pasta_ocr(), 'rapidocr_onnxruntime')):
        return True
    try:
        return _iu.find_spec('rapidocr_onnxruntime') is not None
    except Exception:
        return False


def _rodar_python_isolado(args, timeout=240):
    """Roda o Python do programa num PROCESSO SEPARADO (sem janela). Se o leitor travar/cair, só ele cai — o programa continua aberto."""
    import subprocess
    env = dict(os.environ)
    for k in ('QT_QPA_PLATFORM_PLUGIN_PATH', 'QT_PLUGIN_PATH', 'PYTHONHOME', 'PYTHONPATH'):
        env.pop(k, None)
    return subprocess.run([sys.executable] + args, capture_output=True, text=True, timeout=timeout, env=env,
                          creationflags=getattr(subprocess, 'CREATE_NO_WINDOW', 0))


_SCRIPT_OCR_SERVIDOR = r"""
import sys, json, re
sys.path.insert(0, sys.argv[1])
try:
    sys.stdin.reconfigure(encoding='utf-8'); sys.stdout.reconfigure(encoding='utf-8')
except Exception:
    pass
import numpy as np, cv2
from rapidocr_onnxruntime import RapidOCR
eng = RapidOCR()
RX_OBRA = re.compile(r'\d{4}\s*[-–—~_]\s*\d')

def ler(caminho):
    img = cv2.imdecode(np.fromfile(caminho, dtype=np.uint8), cv2.IMREAD_COLOR)
    if img is None:
        return []
    try:                                              # rápido: acha as caixas, lê só o cabeçalho e a coluna OF-TRECHO
        dt, _ = eng.text_detector(img)
        if dt is None or len(dt) < 1:
            return []
        boxes = eng.sorted_boxes(dt)
        crops = eng.get_crop_img_list(img, boxes)
    except Exception:
        res, _ = eng(img)                             # versão do leitor diferente: modo completo
        return [[str(t), min(p[0] for p in c), min(p[1] for p in c), max(p[0] for p in c), max(p[1] for p in c)] for c, t, _s in (res or [])]
    n = len(boxes)
    ext = [(float(min(p[0] for p in b)), float(min(p[1] for p in b)), float(max(p[0] for p in b)), float(max(p[1] for p in b))) for b in boxes]
    texto = {}
    def ler_idx(idx):
        idx = [i for i in idx if i not in texto]
        if idx:
            rec, _ = eng.text_recognizer([crops[i] for i in idx])
            for i, r in zip(idx, rec):
                texto[i] = str(r[0])
    cab = None
    for ini in range(0, n, 24):                       # 1) procura o cabeçalho "TRECHO" de cima pra baixo
        ler_idx(range(ini, min(ini + 24, n)))
        cab = next((i for i in range(ini, min(ini + 24, n)) if re.search('TRECHO', texto.get(i, ''), re.I)), None)
        if cab is not None:
            break
    if cab is not None:                               # 2) lê só a coluna dele (±60% da largura), da linha do cabeçalho pra baixo
        larg = max(ext[cab][2] - ext[cab][0], 1.0)
        a, b = ext[cab][0] - larg * 0.6, ext[cab][2] + larg * 0.6
        ler_idx([i for i in range(n) if a <= (ext[i][0] + ext[i][2]) / 2 <= b and ext[i][1] >= ext[cab][1] - 2])
    if cab is None or not any(RX_OBRA.search(texto.get(i, '')) for i in texto):
        ler_idx(range(n))                             # não achou: lê tudo (igual ao modo completo)
    return [[texto[i], *ext[i]] for i in sorted(texto)]

print("@@PRONTO@@", flush=True)
for linha in sys.stdin:
    caminho = linha.rstrip('\r\n')
    if not caminho:
        continue
    try:
        print("@@JSON@@" + json.dumps(ler(caminho)), flush=True)
    except Exception as e:
        print("@@ERRO@@" + repr(e), flush=True)
"""

_OCR_SRV = {'proc': None}
_OCR_LOCK = threading.Lock()


def _ocr_parar_servidor():
    p = _OCR_SRV.get('proc')
    _OCR_SRV['proc'] = None
    if p is not None and p.poll() is None:
        try:
            p.kill()
        except Exception:
            pass


atexit.register(_ocr_parar_servidor)


def _ocr_servidor():
    """Processo do leitor, mantido ABERTO entre uma leitura e outra (o modelo só carrega uma vez → leituras seguintes são bem mais rápidas)."""
    import subprocess
    p = _OCR_SRV.get('proc')
    if p is not None and p.poll() is None:
        return p
    env = dict(os.environ)
    for k in ('QT_QPA_PLATFORM_PLUGIN_PATH', 'QT_PLUGIN_PATH', 'PYTHONHOME', 'PYTHONPATH'):
        env.pop(k, None)
    p = subprocess.Popen([sys.executable, '-c', _SCRIPT_OCR_SERVIDOR, _pasta_ocr()], stdin=subprocess.PIPE, stdout=subprocess.PIPE,
                         stderr=subprocess.STDOUT, text=True, encoding='utf-8', errors='replace', env=env,
                         creationflags=getattr(subprocess, 'CREATE_NO_WINDOW', 0))
    _OCR_SRV['proc'] = p
    sobras = []
    timer = threading.Timer(120, p.kill)
    timer.start()
    try:
        for lin in p.stdout:
            if lin.startswith('@@PRONTO@@'):
                return p
            sobras.append(lin.rstrip())
    finally:
        timer.cancel()
    _OCR_SRV['proc'] = None
    raise RuntimeError('O leitor de imagens não abriu.\n' + '\n'.join(sobras[-6:]))


def ocr_aquecer():
    """Abre o leitor em segundo plano (chamado ao abrir o programa) pra primeira leitura já sair rápida. Nunca levanta erro."""
    try:
        if ocr_disponivel():
            with _OCR_LOCK:
                _ocr_servidor()
    except Exception:
        pass


def _ocr_servidor_ler(caminho):
    with _OCR_LOCK:
        for tentativa in (1, 2):                       # se o leitor tiver caído, abre de novo e tenta mais uma vez
            p = _ocr_servidor()
            timer = threading.Timer(240, p.kill)
            timer.start()
            sobras = []
            try:
                p.stdin.write(caminho + '\n')
                p.stdin.flush()
                for lin in p.stdout:
                    if lin.startswith('@@JSON@@'):
                        return [tuple(x) for x in json.loads(lin[8:])]
                    if lin.startswith('@@ERRO@@'):
                        raise RuntimeError('O leitor de imagens falhou nesta imagem: ' + lin[8:].strip())
                    sobras.append(lin.rstrip())
            except (OSError, ValueError):
                pass
            finally:
                timer.cancel()
            _ocr_parar_servidor()
            if tentativa == 2:
                raise RuntimeError('O leitor de imagens caiu (o programa continua aberto).\n' + '\n'.join(sobras[-6:]))


def instalar_leitor_ocr(progresso=None):
    """Instala o RapidOCR numa pasta própria (pip --target), SEM alterar os pacotes do Python do programa.
    Devolve True; se falhar, levanta o erro com o fim do log do pip."""
    if getattr(sys, 'frozen', False):
        raise RuntimeError('Este programa está rodando como .exe empacotado, e não dá para instalar o leitor por ele.\n'
                           'Rode pelo Python (python main.py) ou peça para incluir "rapidocr-onnxruntime" no build.')
    if progresso:
        progresso('Instalando o leitor de imagens (pode levar alguns minutos)…')
    pasta = _pasta_ocr()
    os.makedirs(pasta, exist_ok=True)
    cmd = ['-m', 'pip', 'install', '--upgrade', '--target', pasta, 'rapidocr-onnxruntime']
    r = _rodar_python_isolado(cmd, timeout=1500)
    if r.returncode != 0:
        fim = '\n'.join((r.stdout + '\n' + r.stderr).strip().splitlines()[-8:])
        raise RuntimeError('Não consegui instalar o leitor de imagens.\nTente no Prompt de Comando:\n  pip install --target "'
                           + pasta + '" rapidocr-onnxruntime\n\n' + fim)
    t = _rodar_python_isolado(['-c', 'import sys; sys.path.insert(0, sys.argv[1]); import rapidocr_onnxruntime; print("ok")', pasta], timeout=300)
    if t.returncode != 0 or 'ok' not in t.stdout:
        raise RuntimeError('Instalou, mas o leitor não abriu neste Python:\n' + '\n'.join((t.stdout + t.stderr).strip().splitlines()[-6:]))
    return True


def ler_obras_da_imagem(caminho, conhecidas=None, progresso=None):
    """Listar PCT: lê o print da planilha do pacote e devolve as obras (OF-TRECHO) da coluna OF-TRECHO,
    ex.: ['2170-2-01', '2170-101-01']. Se não achar o cabeçalho "OF-TRECHO"/"TRECHO", procura no texto todo."""
    if progresso:
        progresso('Lendo a imagem (OCR)…')
    pal = _pct_palavras_ocr(caminho)
    lista = []
    cab = next((p for p in pal if re.search(r'TRECHO', p[0], re.I)), None)
    if cab:
        larg = max(cab[3] - cab[1], 1)
        a, b = cab[1] - larg * 0.6, cab[3] + larg * 0.6
        col = [p for p in pal if a <= (p[1] + p[3]) / 2 <= b and p[2] >= cab[2] - 2]
        col.sort(key=lambda p: (p[2], p[1]))
        lista = pct_obras_do_texto('\n'.join(p[0] for p in col))
    if not lista:
        pal.sort(key=lambda p: (p[2], p[1]))
        lista = pct_obras_do_texto('\n'.join(p[0] for p in pal))
    return pct_corrigir(lista, conhecidas)


def buscar_dbfs_por_obra(raizes, obras, busca_completa=False, progresso=None):
    """Pra cada obra (ex.: "2058-102-02" ou só "2058"), procura o(s)
    arquivo(s) de DBF correspondentes — testando TODAS as pastas raiz da
    lista "raizes" e juntando os candidatos antes de escolher, pra se a
    mesma peça existir em mais de uma pasta raiz (ex.: csv numa, xlsb
    noutra) ficar só com UMA versão (a de maior prioridade — csv >
    xlsb/xlsm > xls/txt/tsv > dbf), nunca trazendo duplicado.

    Tenta, em ordem, 3 jeitos de achar cada obra — os 2 primeiros
    SEMPRE rodam (são rápidos), o 3º só se busca_completa=True:

    1) Atalho "padrão A": .../<raiz>/<PREFIXO da obra>/<obra-trecho>/DBF/...
       — uma pasta só com o número antes do "-" agrupando os trechos.
    2) Atalho "padrão B": .../<raiz>/<obra-trecho completo>[_algo]/DBF/...
       (ou .../<raiz>/<obra-trecho completo>[_algo].zip) — quando a
       pasta/zip da obra já fica DIRETO na raiz com o código completo
       no nome (comum em backups do Drive, ex.: "2113-4-21_L1.zip").
       Isso só precisa listar o primeiro nível da raiz UMA vez (rápido
       mesmo com milhares de itens ali) e cacheia essa listagem pra
       reusar entre todas as obras buscadas.
    3) Varredura lenta: desce em TODA a árvore de pastas da raiz,
       nível por nível, em paralelo — só roda se os atalhos 1 e 2 não
       acharem nada em NENHUMA raiz E busca_completa=True (senão pode
       levar minutos numa pasta de rede muito grande/cheia).

    Aceita a "pasta da obra" tanto normal quanto zipada (.zip). Uma obra
    "solta" (ex.: "2058", sem trecho) pode casar com vários arquivos
    DIFERENTES (lotes diferentes) — todos entram, isso não é duplicata.
    Devolve (encontrados: [caminho,...], nao_achadas: [obra,...])."""
    def avisa(msg):
        if progresso:
            progresso(msg)

    if isinstance(raizes, str):
        raizes = [raizes]
    raizes = [r.strip() for r in raizes if r and r.strip()]
    obras_limpas = [o.strip() for o in obras if o and o.strip()]
    prefixos = sorted({o.split('-')[0] for o in obras_limpas})

    cache_rapido = {}    # (raiz, prefixo) -> lista crua | None (nao achou atalho A)
    cache_nivel1 = {}    # raiz -> lista de entradas do primeiro nivel (pro atalho B)
    cache_lenta = {}     # raiz -> lista crua (varredura da raiz inteira)

    avisa(f'Verificando o atalho de {len(prefixos)} obra(s) em {len(raizes)} pasta(s) raiz…')
    with ThreadPoolExecutor(max_workers=16) as ex:
        futuros_rapidos = {(raiz, prefixo): ex.submit(_candidatos_rapidos_bruto, raiz, prefixo)
                            for raiz in raizes for prefixo in prefixos}
        futuros_nivel1 = {raiz: ex.submit(_listar_raiz_nivel1, raiz) for raiz in raizes}

        raizes_precisam_lenta = set()
        for chave, fut in futuros_rapidos.items():
            cache_rapido[chave] = fut.result()
            if cache_rapido[chave] is None:
                raizes_precisam_lenta.add(chave[0])
        for raiz, fut in futuros_nivel1.items():
            cache_nivel1[raiz] = fut.result()

        if busca_completa and raizes_precisam_lenta:
            avisa(f'Atalho não achou tudo — varrendo {len(raizes_precisam_lenta)} pasta(s) raiz inteira(s) '
                  f'(pode demorar)…')
            futuros_lentos = {raiz: ex.submit(_escanear_raiz_completa, raiz) for raiz in raizes_precisam_lenta}
            for raiz, fut in futuros_lentos.items():
                cache_lenta[raiz] = fut.result()

    avisa('Cruzando resultados…')
    encontrados, nao_achadas = [], []
    for obra in obras_limpas:
        prefixo_obra = obra.split('-')[0]
        candidatos_todas_raizes = []
        for raiz in raizes:
            bruto = cache_rapido.get((raiz, prefixo_obra))
            if bruto is not None:
                achou_a = _filtrar_e_extrair(bruto, obra.lower())
                candidatos_todas_raizes.extend(achou_a)
                if achou_a:
                    continue
                # PPCPM V367: a pasta/zip com o número da obra existe, mas este trecho não está nela —
                # ainda tenta o atalho B (ex.: "2001-5-22_L1.zip" direto na raiz do BACKUP - LIBERAÇÕES FOCCO)
            # atalho A não achou nessa raiz — tenta o atalho B (pasta/zip
            # com o código completo direto no primeiro nível da raiz)
            entradas_nivel1 = cache_nivel1.get(raiz)
            if entradas_nivel1:
                bruto_nivel1 = _candidatos_por_prefixo_na_raiz(entradas_nivel1, obra.lower())
                candidatos_todas_raizes.extend(_filtrar_e_extrair(bruto_nivel1, obra.lower()))
            if raiz in cache_lenta:
                candidatos_todas_raizes.extend(_filtrar_e_extrair(cache_lenta[raiz], obra.lower()))

        # junta os candidatos de TODAS as raizes antes de escolher — se a
        # mesma peça existir em duas pastas raiz diferentes (csv numa,
        # xlsb noutra, por exemplo), fica só com a de maior prioridade,
        # uma vez só, em vez de trazer duplicado
        achados = _melhor_por_arquivo(candidatos_todas_raizes)

        if achados:
            encontrados.extend(achados)
        else:
            nao_achadas.append(obra)
    return encontrados, nao_achadas


# ═══════════════════════════════════════════════════════════════════
# RELATÓRIO DE FLUXOS (leitura, nunca alterado)
# ═══════════════════════════════════════════════════════════════════
def _pos_base_colapsada(pos):
    """Versão antiga/agressiva: remove TAMBÉM o número da sub-peça
    (ex.: "@1", "_2"). Usada só de fallback, quando não existe entrada
    pro número de sub-peça exato — mantê-la sempre como primeira opção
    causava erro: sub-peças da MESMA posição podem ter Fluxo DIFERENTE
    entre si (caso real: "-103@1" = Fluxo 3, "-103@2"/"-103@3" = Fluxo 2 —
    colapsar tudo fazia a última sobrescrever as outras)."""
    s = str(pos)
    s = re.split(r'[@\[]', s, maxsplit=1)[0].strip()
    s = re.sub(r'_(\d+|[ULC])$', '', s, flags=re.IGNORECASE)
    return s


def _pos_base(pos):
    """Normaliza a posição PRESERVANDO o número da sub-peça (ex.: "@1"
    vira "_1", pro mesmo formato que a DBF já usa) — porque sub-peças da
    mesma posição podem ter Fluxo diferente entre si (confirmado num caso
    real). Só remove:
    1) sufixo de layout de corte entre colchetes (ex.: "-299@1[A]",
       "-299@1[B]") — isso sim é sempre a MESMA peça física, só cortada
       em duas metades pro nesting;
    2) sufixo de dobra (ex.: "CVL850P10_U", "7-01_E-3_U") — U/L/C so
       indicam o lado da dobra, é a mesma marca."""
    s = str(pos)
    s = re.sub(r'\[[A-Za-z]\]$', '', s).strip()
    s = re.sub(r'@(\d+)$', r'_\1', s)
    s = re.sub(r'_[ULC]$', '', s, flags=re.IGNORECASE)
    return s


def _pos_sem_subtrecho(pos):
    """Tira o prefixo de subtrecho (ex.: "2-02_", "4-70_", "3-01_") do
    começo da posição — usado só pra checar as regras fixas (marcas
    "padrão" tipo ED-13/ALT4800-1/PDG-1 que se repõem em vários
    subtrechos/obras diferentes, sempre com a mesma máquina)."""
    return re.sub(r'^\d+-\d+_', '', str(pos).strip())




# ═══════════════════════════════════════════════════════════════════
# Extensão do Relatório de Fluxos: também reconhece pasta de obra no formato "NNNN - NOME DA OBRA"
# ═══════════════════════════════════════════════════════════════════
def _eh_pasta_segura(ent):
    try:
        return ent.is_dir(follow_symlinks=False)
    except OSError:
        return False


def buscar_dbfs_por_obra_ext(raizes, obras, busca_completa=False, progresso=None):
    """Igual a buscar_dbfs_por_obra, mas as obras não achadas ainda são procuradas em pastas "NNNN - NOME"
    direto na raiz (ex.: "2064 - SHOPEE"). Devolve (encontrados, nao_achadas)."""
    encontrados, nao = buscar_dbfs_por_obra(raizes, obras, busca_completa, progresso)
    if not nao:
        return encontrados, nao
    if isinstance(raizes, str):
        raizes = [raizes]
    raizes = [r.strip() for r in raizes if r and r.strip()]
    ainda = []
    with ThreadPoolExecutor(max_workers=8) as ex:          # lista o 1º nível de cada raiz UMA vez só (não uma vez por obra)
        niveis1 = dict(zip(raizes, ex.map(_listar_raiz_nivel1, raizes)))
    pastas_raiz = {raiz: [e for e in ents if _eh_pasta_segura(e)] for raiz, ents in niveis1.items()}
    varridas = {}                                           # pasta "NNNN - NOME" -> achados crus (varre cada uma só uma vez)
    for obra in nao:
        pref = obra.strip().split('-')[0].strip()
        cands = []
        rx = re.compile(r'^' + re.escape(pref) + r'\s*[-_]\s*\D')
        for raiz in raizes:
            for ent in pastas_raiz.get(raiz, ()):
                if rx.match(ent.name):
                    if ent.path not in varridas:
                        varridas[ent.path] = _escanear_raiz_completa(ent.path)
                    cands.extend(_filtrar_e_extrair(varridas[ent.path], obra.strip().lower()))
        achados = [c for c in _melhor_por_arquivo(cands) if c not in encontrados]
        if achados:
            encontrados.extend(achados)
        else:
            ainda.append(obra)
    return encontrados, ainda

import json
from collections import Counter, defaultdict

# ═══════════════════════════════════════════════════════════════════
# CLEBER / CDI / DBF AGRUPADAS (mesma lógica da aba DBF da planilha PPCPM)
# ═══════════════════════════════════════════════════════════════════
RAIZES_PADRAO = ["D:/", "G:/.shortcut-targets-by-id/1ZwSq5uhu8VPwI99yMC0iAhkM3Ep2MZB1/LIBERACOES/LIBERAÇÕES FOCCO"]

def _log_nulo(_msg):
    pass


_DBF_MARCAS = {k.upper(): v for k, v in json.loads('{"AB": ["ABSORVEDOR DE ENERGIA", "LINHA DE VIDA", "Matriz"], "AMPOLA": ["AMPOLA", "Verificar", "S/ Prod."], "AR": ["ARRUELA", "ACESSÓRIOS", "Matriz"], "ARRUELA": ["ARRUELA ALMOX", "Verificar", "S/ Prod."], "ARL": ["ARRUELA DE LINHA DE VIDA", "LINHA DE VIDA", "Matriz + Filial"], "BR": ["BARRA ROSCADA", "ACESSÓRIOS BARRA", "Filial"], "BR_ALMOX": ["BARRA ROSCADA ALMOX", "Verificar", "S/ Prod."], "BC": ["BARRA ROSCADA PARA CALHA", "ACESSÓRIOS BARRA", "Filial"], "BDB": ["BERÇO DE BOBINA", "BERÇO DE BOBINA", "Matriz"], "BOB": ["BOBINA ESLITADA", "BOBINA TELHA ZIPADA", "Filial"], "BOQUETA": ["BOQUETA", "Verificar", "S/ Prod."], "BUCHA": ["BUCHA NYLON", "Verificar", "S/ Prod."], "CABOACO": ["CABO DE ACO", "Verificar", "S/ Prod."], "CPR": ["CAIXA DE PRESSÃO (CALHAS)", "ACESSÓRIOS CSC", "Filial"], "CCT": ["CALÇO PARA TELHA", "ACESSÓRIOS CSC", "Filial"], "CALCO": ["CALCO TRAPEZIO", "ACESSÓRIOS CSC", "Filial"], "C": ["CALHA", "ACESSÓRIOS CSC", "Filial"], "C-": ["CALHA-", "ACESSÓRIOS CSC", "Filial"], "CA": ["CANTONEIRA DE APOIO A", "ACESSÓRIOS", "Matriz"], "CB": ["CANTONEIRA DE BORDA", "ACESSÓRIOS", "Matriz"], "CBA": ["CANTONEIRA DE BORDA A", "ACESSÓRIOS", "Matriz"], "CAF": ["CANTONEIRA DE FORRO", "ACESSÓRIOS", "Matriz"], "CLL": ["CANTONEIRA DE LIGAÇÃO", "ACESSÓRIOS", "Matriz"], "W": ["CARTOLA", "TERÇA/CARTOLAS", "Matriz + Filial"], "CATALIZADOR": ["CATALIZADOR", "Verificar", "S/ Prod."], "CH": ["CHAPA", "ACESSÓRIOS", "Matriz"], "CP": ["CHAPA PISO", "ESCADA", "Matriz"], "CHR": ["CHAPAS PARA RUFOS", "ACESSÓRIOS CSC", "Filial"], "CLIP": ["CLIP", "Verificar", "S/ Prod."], "CCA": ["CLIP CABO DE ACO", "Verificar", "S/ Prod."], "P": ["PILAR METALICO", "VIGA/PILARES/SOLDADOS", "Matriz"], "XC": ["COMPLEMENTO DE CONTRAVENTO", "ACESSÓRIOS BARRA", "Filial"], "CF": ["CONSOLE DE FIXAÇÃO", "ACESSÓRIOS SOLDADOS", "Matriz"], "CR": ["CONTRA RUFO", "ACESSÓRIOS CSC", "Filial"], "X": ["CONTRAVENTO", "ACESSÓRIOS BARRA", "Filial"], "XV": ["CONTRAVENTO VERTICAL", "ACESSÓRIOS BARRA", "Filial"], "CO": ["COPINHO", "ACESSÓRIOS SOLDADOS", "Matriz"], "CME": ["CUMEEIRA TRAPEZOIDAL P/TP100", "TELHAS", "Filial"], "CMA": ["CUMEEIRA TRAPEZOIDAL P/TP40", "TELHAS", "Filial"], "DR": ["DEGRAU", "ESCADA", "Matriz"], "DM": ["DOMUS", "Verificar", "S/ Prod."], "ELETRODO": ["ELETRODO", "Verificar", "S/ Prod."], "ES": ["ESCADA DE MARINHEIRO", "ESCADA", "Matriz"], "EV": ["ESTICADOR DE VEDAMENTO", "ACESSÓRIOS", "Matriz + Filial"], "E": ["ESTICADOR DE COBERTA", "ACESSÓRIOS", "Matriz + Filial"], "D": ["ESTICADOR DIAGONAL", "ACESSÓRIOS BARRA", "Filial"], "DVA": ["ESTICADOR DIAGONAL A", "ACESSÓRIOS BARRA", "Filial"], "DV": ["ESTICADOR DIAGONAL DE VEDAMENTO", "ACESSÓRIOS BARRA", "Filial"], "FITA": ["FITA-INSUTAPE", "Verificar", "S/ Prod."], "FI": ["FIXAÇÃO INFERIOR", "ACESSÓRIOS", "Matriz + Filial"], "GB": ["GABARITO", "Verificar", "S/ Prod."], "GOIVA": ["GOIVA", "Verificar", "S/ Prod."], "GP": ["GRADE PISO", "ESCADA", "Matriz"], "GC": ["GUARDA CORPO", "ESCADA", "Matriz"], "IT": ["INDICADOR DE TENSÃO", "LINHA DE VIDA", "Matriz"], "K": ["INSERTS", "INSERTS", "Matriz + Filial"], "ITL": ["ISOTELHA", "Verificar", "S/ Prod."], "LA": ["LA", "Verificar", "S/ Prod."], "L": ["LANTERNIN", "ACESSÓRIOS CSC", "Filial"], "LG": ["LONGARINA", "ACESSÓRIOS", "Matriz"], "LE": ["LATERAL DA ESCADA", "ESCADA", "Matriz"], "LV": ["LUVA DE CONTRAVENTO", "ACESSÓRIOS SOLDADOS", "Matriz + Filial"], "MF": ["MAO FRANCESA", "ACESSÓRIOS", "Matriz + Filial"], "MFC": ["MÃO FRANCESA CAIXA", "ACESSÓRIOS SOLDADOS", "Matriz + Filial"], "MS": ["MESA", "Verificar", "S/ Prod."], "MTL": ["MONTANTE DA LINHA DE VIDA", "LINHA DE VIDA", "Matriz + Filial"], "TP": ["NÃO USAR", "Verificar", "S/ Prod."], "RIF": ["NÃO USAR 1", "Verificar", "S/ Prod."], "DT": ["NÃO USAR 10", "Verificar", "S/ Prod."], "ER": ["NÃO USAR 11", "Verificar", "S/ Prod."], "MT": ["NÃO USAR 15", "Verificar", "S/ Prod."], "PF": ["PONTALETE FECHAMENTO", "VIGA/PILARES/SOLDADOS", "Matriz"], "PS": ["PILAR SOLDADO", "VIGA/PILARES/SOLDADOS", "Matriz"], "PP": ["NÃO USAR 19", "Verificar", "S/ Prod."], "BE": ["NÃO USAR 2", "Verificar", "S/ Prod."], "RF": ["REFORÇO", "ACESSÓRIOS", "Matriz"], "RT": ["RETENTOR", "ACESSÓRIOS", "Matriz"], "SF": ["SUPORTE FECHAMENTO", "ACESSÓRIOS", "Matriz"], "SM": ["NÃO USAR 24", "Verificar", "S/ Prod."], "ST": ["SUPORTE TERÇA", "ACESSÓRIOS SOLDADOS", "Matriz + Filial"], "SV": ["NÃO USAR 26", "Verificar", "S/ Prod."], "TB": ["TERÇA CAMARA FRIA", "TERÇA/CARTOLAS", "Matriz + Filial"], "DVB": ["NÃO USAR 29", "Verificar", "S/ Prod."], "DVC": ["NÃO USAR 30", "Verificar", "S/ Prod."], "CUM": ["NÃO USAR 31", "Verificar", "S/ Prod."], "XA": ["NÃO USAR 32", "Verificar", "S/ Prod."], "TPD": ["NÃO USAR 33", "Verificar", "S/ Prod."], "RBI": ["NÃO USAR 35", "Verificar", "S/ Prod."], "RBS": ["NÃO USAR 36", "Verificar", "S/ Prod."], "RPL": ["NÃO USAR 37", "Verificar", "S/ Prod."], "CS": ["NÃO USAR 6", "Verificar", "S/ Prod."], "DE": ["DIAGONAL DE EXTREMIDADE", "PERFIL U JOIST", "Filial"], "DG": ["NÃO USAR 9", "Verificar", "S/ Prod."], "PAINEL": ["PAINEL WALL", "Verificar", "S/ Prod."], "PARAF": ["PARAFUSO", "Verificar", "S/ Prod."], "PSR": ["PASSADOR RETO", "LINHA DE VIDA", "Matriz + Filial"], "PSC": ["PASSANTE CURVO", "LINHA DE VIDA", "Matriz + Filial"], "PT": ["PATAMAR", "ESCADA", "Matriz"], "PM": ["PATAMAR ESCADA", "ESCADA", "Matriz"], "PC": ["PENDURAL DE CALHA", "ACESSÓRIOS", "Matriz + Filial"], "PD": ["PERFIL DE DOMUS", "ACESSÓRIOS CSC", "Filial"], "PR": ["PILARETE", "VIGA/PILARES/SOLDADOS", "Matriz"], "PL": ["PONTALETE", "VIGA/PILARES/SOLDADOS", "Matriz"], "PORCA": ["PORCA ALMOX", "Verificar", "S/ Prod."], "REBITE": ["REBITE", "Verificar", "S/ Prod."], "RAC": ["RUFO ARREMANTE DE CALHA", "ACESSÓRIOS CSC", "Filial"], "RA": ["RUFO ARREMATE", "ACESSÓRIOS CSC", "Filial"], "RAD": ["RUFO ARREMATE DOMUS", "ACESSÓRIOS CSC", "Filial"], "RCD": ["RUFO CADEIRINHA", "ACESSÓRIOS CSC", "Filial"], "CT": ["RUFO CARTOLA", "ACESSÓRIOS CSC", "Filial"], "RCH": ["RUFO CHAPEU", "ACESSÓRIOS CSC", "Filial"], "RCHA": ["RUFO CHAPEU A", "ACESSÓRIOS CSC", "Filial"], "RCHB": ["RUFO CHAPEU B", "ACESSÓRIOS CSC", "Filial"], "RCC": ["RUFO CUMEEIRA DE CANTO", "ACESSÓRIOS CSC", "Filial"], "RCS": ["RUFO CUMMEIRA TELHA SANDUICHE", "ACESSÓRIOS CSC", "Filial"], "RCZ": ["RUFO CUMMEIRA ZIPADA", "ACESSÓRIOS CSC", "Filial"], "RC": ["RUFO DE CANTO", "ACESSÓRIOS CSC", "Filial"], "RPA": ["RUFO DE PAREDE", "ACESSÓRIOS CSC", "Filial"], "RP": ["RUFO PINGADEIRA", "ACESSÓRIOS CSC", "Filial"], "RPB": ["RUFO PINGADEIRA B", "ACESSÓRIOS CSC", "Filial"], "RPZ": ["RUFO PONTA ZIPADA", "ACESSÓRIOS CSC", "Filial"], "RPZA": ["RUFO PONTA ZIPADA A", "ACESSÓRIOS CSC", "Filial"], "RPZB": ["RUFO PONTA ZIPADA B", "ACESSÓRIOS CSC", "Filial"], "RS": ["RUFO SUPERIOR", "ACESSÓRIOS CSC", "Filial"], "SELADOR": ["SELADOR", "Verificar", "S/ Prod."], "S": ["SPLICE", "ACESSÓRIOS", "Matriz"], "SC": ["SUPORTE DE CALHA", "ACESSÓRIOS", "Matriz + Filial"], "SCP": ["SUPORTE DE CALHA PARA PAREDE", "ACESSÓRIOS CSC", "Filial"], "SPL": ["SUPORTE DE LINHA DE VIDA", "LINHA DE VIDA", "Filial"], "SMF": ["SUPORTE DE MÃO FRANCESA", "VIGA/PILARES/SOLDADOS", "Matriz"], "SD": ["SUPORTE ESTICADOR DIAGONAL", "ACESSÓRIOS", "Matriz + Filial"], "SE": ["SUPORTE ESTICADOR TIPO 1 E 2", "ACESSÓRIOS", "Matriz + Filial"], "SUPORTE": ["SUPORTE GABARITO", "Verificar", "S/ Prod."], "SP": ["SUPORTES CONSOLES", "ACESSÓRIOS SOLDADOS", "Matriz + Filial"], "TL": ["TALA", "ACESSÓRIOS", "Matriz"], "TU": ["TALA DE UNIAO", "ACESSÓRIOS", "Matriz"], "TUV": ["TALA DE UNIÃO V", "ACESSÓRIOS", "Matriz"], "TUS": ["TALA UNIÃO SOLDADA", "ACESSÓRIOS SOLDADOS", "Matriz"], "TC": ["TAMPA DE CALHA", "ACESSÓRIOS CSC", "Filial"], "TD": ["TAMPA DOMUS", "ACESSÓRIOS CSC", "Filial"], "TLG": ["TELHA ONDULADA TP18", "TELHAS", "Filial"], "TLP": ["TELHA POLICARBONATO", "Verificar", "S/ Prod."], "TLE": ["TELHA TRAPEZOIDAL TP100", "TELHAS", "Filial"], "TLB": ["TELHA TRAPEZOIDAL TP35", "TELHAS", "Filial"], "TLA": ["TELHA TRAPEZOIDAL TP40", "TELHAS", "Filial"], "TLF": ["TELHA ZIPADA", "BOBINA TELHA ZIPADA", "Filial"], "T": ["TERÇA COBERTA", "TERÇA/CARTOLAS", "Matriz + Filial"], "TZ": ["TERÇA COBERTA Z", "TERÇA Z", "Filial"], "TF": ["TERÇA DE FORRO", "TERÇA/CARTOLAS", "Matriz + Filial"], "TV": ["TERÇA DE VEDAMENTO", "TERÇA/CARTOLAS", "Matriz + Filial"], "TT": ["TERÇA TRELIÇADA", "TESOURA", "Matriz"], "TVZ": ["TERÇA VEDAMENTO Z", "TERÇA Z", "Filial"], "TVZA": ["TERÇA Z A", "TERÇA Z", "Filial"], "TS": ["TESOURAS", "TESOURA", "Matriz"], "TIRA": ["TIRA METÁLICA", "ACESSÓRIOS", "Filial"], "TR": ["TIRANTE RÍGIDO", "ACESSÓRIOS SOLDADOS", "Matriz"], "TI": ["TIRANTIS", "ACESSÓRIOS", "Filial"], "TRL": ["TRAVAMENTO DE LINHA DE VIDA", "LINHA DE VIDA", "Matriz + Filial"], "VEDA": ["VEDA ONDA", "Verificar", "S/ Prod."], "V": ["VIGA", "VIGA/PILARES/SOLDADOS", "Matriz"], "VTL": ["VIGA DE TRAVAMENTO DE LINHA DE VIDA", "LINHA DE VIDA", "Matriz + Filial"], "VM": ["VIGA MESTRA", "VIGA MESTRA", "Matriz"], "VF": ["VIGAS DE FECHAMENTO", "VIGA/PILARES/SOLDADOS", "Matriz"], "VT": ["VIGAS DE TRAVAMENTO", "VIGA/PILARES/SOLDADOS", "Matriz"], "BB": ["BERÇO BOBINA", "BERÇO DE BOBINA", "Matriz"], "CFA": ["CONSOLE DE FIXAÇÃO", "VIGA/PILARES/SOLDADOS", "Matriz"], "CFB": ["CONSOLE DE FIXAÇÃO", "VIGA/PILARES/SOLDADOS", "Matriz"], "CFC": ["CONSOLE DE FIXAÇÃO", "VIGA/PILARES/SOLDADOS", "Matriz"], "CFE": ["CONSOLE", "VIGA/PILARES/SOLDADOS", "Matriz"], "EVA": ["ESTICADOR", "ACESSÓRIOS", "Matriz + Filial"], "EVB": ["ESTICADOR VERTICAL", "ACESSÓRIOS", "Matriz + Filial"], "EVC": ["ESTICADOR VERTICAL", "ACESSÓRIOS", "Matriz + Filial"], "EVD": ["ESTICADOR VERTICAL", "ACESSÓRIOS", "Matriz + Filial"], "MFA": ["MÃO FRANCESA", "ACESSÓRIOS", "Matriz"], "PCF": ["PENDURAL", "ACESSÓRIOS", "Matriz + Filial"], "PMA": ["PATAMAR", "ESCADA", "Matriz"], "PMB": ["PATAMAR", "ESCADA", "Matriz"], "RD": ["REFORÇO DE DIAGONAL", "ACESSÓRIOS JOIST PRENSA", "Matriz + Filial"], "TA": ["TERÇA", "TERÇA Z", "Filial"], "TBI": ["TRAV. BANZO INFERIOR", "ACESSÓRIOS", "Matriz"], "TSA": ["TESOURA", "TESOURA", "Matriz"], "TUA": ["TALA DE UNIÃO", "ACESSÓRIOS", "Matriz"], "TVA": ["TERÇA VDAMENTO", "TERÇA/CARTOLAS", "Matriz + Filial"], "WF": ["CARTOLA DE VEDAMENTO", "TERÇA/CARTOLAS", "Matriz + Filial"], "XCA": ["COMPLEMENTO CONTRAVENTO", "ACESSÓRIOS BARRA", "Filial"], "TCA": ["TAMPA DA CALHA TC2A", "ACESSÓRIOS CSC", "Filial"], "TLV": ["TERÇA", "TERÇA Z", "Filial"], "PTA": ["PATAMAR", "ESCADA", "Matriz"], "A": ["APOIO", "VIGA/PILARES/SOLDADOS", "Matriz"], "AP": ["APOIO", "VIGA/PILARES/SOLDADOS", "Matriz"], "APC": ["APOIO DE CALHA", "ACESSÓRIOS", "Matriz"], "CAA": ["CANTONEIRA DE APOIO", "ACESSÓRIOS", "Matriz"], "CHU": ["CHUMBADOR", "ACESSÓRIOS", "Filial"], "DF": ["DIAGONAL FECHAMENTO", "ACESSÓRIOS", "Matriz"], "ECA": ["ESTRUTURA COMPLEMENTAR", "ACESSÓRIOS", "Matriz"], "ECB": ["ESTRUTURA COMPLEMENTAR", "ACESSÓRIOS", "Matriz"], "EF": ["ESTICADOR FECHAMENTO", "ACESSÓRIOS", "Matriz + Filial"], "EM": ["EMENDA", "ACESSÓRIOS", "Matriz"], "ESA": ["ESCADA", "ESCADA", "Matriz"], "EVE": ["ESTICADOR VEDAMENTO", "ACESSÓRIOS", "Matriz + Filial"], "EVF": ["ESTICADOR VEDAMENTO", "ACESSÓRIOS", "Matriz + Filial"], "GCE": ["GUARDA CORPO", "ESCADA", "Matriz"], "H": ["HORIZONTAL", "ACESSÓRIOS", "Filial"], "M": ["MARQUISE", "TESOURA", "Matriz"], "MA": ["MARQUISE", "TESOURA", "Matriz"], "MFE": ["MÃO FRANCESA ESCADA", "ESCADA", "Matriz"], "MFT": ["MÃO FRANCESA TRAVAMENTO", "ACESSÓRIOS", "Matriz"], "MSA": ["MISULA", "VIGA/PILARES/SOLDADOS", "Matriz"], "MSE": ["MISULA", "ESCADA", "Matriz"], "PA": ["J240X145X35X4.75", "VIGA/PILARES/SOLDADOS", "Matriz"], "PB": ["PÉ BOBINA", "ACESSÓRIOS", "Matriz"], "PCA": ["PENDURAL", "ACESSÓRIOS", "Matriz + Filial"], "PE": ["PILAR ESCADA", "ESCADA", "Matriz"], "PLA": ["PONTALETE", "VIGA/PILARES/SOLDADOS", "Matriz"], "PLB": ["PONTALETE", "VIGA/PILARES/SOLDADOS", "Matriz"], "PLF": ["PONTALETE", "VIGA/PILARES/SOLDADOS", "Matriz"], "PPA": ["PLATIBANDA", "TESOURA", "Matriz"], "PTB": ["PONTALETE", "VIGA/PILARES/SOLDADOS", "Matriz"], "PTE": ["PATAMAR", "ESCADA", "Matriz"], "RAL": ["RUFO", "ACESSÓRIOS CSC", "Filial"], "RB": ["REFORÇO", "ACESSÓRIOS", "Matriz"], "REF": ["REFORÇO", "ACESSÓRIOS", "Matriz"], "RPR": ["REFORÇO PONTE ROLANTE", "ACESSÓRIOS", "Matriz"], "RTD": ["RUFO", "ACESSÓRIOS CSC", "Filial"], "SCF": ["SCF1-4 LAM. 6.3", "VIGA/PILARES/SOLDADOS", "Matriz"], "SEA": ["SUPORTE ESTICADOR", "ACESSÓRIOS", "Matriz + Filial"], "SPA": ["SUPORTE", "VIGA/PILARES/SOLDADOS", "Matriz"], "SPC": ["SUPORTE PENDURAL DE CALHA", "ACESSÓRIOS", "Matriz + Filial"], "SPF": ["SUPORTE", "ACESSÓRIOS", "Matriz"], "STH": ["L85X85X8.00", "ACESSÓRIOS", "Filial"], "STI": ["L100X70X8.00 - 70", "ACESSÓRIOS", "Filial"], "TFA": ["TERÇA", "TERÇA/CARTOLAS", "Matriz + Filial"], "TH": ["TRAVESSA HORIZONTAL", "PERFIL L JOIST", "Filial"], "TRV": ["TRAVAMENTO", "TESOURA", "Matriz"], "TSD": ["TESOURA DOCA", "TESOURA", "Matriz"], "TSE": ["U132X70X8.00 - 5745.3", "TESOURA", "Matriz"], "TVB": ["TRAVAMENTO BRISE", "VIGA/PILARES/SOLDADOS", "Matriz"], "TVD": ["TERÇA VEDAMENTO DOCA", "TERÇA Z", "Filial"], "VA": ["VIGA MARQUISE", "VIGA/PILARES/SOLDADOS", "Matriz"], "VB": ["VIGA APOIO BRISE", "VIGA/PILARES/SOLDADOS", "Matriz"], "VC": ["TESOURA", "TESOURA", "Matriz"], "VD": ["TESOURA", "TESOURA", "Matriz"], "VE": ["VIGA ESCADA", "ESCADA", "Matriz"], "VMA": ["VIGA MESTRA", "VIGA MESTRA", "Matriz"], "VMB": ["VIGA MESTRA", "VIGA MESTRA", "Matriz"], "VMC": ["VIGA MESTRA", "VIGA MESTRA", "Matriz"], "VMD": ["VIGA MESTRA", "VIGA MESTRA", "Matriz"], "VQ": ["SEÇÃO TRELIÇA FECHAMENTO", "TESOURA", "Matriz"], "VRA": ["VIGA ROLAMENTO", "VIGA/PILARES/SOLDADOS", "Matriz"], "VTA": ["VIGA TRAVAMENTO", "VIGA/PILARES/SOLDADOS", "Matriz"], "WA": ["CARTOLA", "TERÇA/CARTOLAS", "Matriz + Filial"], "XCB": ["COMPLEMENTO CONTRAVENTO", "ACESSÓRIOS BARRA", "Filial"], "XCC": ["COMPLEMENTO CONTRAVENTO", "ACESSÓRIOS BARRA", "Filial"], "XVC": ["CONTRAVENTO", "ACESSÓRIOS BARRA", "Filial"], "RCL": ["RUFO CUMEEIRA LISA", "ACESSÓRIOS CSC", "Filial"], "CAR": ["CARRINHO", "ACESSÓRIOS", "Matriz"], "CAC": ["CAÇAMBA", "ACESSÓRIOS", "Matriz"], "BAS": ["BASE", "ACESSÓRIOS", "Matriz"], "SX": ["SUPORTE DE CONTRAVENTO", "ACESSÓRIOS SOLDADOS", "Matriz"], "SEZ": ["SUPORTE DE ESTICADOR ZAR", "ACESSÓRIOS", "Matriz + Filial"], "CTZ": ["RUFO CARTOLA", "ACESSÓRIOS CSC", "Filial"], "SQ": ["SUPORTE QUADRO", "ACESSÓRIOS CSC", "Filial"], "POS": ["POSIÇÃO PARA VIGAS/PILARES", "VIGA/PILARES/SOLDADOS", "Matriz"], "RCA": ["RUFO CANTONEIRA", "ACESSÓRIOS CSC", "Filial"], "VNFE": ["VENEZIANA FIXA ESPECIAL", "VENEZIANA CSC", "Filial"], "PIV": ["PINGADEIRA INFERIOR DE VENEZIANA", "VENEZIANA CSC", "Filial"], "CSV": ["CANTONEIRA SUPERIOR DE VENEZIANA", "ACESSÓRIOS", "Matriz + Filial"], "AUV": ["ARREMATE DE UNIÃO DAS VENEZIANAS", "ACESSóRIOS CSC", "Filial"], "de Serviços CUM": ["NÃO USAR 31", "Verificar", "S/ Prod."], "ALV": ["ALETA DE VENEZIANA", "VENEZIANA CSC", "Filial"], "MLV": ["MONTANTE LATERAL DE VENEZIANA", "VENEZIANA CSC", "Filial"], "MSIV": ["MONTANTE SUPERIOR E INFERIOR DE VENEZIANA", "VENEZIANA CSC", "Filial"], "ALEV": ["ARREMATE LATERAL ESQUERDO DE VENEZIANA", "VENEZIANA CSC", "Filial"], "CIV": ["CANTONEIRA INFERIOR VENEZIANA", "ACESSÓRIOS", "Matriz + Filial"], "VNF": ["VENEZIANA FIXA", "VENEZIANA CSC", "Filial"], "ETS": ["ESTRUTURA SOLDADA", "ACESSÓRIOS SOLDADOS", "Matriz + Filial"], "PLT": ["PILAR TRELIÇADO", "VIGA/PILARES/SOLDADOS", "Matriz"], "VPCH": ["VENDA DE CHAPA", "ACESSÓRIOS", "Matriz"], "VPC": ["VENDA DE PERFIL C", "TERÇA/CARTOLAS", "Matriz"], "VPW": ["VENDA DE PERFIL CARTOLA", "TERÇA/CARTOLAS", "Matriz"], "VPL": ["VENDA DE PERFIL L", "ACESSÓRIOS", "Matriz"], "VPU": ["VENDA DE PERFIL U", "ACESSÓRIOS", "Matriz"], "VPZ": ["VENDA DE PERFIL Z", "TERÇA Z", "Matriz"], "VPBR": ["VENDA DE BARRA REDONDA", "ACESSÓRIOS BARRA", "Filial"], "RAP": ["RUFO ACABAMENTO PAINEL", "ACESSÓRIOS CSC", "Filial"], "PDG": ["PERFIL DOBRADO GENERICO", "ACESSÓRIOS", "Matriz + Filial"], "PPG": ["PERFIL PERFILADO GENERICO", "ACESSÓRIOS", "Filial"], "VL": ["VIGA LAMINADA", "VIGA/PILARES/SOLDADOS", "Matriz + Filial"], "PLG": ["PERFIL LAMINADO GENERICO", "VIGA/PILARES/SOLDADOS", "Matriz + Filial"], "BRS": ["BARRA REDONDA SOLDADA", "ACESSÓRIOS BARRA", "Filial"], "CHS": ["CHAPA SOLDADA", "ACESSÓRIOS SOLDADOS", "Matriz + Filial"], "PDS": ["PERFIL DOBRADO SOLDADO", "ACESSÓRIOS SOLDADOS", "Matriz + Filial"], "ED": ["ESTICADOR DOBRADO", "ACESSÓRIOS", "Filial"], "PLX": ["PONTALETE CAIXA", "VIGA/PILARES/SOLDADOS", "Matriz + Filial"], "CK": ["CHUMBADOR INSERTS", "INSERTS", "Matriz + Filial"], "GK": ["GABARITO CHUMBADORES", "INSERTS", "Matriz + Filial"], "TZS": ["TERÇA Z SOLDADA", "TERÇA Z", "Filial"], "CPA": ["CALHA TIPO A", "ACESSÓRIOS CSC", "Filial"], "CPB": ["CALHA TIPO B", "ACESSÓRIOS CSC", "Filial"], "CPC": ["CALHA TIPO C", "ACESSÓRIOS CSC", "Filial"], "CPD": ["CALHA TIPO D", "ACESSÓRIOS CSC", "Filial"], "CPE": ["CALHA TIPO E", "ACESSÓRIOS CSC", "Filial"], "CPF": ["CALHA TIPO F", "ACESSÓRIOS CSC", "Filial"], "TCPA": ["TAMPA DE CALHA TIPO A", "ACESSÓRIOS CSC", "Filial"], "TCPB": ["TAMPA DE CALHA TIPO B", "ACESSÓRIOS CSC", "Filial"], "TCPC": ["TAMPA DE CALHA TIPO C", "ACESSÓRIOS CSC", "Filial"], "TCPD": ["TAMPA DE CALHA TIPO D", "ACESSÓRIOS CSC", "Filial"], "TCPE": ["TAMPA DE CALHA TIPO E", "ACESSÓRIOS CSC", "Filial"], "TCPF": ["TAMPA DE CALHA TIPO F", "ACESSÓRIOS CSC", "Filial"], "RSA": ["RUFO SUPERIOR TIPO A", "ACESSÓRIOS CSC", "Filial"], "VOZ": ["VEDA ONDA ZIPADO", "ACESSÓRIOS CSC", "Filial"], "VOZA": ["VEDA ONDA ZIPADO ALTO", "ACESSÓRIOS CSC", "Filial"], "PDLA": ["PERFIL DE DOMUS TP40", "ACESSÓRIOS CSC", "Filial"], "PDLB": ["PERFIL DE DOMUS TP100", "ACESSÓRIOS CSC", "Filial"], "PDSA": ["PERFIL DE DOMUS TELHA SANDUÍCHE", "ACESSÓRIOS CSC", "Filial"], "PDZ": ["PERFIL DE DOMUS ZIPADA", "ACESSÓRIOS CSC", "Filial"], "PDZLA": ["PERFIL DE DOMUS ZIPADA + TP40", "ACESSÓRIOS CSC", "Filial"], "REDA": ["RUFO ESPAÇADOR DE DOMUS TIPO A", "ACESSÓRIOS CSC", "Filial"], "REDB": ["RUFO ESPAÇADOR DE DOMUS TIPO B", "ACESSÓRIOS CSC", "Filial"], "VCPA": ["VENDA DE CALHA TIPO A", "ACESSÓRIOS CSC", "Filial"], "VCPB": ["VENDA DE CALHA TIPO B", "ACESSÓRIOS CSC", "Filial"], "VCPC": ["VENDA DE CALHA TIPO C", "ACESSÓRIOS CSC", "Filial"], "VCPD": ["VENDA DE CALHA TIPO D", "ACESSÓRIOS CSC", "Filial"], "VCPE": ["VENDA DE CALHA TIPO E", "ACESSÓRIOS CSC", "Filial"], "VCPF": ["VENDA DE CALHA TIPO F", "ACESSÓRIOS CSC", "Filial"], "VTCPA": ["VENDA DE TAMPA DE CALHA TIPO A", "ACESSÓRIOS CSC", "Filial"], "VTCPB": ["VENDA DE TAMPA DE CALHA TIPO B", "ACESSÓRIOS CSC", "Filial"], "VTCPC": ["VENDA DE TAMPA DE CALHA TIPO C", "ACESSÓRIOS CSC", "Filial"], "VTCPD": ["VENDA DE TAMPA DE CALHA TIPO D", "ACESSÓRIOS CSC", "Filial"], "VTCPE": ["VENDA DE TAMPA DE CALHA TIPO E", "ACESSÓRIOS CSC", "Filial"], "VTCPF": ["VENDA DE TAMPA DE CALHA TIPO F", "ACESSÓRIOS CSC", "Filial"], "VRSA": ["VENDA DE RUFO SUPERIOR TIPO A", "ACESSÓRIOS CSC", "Filial"], "VVOZ": ["VENDA DE VEDA ONDA ZIPADO", "ACESSÓRIOS CSC", "Filial"], "VVOZA": ["VENDA DE VEDA ONDA ZIPADO ALTO", "ACESSÓRIOS CSC", "Filial"], "VPDLA": ["VENDA DE PERFIL DE DOMUS TP40", "ACESSÓRIOS CSC", "Filial"], "VPDLB": ["VENDA DE PERFIL DE DOMUS TP100", "ACESSÓRIOS CSC", "Filial"], "VPDSA": ["VENDA DE PERFIL DE DOMUS TELHA SANDUÍCHE", "ACESSÓRIOS CSC", "Filial"], "VPDZ": ["VENDA DE PERFIL DE DOMUS ZIPADA", "ACESSÓRIOS CSC", "Filial"], "VPDZLA": ["VENDA DE PERFIL DE DOMUS ZIPADA TP40", "ACESSÓRIOS CSC", "Filial"], "VREDA": ["VENDA DE RUFO ESPAÇADOR DE DOMUS TIPO A", "ACESSÓRIOS CSC", "Filial"], "VREDB": ["VENDA DE RUFO ESPAÇADOR DE DOMUS TIPO B", "ACESSÓRIOS CSC", "Filial"], "RCPI": ["RUFO DE CANTO DE PAINEL INTERNO", "ACESSÓRIOS CSC", "Filial"], "RCTA": ["RUFO CANTONEIRA TIPO A", "ACESSÓRIOS CSC", "Filial"], "VRCPI": ["VENDA DE RUFO DE CANTO DE PAINEL INTERNO", "ACESSÓRIOS CSC", "Filial"], "VRCTA": ["VENDA DE RUFO CANTONEIRA TIPO A", "ACESSÓRIOS CSC", "Filial"], "CX": ["PERFIL CAIXA", "VIGA/PILARES/SOLDADOS", "Matriz + Filial"], "PLL": ["PERFIL LAMINADO", "VIGA/PILARES/SOLDADOS", "Matriz + Filial"], "PSG": ["PERFIL SOLDADO GENERICO", "VIGA/PILARES/SOLDADOS", "Matriz + Filial"], "TDS": ["TERÇA DOBRADA SOLDADA", "ACESSÓRIOS SOLDADOS", "Matriz + Filial"], "VCX": ["VIGA CAIXA", "VIGA/PILARES/SOLDADOS", "Matriz + Filial"], "CE": ["CALHA ESPECIAL", "ACESSÓRIOS CSC", "Filial"], "RCE": ["RUFO DE CANTO EXTERNO", "ACESSÓRIOS CSC", "Filial"], "MFL": ["MÃO FRANCESA LAMINADA", "ACESSÓRIOS SOLDADOS", "Matriz + Filial"], "RCDS": ["RUFO CADEIRINHA - TELHA SANDUÍCHE", "ACESSÓRIOS CSC", "Filial"], "RCDZ": ["RUFO CADEIRINHA DE TELHA ZIPADA", "ACESSÓRIOS CSC", "Filial"], "PTR": ["PILAR TRELIÇADO", "VIGA/PILARES/SOLDADOS", "Matriz + Filial"], "RAPA": ["RUFO DE ACABAMENTO DE PAINEL - TIPO A", "ACESSÓRIOS CSC", "Filial"], "RCP": ["RUFO CANTO DE PAINEL", "ACESSÓRIOS CSC", "Filial"], "CRLE": ["CONTRARUFO TP100", "ACESSÓRIOS CSC", "Filial"], "PLS": ["PONTALETE SOLDADO I", "VIGA/PILARES/SOLDADOS", "Matriz + Filial"], "RCI": ["RUFO DE CANTO INTERNO", "ACESSÓRIOS CSC", "Filial"], "MFPA": ["MÃO FRANCESA PERFILADA (L52x52; D=100mm)", "ACESSÓRIOS", "Matriz + Filial"], "EA": ["ESTICADOR RÍGIDO PERFILADO (L52x52; D=100mm)", "ACESSÓRIOS", "Matriz + Filial"], "PPGA": ["PERFIL PERFILADO (L52x52; D=100mm)", "ACESSÓRIOS", "Matriz + Filial"], "MFPSA": ["MÃO FRANCESA PERFILADA SOLDADA (L52x52; D=100mm)", "ACESSÓRIOS SOLDADOS", "Matriz + Filial"], "PPSA": ["PERFIL PERFILADO SOLDADO (L52x52; D=100mm)", "ACESSÓRIOS SOLDADOS", "Matriz + Filial"], "MFPB": ["MÃO FRANCESA PERFILADA (U60x34; D=100mm)", "ACESSÓRIOS", "Matriz + Filial"], "EB": ["ESTICADOR RÍGIDO PERFILADO (U60x34; D=100mm)", "ACESSÓRIOS", "Matriz + Filial"], "PPGB": ["PERFIL PERFILADO (U60x34; D=100mm)", "ACESSÓRIOS", "Matriz + Filial"], "MFPSB": ["MÃO FRANCESA PERFILADA SOLDADA (U60x34; D=100mm)", "ACESSÓRIOS SOLDADOS", "Matriz + Filial"], "PPSB": ["PERFIL PERFILADO SOLDADO (U60x34; D=100mm)", "ACESSÓRIOS SOLDADOS", "Matriz + Filial"], "MFPC": ["MÃO FRANCESA PERFILADA (L62x62; D=120mm)", "ACESSÓRIOS", "Matriz + Filial"], "EC": ["ESTICADOR RÍGIDO PERFILADO (L62x62; D=120mm)", "ACESSÓRIOS", "Matriz + Filial"], "PPGC": ["PERFIL PERFILADO (L62x62; D=120mm)", "ACESSÓRIOS", "Matriz + Filial"], "MFPSC": ["MÃO FRANCESA PERFILADA SOLDADA (L62x62; D=120mm)", "ACESSÓRIOS SOLDADOS", "Matriz + Filial"], "PPSC": ["PERFIL PERFILADO SOLDADO (L62x62; D=120mm)", "ACESSÓRIOS SOLDADOS", "Matriz + Filial"], "MFPE": ["MÃO FRANCESA PERFILADA (U70x54; D=120mm)", "ACESSÓRIOS", "Matriz + Filial"], "EE": ["ESTICADOR RÍGIDO PERFILADO (U70x54; D=120mm)", "ACESSÓRIOS", "Matriz + Filial"], "PPGE": ["PERFIL PERFILADO (U70x54; D=120mm)", "ACESSÓRIOS", "Matriz + Filial"], "MFPSE": ["MÃO FRANCESA PERFILADA SOLDADA (U70x54; D=120mm)", "ACESSÓRIOS SOLDADOS", "Matriz + Filial"], "PPSE": ["PERFIL PERFILADO SOLDADO (U70x54; D=120mm)", "ACESSÓRIOS SOLDADOS", "Matriz + Filial"], "CRZ": ["CONTRARUFO ZIPADA", "ACESSÓRIOS CSC", "Filial"], "VNFA": ["VENEZIANA FIXA TIPO A", "ACESSÓRIOS CSC", "Filial"], "VNFB": ["VENEZIANA FIXA TIPO B (TELA ANTI-PÁSSARO)", "ACESSÓRIOS CSC", "Filial"], "VNFC": ["VENEZIANA FIXA TIPO C (TELA ANTI-INSETO)", "ACESSÓRIOS CSC", "Filial"], "CTP": ["CANTONEIRA TELA ANTI-PÁSSARO", "ACESSÓRIOS CSC", "Filial"], "GLS": ["GAIOLA SOLDAD", "ACESSÓRIOS SOLDADOS", "Matriz + Filial"], "MTLA": ["MONTANTE DE LINHA DE VIDA TIPO A", "LINHA DE VIDA", "Matriz + Filial"], "TRLA": ["TRAVAMENTO DE LINHA DE VIDA", "LINHA DE VIDA", "Matriz + Filial"], "VTLA": ["VIGA DE TRAVAMENTO DE LINHA DE VIDA", "LINHA DE VIDA", "Matriz + Filial"], "SPLA": ["SUPORTE DE LINHA DE VIDA TIPO A", "LINHA DE VIDA", "Filial"], "SPLB": ["SUPORTE DE LINHA DE VIDA TIPO B", "LINHA DE VIDA", "Filial"], "PSRA": ["PASSANTE RETO TIPO A", "LINHA DE VIDA", "Matriz + Filial"], "PSCA": ["PASSANTE CURVO TIPO A", "LINHA DE VIDA", "Matriz + Filial"], "MFP": ["MÃO FRANCESA PERFILADA", "ACESSÓRIOS", "Matriz + Filial"], "GTZP": ["GANCHEIRA TERÇA Z PEQUENA", "ACESSÓRIOS", "Matriz"], "GTZM": ["GANCHEIRA TERÇA Z MÉDIA", "ACESSÓRIOS", "Matriz"], "GTZG": ["GANCHEIRA TERÇA Z GRANDE", "ACESSÓRIOS", "Matriz"], "PPS": ["PERFIL PERFILADO SOLDADO", "ACESSÓRIOS", "Matriz + Filial"], "REQ": ["REQUADRO CSC", "ACESSÓRIOS CSC", "Filial"], "CRLA": ["CONTRARUFO TP40", "ACESSÓRIOS CSC", "Filial"], "MFX": ["MAO FRANCESA CAIXA", "ACESSÓRIOS", "Matriz + Filial"], "CN": ["CHAPA DE NÓ", "ACESSÓRIOS JOIST PRENSA", "Matriz + Filial"], "RN": ["REFORÇO DE NÓ", "ACESSÓRIOS JOIST PRENSA", "Matriz + Filial"], "NM": ["NÓ MÓVEL", "ACESSÓRIOS JOIST PRENSA", "Matriz + Filial"], "CL": ["CHAPA DE LIGAÇÃO", "ACESSÓRIOS JOIST PRENSA", "Matriz + Filial"], "AJ": ["APOIO JOIST", "ACESSÓRIOS JOIST PRENSA", "Matriz + Filial"], "TDI": ["TRAVESSA DIAGONAL INCLINADA", "PERFIL L JOIST", "Filial"], "CD": ["CONTRA DIAGONAL", "PERFIL L JOIST", "Filial"], "DP": ["DIAGONAL PADRÃO", "PERFIL U JOIST", "Filial"], "BJ": ["BANZO JOIST", "BANZO JOIST", "Filial"], "BJA": ["BANZO JOIST A", "BANZO JOIST", "Filial"], "BJB": ["BANZO JOIST B", "BANZO JOIST", "Filial"], "BJC": ["BANZO JOIST C", "BANZO JOIST", "Filial"], "BJD": ["BANZO JOIST D", "BANZO JOIST", "Filial"], "BJE": ["BANZO JOIST E", "BANZO JOIST", "Filial"], "BJF": ["BANZO JOIST F", "BANZO JOIST", "Filial"], "ALDV": ["ARREMATE LATERAL DIREITO DE VENEZIANA", "ACESSÓRIOS CSC", "Filial"], "AVV": ["ARREMATE DE VEDAMENTO DA VENEZIANA", "ACESSÓRIOS CSC", "Filial"], "MFDS": ["MÃO FRANCESA SOLDADA", "ACESSÓRIOS SOLDADOS", "Matriz + Filial"], "MFS": ["MÃO FRANCESA SOLDADA I", "ACESSÓRIOS SOLDADOS", "Matriz + Filial"], "PSV": ["PINGADEIRA SUPERIOR DE VENEZIANA", "ACESSÓRIOS CSC", "Filial"], "NMS": ["NÓ MÓVEL SOLDADO", "ACESSÓRIOS JOIST", "Matriz + Filial"], "BJG": ["BANZO JOIST G", "BANZO JOIST", "Filial"], "BJH": ["BANZO JOIST H", "BANZO JOIST", "Filial"], "BJI": ["BANZO JOIST I", "BANZO JOIST", "Filial"], "BJJ": ["BANZO JOIST J", "BANZO JOIST", "Filial"], "BJK": ["BANZO JOIST K", "BANZO JOIST", "Filial"], "BJL": ["BANZO JOIST L", "BANZO JOIST", "Filial"], "BJM": ["BANZO JOIST M", "BANZO JOIST", "Filial"], "BJN": ["BANZO JOIST N", "BANZO JOIST", "Filial"], "BJO": ["BANZO JOIST O", "BANZO JOIST", "Filial"], "BJP": ["BANZO JOIST P", "BANZO JOIST", "Filial"], "MTXAR": ["ARRUELAS MTX", "ACESSÓRIOS", "Matriz + Filial"], "MTXAT": ["RUFO PADRÃO - ARREMATE DE TYVEK MTX", "ACESSÓRIOS CSC", "Filial"], "MTXBA": ["BANZO (Esclusivo para estrutura parafusada) MTX", "ACESSÓRIOS", "Matriz + Filial"], "MTXBC": ["BARRA ROSCADA PARA CALHA MTX", "ACESSÓRIOS BARRA", "Matriz + Filial"], "MTXBE": ["BANZO DE ESCADA MTX", "ESCADA", "Matriz + Filial"], "MTXBOB": ["BOBINA ESLITADA MTX", "BOBINA TELHA ZIPADA", "Filial"], "MTXBR": ["BARRAS ROSCADAS MTX", "ACESSÓRIOS BARRA", "Matriz + Filial"], "MTXC": ["CALHA  MTX", "ACESSÓRIOS CSC", "Filial"], "MTXCB": ["CANTONEIRA DE BORDA MTX", "ACESSÓRIOS", "Matriz + Filial"], "MTXCE": ["CABEÇA DE ESTICADOR MTX", "ACESSÓRIOS", "Matriz + Filial"], "MTXCHP": ["CHAPA PISO MTX", "ESCADA", "Matriz + Filial"], "MTXCL": ["CANTONEIRA DE LIGAÇÃO MTX", "ACESSÓRIOS", "Matriz + Filial"], "MTXCMA": ["CUMEEIRA TRAPEZOIDAL P/TP40 MTX", "TELHAS", "Filial"], "MTXCME": ["CUMEEIRA TRAPEZOIDAL P/TP100 MTX", "TELHAS", "Filial"], "MTXCO": ["COPINHO PARA TERÇA100,127,150 e 200mm MTX", "ACESSÓRIOS SOLDADOS", "Matriz + Filial"], "MTXCR": ["CORRIMÃO MTX", "ESCADA", "Matriz + Filial"], "MTXCUM": ["CUMEEIRA MTX", "ACESSÓRIOS CSC", "Filial"], "MTXD": ["ESTICADOR DIAGONAL MTX", "ACESSÓRIOS", "Matriz + Filial"], "MTXDE": ["DEGRAU DE ESCADA MTX", "ESCADA", "Matriz + Filial"], "MTXDG": ["DIAGONAL DE VIGA MESTRA(Exclusivo p/ estr. paraf.) MTX", "ACESSÓRIOS", "Matriz + Filial"], "MTXDT": ["DIAGONAL DE TESOURA(Exclusivo p/ estr. parafusada) MTX", "ACESSÓRIOS", "Matriz + Filial"], "MTXDV": ["ESTICADOR DIAGONAL VEDAMENTO MTX", "ACESSÓRIOS", "Matriz + Filial"], "MTXE": ["ESTICADOR DE COBERTA MTX", "ACESSÓRIOS", "Matriz + Filial"], "MTXEC": ["ESTICADOR DE CUMEEIRA MTX", "ACESSÓRIOS", "Matriz + Filial"], "MTXER": ["ESTICADOR DE REGULAGEM MTX", "ACESSÓRIOS", "Matriz + Filial"], "MTXESC": ["ESCADA MTX", "ESCADA", "Matriz + Filial"], "MTXEV": ["ESTICADOR DE VEDAMENTO MTX", "ACESSÓRIOS", "Matriz + Filial"], "MTXFM": ["RUFO PADRÃO - FITA METÁLICA MTX", "ACESSÓRIOS CSC", "Filial"], "MTXGC": ["GUARDA CORPO MTX", "ESCADA", "Matriz + Filial"], "MTXGP": ["GRADE PISO MTX", "ESCADA", "Matriz + Filial"], "MTXK": ["INSERTS MTX", "INSERTS", "Matriz + Filial"], "MTXLV": ["LUVA PARA TIRANTE MTX", "ACESSÓRIOS SOLDADOS", "Matriz + Filial"], "MTXMF": ["MÃO FRNACESA MTX", "ACESSÓRIOS", "Matriz + Filial"], "MTXMS": ["MÍSULAS (TESOURA & VM) MTX", "ACESSÓRIOS SOLDADOS", "Matriz + Filial"], "MTXMT": ["MONTANTE DE TESOURAS(Exclusivo p/ estr. parafusda) MTX", "ACESSÓRIOS", "Matriz + Filial"], "MTXMV": ["MONTANTE DE VIGA MESTRA(Exclusivo p/ estr. paraf.) MTX", "ACESSÓRIOS", "Matriz + Filial"], "MTXP": ["PILARES E COLUNAS MTX", "VIGA/PILARES/SOLDADOS", "Matriz + Filial"], "MTXPC": ["PENDURAL PADRÃO DE CALHA EM TERÇA MTX", "ACESSÓRIOS", "Matriz + Filial"], "MTXPC2": ["PENSURAL PADRÃO DE CALHA EM ALVENARIA MTX", "ACESSÓRIOS", "Matriz + Filial"], "MTXPD": ["RUFO PADRÃO - PERFIL DE DÔMUS MTX", "ACESSÓRIOS CSC", "Filial"], "MTXPE": ["PENDURAIS DE FORRO MTX", "ACESSÓRIOS", "Matriz + Filial"], "MTXPI": ["PINO (Passante) MTX", "ACESSÓRIOS BARRA", "Matriz + Filial"], "MTXPM": ["PATAMAR DE ESCADA MTX", "ESCADA", "Matriz + Filial"], "MTXPT": ["PONTALETES (COBERTA) MTX", "VIGA/PILARES/SOLDADOS", "Matriz + Filial"], "MTXRAP": ["RUFO PADRÃO - ARREMATE DE PAREDE MTX", "ACESSÓRIOS CSC", "Filial"], "MTXRCA": ["RUFO PADRÃO - CANTONEIRA DE ARREMATE MTX", "ACESSÓRIOS CSC", "Filial"], "MTXRCH": ["RUFO CHAPÉU MTX", "ACESSÓRIOS CSC", "Filial"], "MTXRE": ["RUFO PADRÃO - CADEIRINHA MTX", "ACESSÓRIOS CSC", "Filial"], "MTXRF": ["RUFO DE ARREMATE MTX", "ACESSÓRIOS CSC", "Filial"], "MTXRP": ["RUFO PINGADEIRA MTX", "ACESSÓRIOS CSC", "Filial"], "MTXRPZ": ["RUFO PADRÃO - PINGADEIRA PARA ZIPADA MTX", "ACESSÓRIOS CSC", "Filial"], "MTXSC": ["SUPORTE CALHA MTX", "ACESSÓRIOS", "Matriz + Filial"], "MTXSD": ["SUPORTE ESTICADOR DIAGONAL MTX", "ACESSÓRIOS", "Matriz + Filial"], "MTXSE": ["SUPORTE ESTICADOR MTX", "ACESSÓRIOS", "Matriz + Filial"], "MTXSTP": ["RUFO PADRÃO - CLIP PARA TP100 MTX", "ACESSÓRIOS CSC", "Filial"], "MTXT": ["TERÇA COBERTA MTX", "TERÇA/CARTOLAS", "Matriz + Filial"], "MTXTC": ["TAMPA CALHA MTX", "ACESSÓRIOS CSC", "Filial"], "MTXTF": ["TERÇAS DO FORRO MTX", "TERÇA/CARTOLAS", "Matriz + Filial"], "MTXTI": ["TIRANTES MTX", "ACESSÓRIOS SOLDADOS", "Matriz + Filial"], "MTXTLA": ["TELHA TRAPEZOIDAL TP40 MTX", "TELHAS", "Filial"], "MTXTLB": ["TELHA TRAPEZOIDAL TP35 MTX", "TELHAS", "Filial"], "MTXTLE": ["TELHA TRAPEZOIDAL TP100 MTX", "TELHAS", "Filial"], "MTXTLF": ["TELHA ZIPADA MTX", "TELHAS", "Filial"], "MTXTLG": ["TELHA ONDULADA TP18 MTX", "TELHAS", "Filial"], "MTXTLH": ["TELHAS EM GERAL MTX", "TELHAS", "Filial"], "MTXTS": ["TESOURAS MTX", "TESOURA", "Matriz + Filial"], "MTXTU": ["TALA DE UNIÃO MTX", "ACESSÓRIOS", "Matriz + Filial"], "MTXTV": ["TERÇAS DE VEDAMENTO (INTERNO E EXTERNO) MTX", "TERÇA/CARTOLAS", "Matriz + Filial"], "MTXV": ["VIGAS MTX", "VIGA/PILARES/SOLDADOS", "Matriz + Filial"], "MTXVF": ["VIGAS DE FACHADA DE VIDRO MTX", "VIGA/PILARES/SOLDADOS", "Matriz + Filial"], "MTXVM": ["VIGAS MESTRAS MTX", "VIGA MESTRA", "Matriz + Filial"], "MTXVT": ["VIGAS DE TRAVAMENTO MTX", "VIGA/PILARES/SOLDADOS", "Matriz + Filial"], "MTXW": ["CARTOLA TRAVAMENTO (Banzo inferior vigas) MTX", "ACESSÓRIOS", "Matriz + Filial"], "MTXX": ["CONTRAVENTOS COBERTURA (Comprimento =6.000mm) MTX", "ACESSÓRIOS BARRA", "Matriz + Filial"], "MTXX2": ["CONTRAVENTOS COBERTURA (Comprimento <6.000mm) MTX", "ACESSÓRIOS BARRA", "Matriz + Filial"], "MTXXC": ["COMPLEMENTO DE CONTRAVENTO MTX", "ACESSÓRIOS BARRA", "Matriz + Filial"], "MTXXV": ["CONTRAVENTO VERTICAL  MTX", "ACESSÓRIOS BARRA", "Matriz + Filial"], "MTXZPM": ["RUFO PADRÃO - CLIP PARA ZIPADA MTX", "ACESSÓRIOS CSC", "Filial"], "MTXCS": ["CONSOLE MTX", "ACESSÓRIOS", "Matriz + Filial"], "MTXSPL": ["SPLICE MTX", "ACESSÓRIOS", "Matriz + Filial"], "MTXCF": ["CONSOLE DE FIXAÇÃO MTX", "ACESSÓRIOS", "Matriz + Filial"], "MTXSP": ["SUPORTE MTX", "ACESSÓRIOS SOLDADOS", "Matriz + Filial"], "MTXPL": ["PENDURAL MTX", "ACESSÓRIOS SOLDADOS", "Matriz + Filial"], "MTXAP": ["APOIO MTX", "ACESSÓRIOS SOLDADOS", "Matriz + Filial"], "MTXXCV": ["COMPLEMENTO CONTRAVENTO VERTICAL MTX", "ACESSÓRIOS BARRA", "Filial"], "MTXTR": ["TRAVAMENTO MTX", "ACESSÓRIOS SOLDADOS", "Matriz + Filial"], "MTXAB": ["ABRAÇADEIRA MTX", "ACESSÓRIOS SOLDADOS", "Matriz + Filial"], "MTXPN": ["COMPLEMENTO CONTRAVENTO VERTICAL MTX", "ACESSÓRIOS BARRA", "Filial"], "MTXTP": ["TAMPA MTX", "ACESSÓRIOS", "Matriz + Filial"], "MTXCLE": ["CANTONEIRA DE LIGAÇÃO - TIPO E MTX", "ACESSÓRIOS", "Matriz + Filial"], "MTXCLA": ["CANTONEIRA DE LIGAÇÃO - TIPO A MTX", "ACESSÓRIOS", "Matriz + Filial"], "MTXPLE": ["PENDURAL - TIPO E MTX", "VIGA/PILARES/SOLDADOS", "Matriz + Filial"], "MTXPLA": ["PENDURAL - TIPO A MTX", "VIGA/PILARES/SOLDADOS", "Matriz + Filial"], "MTXAPE": ["APOIO - TIPO E MTX", "ACESSÓRIOS SOLDADOS", "Matriz + Filial"], "MTXPTA": ["PONTALETE - TIPO A MTX", "VIGA/PILARES/SOLDADOS", "Matriz + Filial"], "MTXPTE": ["PONTALETE - TIPO E MTX", "VIGA/PILARES/SOLDADOS", "Matriz + Filial"], "MTXPTB": ["PONTALETE - TIPO B MTX", "VIGA/PILARES/SOLDADOS", "Matriz + Filial"], "MTXTIE": ["TIRANTE - TIPO E MTX", "ACESSÓRIOS BARRA", "Matriz + Filial"], "MTXDVE": ["ESTICADOR DIAGONAL DE VEDAMENTO MTX", "ACESSÓRIOS BARRA", "Matriz + Filial"], "MTXXCE": ["COMPLEMENTO CONTRAVENTO MTX", "ACESSÓRIOS BARRA", "Matriz + Filial"], "MTXTE": ["TERÇA DE COBERTURA MTX", "TERÇA/CARTOLAS", "Matriz + Filial"], "MTXTVE": ["TERÇA DE VEDAMENTO MTX", "TERÇA/CARTOLAS", "Matriz + Filial"], "MTXEVE": ["ESTICADOR DE VEDAMENTO - TIPO E MTX", "ACESSÓRIOS", "Matriz + Filial"], "MTXERE": ["ESTICADOR DE REGULAGEM - TIPO E MTX", "ACESSÓRIOS", "Matriz + Filial"], "MTXEE": ["ESTICADOR DE COBERTURA MTX", "ACESSÓRIOS", "Matriz + Filial"], "MTXEVA": ["ESTICADOR DE VEDAMENTO - TIPO A MTX", "ACESSÓRIOS", "Matriz + Filial"], "MTXMFE": ["MÃO FRANCESA - TIPO E MTX", "ACESSÓRIOS", "Matriz + Filial"], "MTXTUE": ["TALA DE UNIÃO - TIPO E MTX", "ACESSÓRIOS", "Matriz + Filial"], "MTXCEE": ["CABEÇA ESTICADOR MTX", "ACESSÓRIOS", "Matriz + Filial"], "MTXCBE": ["CANTONEIRA DE BORDA - TIPO E MTX", "ACESSÓRIOS", "Matriz + Filial"], "MTXSDE": ["SUPORTE ESTICADOR DIAGONAL - TIPO E MTX", "ACESSÓRIOS", "Matriz + Filial"], "MTXCFA": ["CONSOLE DE FIXAÇÃO - TIPO A MTX", "ACESSÓRIOS SOLDADOS", "Matriz + Filial"], "MTXCAL": ["CALÇO MTX", "ACESSÓRIOS SOLDADOS", "Matriz + Filial"], "MTXMP": ["MARCO DE PORTAO MTX", "ACESSÓRIOS SOLDADOS", "Matriz + Filial"], "MTXCH": ["CHAPA MTX", "ACESSÓRIOS", "Matriz + Filial"], "MTXRC": ["RUFO DE CANTO MTX", "ACESSÓRIOS CSC", "Filial"], "MTXM": ["MARQUISE MTX", "TESOURA", "Matriz + Filial"], "MTXBAA": ["BANZO TIPO A MTX", "TERÇA/CARTOLAS", "Matriz + Filial"], "MTXVME": ["VIGA MESTRA TIPO E MTX", "VIGA MESTRA", "Matriz + Filial"], "MTXDIE": ["DIAGONAL TIPO E MTX", "TERÇA/CARTOLAS", "Matriz + Filial"], "MTXDI": ["DIAGONAL MTX", "TERÇA/CARTOLAS", "Matriz + Filial"], "MTXDIA": ["DIAGONAL TIPO A MTX", "TERÇA/CARTOLAS", "Matriz + Filial"], "MTXMTE": ["MONTANTE TIPO E MTX", "TERÇA/CARTOLAS", "Matriz + Filial"], "MTXMTA": ["MONTANTE TIPO A MTX", "TERÇA/CARTOLAS", "Matriz + Filial"], "MTXBAE": ["BANZO TIPO E MTX", "TERÇA/CARTOLAS", "Matriz + Filial"], "MTXPF": ["PERFIL DE TRAVAMENTO MTX", "ACESSÓRIOS SOLDADOS", "Matriz + Filial"], "MTXSCP": ["SUPORTE MURO MTX", "ACESSÓRIOS CSC", "Filial"], "SCE": ["SUPORTE DE CALHA EXTERNA", "ACESSÓRIOS", "Matriz + Filial"], "CPEA": ["CALHA PADRÃO EXTERNA A", "ACESSÓRIOS CSC", "Filial"], "CPEB": ["CALHA PADRÃO EXTERNA\xa0B", "ACESSÓRIOS CSC", "Filial"], "CPIA": ["CALHA PADRÃO INTERNA A", "ACESSÓRIOS CSC", "Filial"], "CPIB": ["CALHA PADRÃO INTERNA\xa0B", "ACESSÓRIOS CSC", "Filial"], "CPIC": ["CALHA PADRÃO INTERNA C", "ACESSÓRIOS CSC", "Filial"], "CPID": ["CALHA PADRÃO INTERNA D", "ACESSÓRIOS CSC", "Filial"], "TCEA": ["TAMPA DE CALHA EXTERNA A", "ACESSÓRIOS CSC", "Filial"], "TCEB": ["TAMPA DE CALHA EXTERNA B", "ACESSÓRIOS CSC", "Filial"], "TCIA": ["TAMPA DE CALHA INTERNA\xa0A", "ACESSÓRIOS CSC", "Filial"], "TCIB": ["TAMPA DE CALHA INTERNA\xa0B", "ACESSÓRIOS CSC", "Filial"], "TCIC": ["TAMPA DE CALHA INTERNA\xa0C", "ACESSÓRIOS CSC", "Filial"], "TCID": ["TAMPA DE CALHA INTERNA\xa0D", "ACESSÓRIOS CSC", "Filial"], "ACE": ["APOIO DE CALHA EXTERNA", "ACESSÓRIOS", "Matriz + Filial"], "KI": ["INSERT PADRONIZADO", "INSERTS", "Matriz + Filial"], "XI": ["LUVA CONTRAVENTO SEM SOLDA", "ACESSÓRIOS", "Matriz + Filial"], "XP": ["CONTRAVENTO/TIRANTE", "ACESSÓRIOS SOLDADOS", "Matriz + Filial"], "CIA": ["CALHA INTERNA A", "ACESSÓRIOS CSC", "Filial"], "CIB": ["CALHA INTERNA B", "ACESSÓRIOS CSC", "Filial"], "CEA": ["CALHA EXTERNA A", "ACESSÓRIOS CSC", "Filial"], "CEB": ["CALHA EXTERNA B", "ACESSÓRIOS CSC", "Filial"], "XH": ["LUVA DE CONTRAVENTO S/ SOLDA", "ACESSÓRIOS", "Matriz + Filial"], "EH": ["ESTICADOR RÍGIDO PERFILADO", "ACESSÓRIOS", "Filial"], "CDE": ["CONTRA DIAGONAL ESPECIAL", "PERFIL L JOIST", "Filial"], "CSC": ["ACESSORIO PARAFUSADO CSC", "ACESSÓRIOS CSC", "Filial"], "TLZ": ["BOBINA ESLITADA", "BOBINA TELHA ZIPADA", "Filial"], "CPAR": ["CALHA", "ACESSÓRIOS CSC", "Filial"], "VEL": ["VIGA ESCADA", "ESCADA", "Matriz"], "ACS": ["ACESSORIO DE ESCADA", "ESCADA", "Matriz"], "PEL": ["PILAR ESCADA DE LANCE", "ESCADA", "Matriz"], "TLTA": ["TRAVAMENTO LANTERNIM A", "ACESSÓRIOS", "Filial"], "RLSC": ["RUFO LANTERNIM SUPERIOR CABECEIRA", "ACESSÓRIOS CSC", "Filial"], "TLTB": ["TRAVAMENTO LANTERNIM B", "ACESSÓRIOS", "Filial"], "RLS": ["RUFO LANTERNIM SUPERIOR", "ACESSÓRIOS CSC", "Filial"], "RLCH": ["RUFO LANTERNIM CHAPA", "ACESSÓRIOS CSC", "Filial"], "CVL": ["CAVALETE", "LANTERNIM CSC", "Filial"], "RLCT": ["RUFO LANTERNIM CANTONEIRA", "ACESSÓRIOS CSC", "Filial"], "RLCA": ["RUFO LANTERNIM CALHA", "ACESSÓRIOS CSC", "Filial"], "SLT": ["SUPORTE LANTERNIM", "ACESSÓRIOS", "Filial"], "RLCB": ["RUFO LANTERNIM CONDUTOR", "ACESSÓRIOS CSC", "Filial"], "ALT": ["APOIO LANTERNIM", "ACESSÓRIOS", "Filial"], "RLCE": ["RUFO LANTERNIM CANTO EXTERNO", "ACESSÓRIOS CSC", "Filial"], "RLFA": ["RUFO LANTERNIM FECHAMENTO", "ACESSÓRIOS CSC", "Filial"]}').items()}
_DBF_OBRAS = json.loads('{"OF 1383": "VENDA DE TELHA", "OF 1471": "GALPÃO NOVO", "OF 1667": "AUJO DISTRIBUIDORA", "OF 1694": "USIBRAS", "OF 1709": "LOG", "OF 1712": "FRIBEL", "OF 1713": "FORNECEDORA", "OF 1716": "AERIS CMM", "OF 1717": "MATEUS FLORIANO", "OF 1719": "MIX MATEUS TIANGUA", "OF 1720": "MIX MATEUS SOBRAL", "OF 1721": "COMPEX", "OF 1722": "CARMEHIL", "OF 1725": "MATEUS CD HORTI SÃO LUIS", "OF 1726": "SOLMAR", "OF 1727": "MATEUS INDUSTRIA DE PÃES", "OF 1729": "MERCANTIL EXITO", "OF 1730": "SERRA GRANDE", "OF 1731": "JA DISTRIBUIDORA", "OF 1732": "POLIMIX MIZU", "OF 1734": "WM EMPREENDIMENTOS", "OF 1735": "QUIMICA AMPARO", "OF 1736": "AERIS COMPACTA", "OF 1737": "ESTRELA", "OF 1738": "MATEUS MIX MAIOBÃO", "OF 1739": "MEGA ATACADISTA PACAJUS", "OF 1741": "CORDEBRAS", "OF 1742": "MATEUS MIX TIMON", "OF 1744": "MATEUS CD FRIOS SANTA ISABEL", "OF 1745": "MATEUS CD HORT-FRUT SANTA ISABEL", "OF 1746": "CAMIÑO SÃO BENTO", "OF 1747": "CAMIÑO SANTA HELENA", "OF 1748": "VETCOM", "OF 1749": "D DE Q COMERCIO", "OF 1750": "LOG FOR-III", "OF 1751": "JV IMOBILIARIA", "OF 1752": "UNILINK TRANSPORTES", "OF 1753": "DIASE CONSTRUÇÕES", "OF 1754": "PROJEART NOVA MATRIZ", "OF 1756": "RESTAURANTE BRASEIROS", "OF 1757": "CASTELINHO", "OF 1758": "TAKEDA", "OF 1759": "VETCOM RAÇÕES", "OF 1760": "JA DISTRIBUIDORA LAN LAN", "OF 1762": "NOSSO ATACAREJO", "OF 1763": "SMURFIT KAPPA FORTALEZA", "OF 1764": "MATEUS QUIXERAMOBIM", "OF 1765": "FORNECEDORA", "OF 1766": "NORDEX GROUP", "OF 1715": "COMPACTA-BTB ADITIVO", "OF 9000": "(Stand by) MATEUS CAMETÁ", "OF 9001": "(Stand by) SUP. BELÉM***", "OF 9002": "(Stand by) MIX MATEUS TERESINA", "OF 9003": "(Stand by) MIX MATEUS NOVO 1", "OF 9004": "(Stand by) MIX MATEUS NOVO 2", "OF 9005": "(Stand by) MIX MATEUS NOVO 3", "OF 9006": "(Stand by) MIX MATEUS NOVO 4", "OF 9007": "(Stand by) MIX MATEUS NOVO 5", "OF 1767": "HOME CENTER SILVA SALES", "OF 1768": "BRAVA BRASIL SA", "OF 1769": "YPIOCA CMM ENGENHARIA", "OF 1770": "NOVO ATACAREJO GRUPO SFA", "OF 1771": "DIASE CONSTRUÇÕES AMPLIAÇÃO", "OF 1772": "SUPERMERCADO COSMOS", "OF 1773": "REFORÇO ESTRUTURAL RESIDENCIA", "OF 1774": "VERALLIA DIASE", "OF 1775": "ARCO VITA SUPERMERCADO", "OF 1776": "EUNOS CD", "OF 1777": "ROCCIA CD", "OF 1778": "(Stand by) CONE CD", "OF 9999": "MANUTENÇÃO DE OBRA", "OF 1779": "WS MALL", "OF 1780": "TRIO CONSTRUÇÕES E SERVIÇOS", "OF 1781": "UNILINK COBERTA E VISTORIA", "OF 1782": "BEBERIBE MALL", "OF 1785": "MARQUISE SHOPPING PARANGABA", "OF 1783": "QUIMICA AMPARO YPE - ADITIVO ETE", "OF 1784": "MIZU CIMENTOS GALPÃO DE MATÉRIA PRIMA", "OF 1786": "MIZU CIMENTOS GALPÃO DE PALETIZADOS", "OF 1787": "GALPÃO PAGUE MENOS PARMENIO", "OF 1788": "GALPÃO SAM LOG 1", "OF 1789": "QUIMICA AMPARO YPE - ADITIVO ANEXOS", "OF 1790": "REFORÇO ESTRUTURAL RESIDENCIA (VIGAS E PILARES)", "OF 1791": "TAKEDA SER003", "OF 1792": "CENTRO COMERCIAL SUPER MATEUS QUIXERAMOBIM", "OF 1793": "FORNECEDORA ASFALTOS GALPÃO DE BLOCOS", "OF 1794": "BDG CONSTRUTORA LTDA", "OF 1795": "LOG MACEIO", "OF 1796": "TELHAS CD SOLAR COCA COLA", "OF 1797": "POLIS ADM DE IMÓVEIS LTDA", "OF 1798": "ESTACIONAMENTO DE CARROS SUPER MATEUS QUIXERAMOBIM", "OF 1384": "VENDA DE PERFIL Z", "OF 1799": "NOSSO ATACAREJO ADITIVO VIGA ARQUEADA", "OF 1800": "ACAL LOJA", "OF 1801": "HIPER ATACADAO", "OF 1802": "GALPÃO CLASSIC", "OF 1803": "NOSSO ATACAREJO FARMACIA", "OF 1804": "GRENDENE CRATO FILIAL 06", "OF 1805": "MIX MATEUS PORTO SEGURO", "OF 1806": "PATIO MARANGUAPE", "OF 1807": "MIX MATEUS CAMPINA GRANDE", "OF 1808": "FRIBEL MARQUISE DE ACESSO", "OF 1809": "MIX MATEUS BALSAS", "OF 1810": "ALPARGATAS SANTA RITA", "OF 1811": "ALPARGATAS CARPINA", "OF 1812": "MIX MATEUS MARACANAU", "OF 1813": "VENDA DE CHAPAS E BARRAS ROSCADAS", "OF 1814": "GALPÃO NOVA CASA CNS LOG", "OF 1815": "VETCOM GALPÃO VIGA ARCO", "OF 1816": "MESSEJANA CENTER", "OF 1817": "YPIOCA DIAGEO (DIVISÃO FECHAMENTO INTERNO)", "OF 1818": "MATEUS DEPOSITO DE PALETES", "OF 1819": "FABRICA ETERNIT CAUCAIA", "OF 1820": "SINOBRAS GALPÃO ENDIREITAMENTO", "OF 1821": "SINOBRAS AMPLIAÇÃO TREFILA E LAMINAÇÃO", "OF 1822": "MIX MATEUS MARANGUAPE", "OF 1823": "MIX MATEUS HENRIQUE JORGE", "OF 1824": "SUPERMERCADO INHAMUNS", "OF 1825": "CD UNDER ARMOUR VULCABRAS", "OF 1826": "FORNECEDORA CAMINHOES GALPÃO DE PNEUS", "OF 1827": "SUPER SANTA CLARA", "OF 1828": "GALPÃO DIAMANTES LINGERIE", "OF 1829": "GALPÃO COMERCIAL PK2 JASC EMP", "OF 1830": "MEGAMIX CONTRUÇÕES", "OF 1831": "PARMENIO FRIBAL MÓDULOS 2A ao 2D", "OF 1832": "MIX MATEUS CANINDÉ", "OF 1833": "BRISANET", "OF 1834": "AMPLIAÇÃO NOVA CASA MÓDULOS 3F AO 3H", "OF 1835": "MIX MATEUS CABEDELO", "OF 1836": "SUPER MATEUS COELHO NETO", "OF 1837": "LOG MACEIO FASE 2", "OF 1838": "COND. LOG. PETISCO DISTRIBUIDORA", "OF 1839": "VOLEIO INDÚSTRIA TÊXTIL", "OF 1840": "GIGA MALL MESSEJANA CENTER", "OF 1841": "MIX MATEUS ARACATI", "OF 1842": "BRASIL AO CUBO S.A.", "OF 1843": "AMPLIAÇÃO EMPÓRIO FRIBAL", "OF 1844": "PASSARELA MOINHO M. DIAS BRANCO", "OF 1845": "SIMPLIFIQUE HOME CENTER [CANCELADA]", "OF 1846": "SUPERMERCADO MINIBOX FORTIM", "OF 1847": "MIX MATEUS RUSSAS", "OF 1848": "MADESERRA MÓVEIS", "OF 1849": "MALIBRU AGRO INDUSTRIA GALPÃO 01", "OF 1850": "FORNECEDORA ASFALTOS ANEXOS COBERTA DA ESTUFA E CUBA", "OF 1851": "CARMEHIL CENTRO DE DISTRIBUIÇÃO", "OF 1852": "MIX MATEUS PATOS", "OF 1853": "FORTES DISTRIBUIDORA", "OF 1854": "MIX MATEUS SANTO AMARO", "OF 1855": "MIX MATEUS JOSÉ WALTER", "OF 1856": "UNITED CAR", "OF 1857": "AJAM EMPREENDIMENTOS", "OF 1858": "BRIFORT TERMINAIS", "OF 1859": "MIX MATEUS ITABUNA", "OF 1860": "MIX MATEUS TABULEIRO", "OF 1861": "MIX MATEUS MARANGUAPE PAULISTA", "OF 1862": "ASSAI CAIS DO PORTO", "OF 1863": "MSL AMPLIAÇÃO CD", "OF 1864": "PALMARES OPEN MALL AMPLIAÇÃO", "OF 1865": "AERIS RECOBRIMENTO LAM2 e LAM6", "OF 1866": "MALIBRU AGRO INDUSTRIA GALPÃO 02 [OBRA CANCELADA]", "OF 1867": "COND. LOG. PETISCO DISTRIBUIDORA GALPÃO B", "OF 1868": "COLÉGIO SANTA CECILIA", "OF 1869": "MIX MATEUS ANTARES", "OF 1870": "TECLAV REFORMA", "OF 1871": "LOG NATAL", "OF 1872": "GRUPO ZENIR COBERTA GUARITA", "OF 1873": "GALPÃO DEPÓSITO SL ALIMENTOS", "OF 1874": "CD UNIFORÇAS", "OF 1875": "BRISANET TORRE 42M", "OF 1876": "SAM PARTICIPAÇÕES DAG (MANUTENÇÃO DOMUS E RUFOS)", "OF 1877": "LOJA POTIGUAR PR COMERCIO", "OF 1878": "GALPÃO DIAMANTES LINGERIE AMPLIAÇÃO", "OF 1879": "FRACHT LOG", "OF 1880": "SOLMAR AMPLIAÇÃO ESTACIONAMENTO", "OF 1881": "GRUPO ELIZEU MARTINS GALPÃO SECO", "OF 1882": "MIX MATEUS JUREMA", "OF 1883": "TERMINAL MARITIMO PONTA DA MADEIRA", "OF 1884": "FORNECEDORA ASFALTOS FÁBRICA BLOCOS GAIOLAS", "OF 1885": "SHOPPING CASCAVEL COBERTA LOJAS", "OF 1886": "COBERTA SMART FIT", "OF 1887": "IGREJA MATRIZ AQUIRAZ", "OF 1888": "ASSAI MANAUS", "OF 1889": "BRACELL CELULOSE PREDIOS ANEXOS", "OF 1890": "ARCOMIX", "OF 1891": "AMBEV GALPÃO LOGÍSTICO", "OF 1892": "HL TRANSPORTES", "OF 1893": "MIX MATEUS BOA VIAGEM", "OF 1894": "MIX MATEUS PONTES", "OF 1895": "MIX MATEUS MANGABEIRA", "OF 1896": "SHOPPING CASCAVEL COBERTA LOJAS 2", "OF 1897": "REFEITÓRIO MOINHO M. DIAS BRANCO", "OF 1898": "VULCABRAS AMPLIAÇÃO G2, TEARES E ANEXO G1", "OF 1899": "CEARÁ CAR COLLECTION", "OF 1900": "POSTO OFF ROAD", "OF 1901": "SUPER SÃO RAIMUNDO", "OF 1902": "FORNECEDORA ASFALTOS PILAR METÁLICO", "OF 1903": "QUEIROZ ATACADÃO", "OF 1904": "PASSARELA GME M. DIAS BRANCO", "OF 1905": "", "OF 1906": "FORNECEDORA FECHAMENTO OFICINA", "OF 1907": "LOG FORTALEZA FASE 2", "OF 1908": "", "OF 1909": "BDG SOLAR BR", "OF 1910": "LOG NATAL FASE 2", "OF 1911": "MALL 15 DE NOVEMBRO", "OF 1912": "AMPLIAÇÃO CD FRIOS", "OF 1913": "MIX MATEUS PARNAMIRIM", "OF 1914": "SUPERMERCADO O GUERREIRO", "OF 1915": "SAM PARTICIPAÇÕES MANUTENÇÃO TELHADO DAG", "OF 1916": "BRACELL PÁTIO CONTAINERS", "OF 1917": "CEL SUAPE GALPÃO BLOCO F", "OF 1918": "LOG NATAL ESTACIONAMENTO", "OF 1919": "FORNECEDORA BLOCOS GAIOLAS", "OF 1920": "SIMPLIFIQUE HOME CENTER AMPLIAÇÃO DEPÓSITO", "OF 1921": "PROJETO JOIST", "OF 1922": "NOSSO ATACAREJO ASSU", "OF 1923": "PROJEART EXPANSÃO EXTERNO", "OF 1924": "MIX MATEUS JANGURUSSU", "OF 1925": "FORNECEDORA GALPÃO DE AGREGADOS", "OF 1926": "NOVO ATACAREJO PAULISTA 2", "OF 1927": "SELFIT SÃO LUIS", "OF 1928": "MERCADÃO JUAZEIRO DO NORTE", "OF 1929": "MERCADÃO PORTO DAS DUNAS", "OF 1930": "SUPER SÃO MATEUS", "OF 1931": "RECUPERAÇÃO GALPÃO SECTA (JVH SANTA CLARA)", "OF 1932": "HARMONY MALL", "OF 1933": "GALPÃO 1G EBD TROCA DA CALHA", "OF 1934": "FRACHT LOG PORTARIA", "OF 1935": "COPART", "OF 1936": "REDE MÁQUINAS EUSÉBIO", "OF 1937": "REDE MÁQUINAS TERESINA", "OF 1938": "", "OF 1939": "FORNECEDORA GALPÃO FÁBRICA DE BLOCOS AMPLIAÇÃO E MEZANINO", "OF 1940": "LOG SÃO JOSÉ DOS PINHAIS", "OF 1941": "ATAKAREJO SÃO GONÇALO DOS CAMPOS", "OF 1942": "ATAKAREJO POJUCA", "OF 1943": "TERGRAN ARMAZEM A1", "OF 1944": "ASSAI BELEM", "OF 267": "ATAKAREJO ILHÉUS MTX", "OF 268": "ATAKAREJO ARACAJU MTX", "OF 272": "GD7 MTX", "OF 273": "DONIZETE MTX", "OF 318": "JATAUBA MTX", "OF 319": "VKT VEMKITEM MTX", "OF 320": "PÁTIO CASTELÃO MTX", "OF 322": "ELETRO MACEIÓ NORTE MTX", "OF 316": "SUPER DO POVO MTX", "OF 1385": "VENDA DE CHAPA", "OF 1945": "MACEDO, MONTEIRO & COMPANHIA FORNECIMENTO DE TELHAS E ACESSÓRIOS", "OF 1946": "J.MACEDO HORIZONTE", "OF 1947": "TOPPLAST AMPLIAÇÃO", "OF 1948": "GALPÃO ZENIR IGUATU", "OF 1949": "RAÇÕES GOLFINHO GALPÃO CALDEIRA", "OF 1950": "SMART FIT MAIOBÃO", "OF 1951": "FABRICA SABÃO GUARANI", "OF 1952": "VULCABRAS AMPLIAÇÃO TEARES", "OF 1953": "MIX MATEUS ROSÁRIO", "OF 1954": "SIMPLIFIQUE COBERTA DEPOSITO", "OF 1955": "HIPER MATEUS ALDEOTA", "OF 1956": "CANTINHO DOCE DISTRIBUIDORA", "OF 1957": "MIX MATEUS ILHEUS", "OF 1958": "BRISANET GALPÃO CAMAÇARI", "OF 1959": "SUPORTE IMAGENS COMERCIO", "OF 1960": "RBL DISTRIBUIDORA MANUTENÇÃO DE COBERTA", "OF 1961": "ADVANCED MARMORES", "OF 1962": "MIX MATEUS CIDADE NOVA", "OF 1963": "COBERTA CE085", "OF 1964": "FORNECEDORA CÂMARA DE CURA", "OF 1965": "FORNECEDORA FINGER CAR", "OF 1966": "ATACADÃO DIA A DIA ITUMBIARA", "OF 1967": "PREÇO BAIXO TENONE", "OF 1968": "PREÇO BAIXO TAPANÃ", "OF 1969": "J.MACEDO LONDRINA", "OF 1970": "SELFIT ANIL", "OF 1971": "PROTÓTIPO LANTERNIM PROJEART", "OF 1972": "HIPER MATEUS JOÃO XXIII", "OF 1973": "TOP MOVEIS", "OF 1974": "J.MACEDO HORIZONTE ANEXOS", "OF 1975": "HELIPONTO EPIC CONDOMINIUM", "OF 1976": "FORNECEDORA BLOCOS GAIOLAS METÁLICAS", "OF 1977": "PERFIS METÁLICOS UNIFORÇA DISTRIBUIDORA", "OF 1978": "CERBRAS AMPLIAÇÃO GALPÃO", "OF 1979": "GREENLIFE PASSARÉ RECOBRIMENTO", "OF 1980": "SUPER ECONOMICO BELEM", "OF 1981": "SUPERMERCADO MONTE FILIAL OESTE", "OF 1982": "GALPÃO MERCADO LIVRE SÃO LUIS", "OF 1983": "CD FEIRÃO DE MOVEIS", "OF 1984": "BDG SOLAR BR NOVA LINHA PET", "OF 1985": "VKT VEMKITEM TAMBASA", "OF 1986": "NUTRIAMA MARACÁ", "OF 1987": "SELFIT PATIO NORTE", "OF 1988": "ZENIR RECOBRIMENTO CD IGUATU", "OF 1989": "ZENIR MANUTENÇÃO CD IGUATU", "OF 1990": "GALPÃO DIALOG MORENO", "OF 1991": "GALPÃO LOGÍSTICO CASA FREITAS", "OF 1992": "CD COMETA", "OF 1993": "LOG JOÃO PESSOA", "OF 1994": "METALIX LINHA DE VIDA MTX", "OF 1995": "ATAKAREJO TAMBASA ARACAJU II", "OF 1996": "ATAKAREJO ESTÂNCIA", "OF 1997": "ATAKAREJO LAGARTO", "OF 1998": "GALVTECH GALVÂNICA PROJEART", "OF 1999": "MELHORIA CONTINUA PROJEART", "OF 2000": "ATAKAREJO CATU", "OF 2001": "CD ATAKAREJO G100", "OF 2002": "", "OF 2003": "", "OF 2004": "", "OF 2005": "AMPLIAÇÃO REFEITÓRIO DAG", "OF 2006": "VENDA TELHA SG PROPAG COWORKING", "OF 2007": "VKT VEMKITEM SÃO LUIS", "OF 2008": "", "OF 2009": "NEWENG G200", "OF 2010": "", "OF 2011": "CONE GSP FASE 1 DIASE", "OF 2012": "LOG FORTALEZA FASE 3", "OF 2013": "FABSOL PERFIS METÁLICOS", "OF 2014": "SOLAR BR SUAPE AMPLIAÇÃO", "OF 2015": "INSERTS CNS LOG", "OF 2016": "", "OF 2017": "CERBRAS CLIPES METÁLICOS", "OF 2018": "ATACADÃO PALMAS", "OF 2019": "CONCESSIONÁRIA KIA", "OF 2020": "CD SÃO LUIS MA LOCAÇÕES", "OF 2021": "MIX MATEUS PRESIDENTE KENNEDY", "OF 2022": "VKT VEMKITEM ARACAJÚ", "OF 2023": "CCYEQ COMPLEXO CULTURAL FACHADA DE VIDRO E LAJE", "OF 2024": "HIPER MATEUS BELÉM", "OF 2025": "", "OF 2026": "", "OF 2027": "PROJEART MELHORIAS PREDIAIS", "OF 2028": "NOSSO ATACAREJO AMPLIAÇÃO LOJA PAU DE FERROS", "OF 2029": "VENDA DE CHAPA PADRE CICERO", "OF 2030": "JA DISTRIBUIDORA MARQUISE LOJINHAS MIX MATEUS JOSÉ WALTER", "OF 2031": "FRACHT LOG STEEL DECK", "OF 2032": "ATAKAREJO CAMINHO DA AREIA", "OF 2033": "NOSSO ATACAREJO MORADA NOVA", "OF 2034": "LOG SALVADOR II", "OF 2035": "VENDA PERFIS METÁLICOS RXN PARTICIPAÇÕES", "OF 2036": "GRUPO ZENIR LOJA GENERAL SAMPAIO", "OF 2037": "DISLUB PARQUE DE TANCAGEM", "OF 2038": "LOJA MAIS BARATO GRÃO PARÁ", "OF 2039": "ASSAI ITAQUAQUECETUBA", "OF 2040": "", "OF 2041": "DICOCO GALPÃO METÁLICO", "OF 2042": "CERBRAS AMPLIAÇÃO II", "OF 2043": "ASSAI VILA VELHA", "OF 2044": "MIX MATEUS CAXIAS 2", "OF 2045": "PREÇO BAIXO PADRE EUTIQUIO", "OF 2046": "AVANTE ATACADISTA AMPLIAÇÃO LOJA MATRIZ", "OF 2047": "VENDA PERFIS METÁLICOS IGREJA FORTMETÁLICA", "OF 2048": "VENDA DE CHAPAS E PERFIS XIMENES ATACAREJO", "OF 2049": "BUENA VISTA BIG MALL", "OF 2050": "BDG CONTINENTAL CAMAÇARI", "OF 2051": "AMPLIAÇÃO CD FRIOS COLINA DISTRIBUIDORA", "OF 2052": "CD SECOS COLINA DISTRIBUIDORA", "OF 2053": "AMPLIAÇÃO DEPÓSITO COLINA DISTRIBUIDORA", "OF 2054": "J.MACEDO MARQUISES MOINHO", "OF 2055": "MIX MATEUS JUAZEIRO DO NORTE", "OF 2056": "", "OF 2057": "COBERTA TOMBADOR TERMINAL PORTUÁRIO COTEGIPE", "OF 2058": "AUGE MOTOS SOBRAL", "OF 2059": "COBERTA PARK NORTE BELÉM", "OF 2060": "J.MACEDO HORIZONTE ESCADAS E ANEXOS", "OF 2061": "MOURA GALPÃO DE LITIO UNIDADE 10", "OF 2062": "MOURA GALPÃO DE OFICINA UNIDADE 14", "OF 2063": "RETROFIT CNS LOG TOTAL EXPRESS", "OF 2064": "CONE G4 SHOPEE DIASE", "OF 2065": "[ELIMINADA OF - PEDIDO] VENDA DE CHAPAS AUTO PEÇAS PADRE CICERO", "OF 2066": "SHOPPING SOBRAL AVANSALES OPEN MALL", "OF 2067": "[ELIMINADA OF - PEDIDO] VENDA DE CHAPAS AÇO CEARA", "OF 2068": "PIPE RACK JMC FERROS", "OF 2069": "VULCABRAS AMPLIAÇÃO CD", "OF 2070": "CNS LOG AMPLIAÇÃO MODULOS 4A A 4F", "OF 2071": "POLIMIX CONCRETO AMBIENTAL SPII", "OF 2072": "DUNORTE CD SECOS", "OF 2073": "", "OF 2074": "", "OF 2075": "", "OF 2076": "", "OF 2077": "", "OF 2078": "COPART FECHAMENTO", "OF 2079": "J.MACEDO HORIZONTE ESTRUTURA ABERTURA CHAMINÉS", "OF 2080": "CERBRAS GALPÃO OFICINA", "OF 2081": "MATEUS BEZERRA REFORÇO LAJE", "OF 2082": "MATEUS BEZERRA RECOBRIMENTO", "OF 2083": "MATEUS DARKSTORE", "OF 2084": "MIX MATEUS FREI SERAFIM RETROFIT", "OF 2085": "", "OF 2086": "MIX MATEUS TERESINA SUL", "OF 2087": "AJAM LOTE 10", "OF 2088": "VENDA PERFIS LOQUICENTER", "OF 2089": "MALIBRU AGRO INDUSTRIA ETAPA II", "OF 2090": "CONE G4 PERNAMBUCO DIASE", "OF 2091": "J.MACEDO FORNECIMENTO TERÇAS E ACESSÓRIOS", "OF 2092": "DILOG ITAPISSUMA I SPE", "OF 2093": "VONNIX NOVA FÁBRICA", "OF 2094": "COMETA SUPERMERCADOS ANEXO CD", "OF 2095": "RETROFIT CD PINHEIRO JA DISTRIBUIDORA", "OF 2096": "DAMÁSIO LOGÍSTICA SÃO LUÍS", "OF 2097": "LOG JOÃO PESSOA FASE II", "OF 2098": "GALPÕES ANCURI G1 E G2 TXD EMPREENDIMENTOS", "OF 2099": "BEES BEE ALIMENTOS"}')
_DBF_COLS_NUM = ("QTA_PEZ", "LUN_PRO", "LAR_PRO", "SPE_PRO", "PUN_LIS", "SUN_LIS", "ESPESSURA", "Peso", "Qtd",
                 "Peso Total", "Pintura Total", "DESENVOLVIMENTO")
_DBF_GRUPOS_CDI = ("VIGA/PILARES/SOLDADOS", "ACESSÓRIOS BARRA", "ACESSÓRIOS SOLDADOS", "ACESSÓRIOS", "ESCADA")
_DBF_ABA = "DBF AGRUPADAS"
_DBF_ABA_CLEBER = "CLEBER_TS x VM x VP x PERFIL"
_DBF_ABA_CDI = "CDI_PROG_PCT"


def _dbf_num(v):
    s = str(v).strip().replace(" ", "")
    if not s:
        return None
    try:
        if "," in s:
            s = s.replace(".", "").replace(",", ".")
        return float(s)
    except ValueError:
        return None


def _dbf_pos(s, sub, ini=1):
    i = s.find(sub, ini - 1)
    return i + 1 if i >= 0 else 0


def derivar_dbf_agrupadas(linhas):
    """Colunas calculadas da aba DBF do PPCPM (mesmas regras). Devolve uma lista de dict (uma por linha)."""
    der = []
    for r in linhas:
        D = str(r.get("MAR_PEZ", "")).strip()
        F = str(r.get("POS_PEZ", "")).strip()
        B = str(r.get("NUM_DIS", "")).strip()
        O = str(r.get("IDENTIFICADOR", "")).strip()
        R = str(r.get("Descrição", "")).strip()
        sof = "TEKLA" if ("-" in D and "_" in D) else "TECNOMETAL"
        ak = re.sub(r"[0-9_\-]", "", D).strip()
        bd = _DBF_MARCAS.get(ak.upper())
        al = bd[0] if bd else ""
        an = bd[1] if bd else "Verificar"
        ao = bd[2] if bd else "Verificar"
        am = "LIC" if F == "" else "Componente"
        ap = _dbf_pos(B, "_")
        aq = _dbf_pos(B, "_", ap + 1) if ap else 0
        if _dbf_pos(B, "F") == 1 and ap and aq:
            at = B[ap:ap + (aq - ap - 1)]
        elif ap:
            at = B[:ap - 1]
        else:
            at = B
        ay = _dbf_pos(at, "-")
        aw = "OF " + at[:ay - 1] if ay else ""
        ax = _DBF_OBRAS.get(aw, "")
        az = at[ay:] if ay else ""
        bf = ""                                  # tipo de perfil laminado (lido da descrição)
        if am != "LIC":
            bb = _dbf_pos(R, "- ") if sof == "TEKLA" else _dbf_pos(R, "-")
            bc = _dbf_pos(R, "_")
            bd2 = _dbf_pos(R, "_", bc + 1) if bc else 0
            if bb:
                be = (0 if bd2 == 0 else bd2 - bb) if sof == "TEKLA" else (0 if bc == 0 else bc - bb)
                if be > 0:
                    bf = R[bb:bb + be].strip()
        bg = "Laminado" if bf else ""
        bh = _dbf_pos(F, "_") if am != "LIC" else 0
        bi = _dbf_pos(F, "_", bh + 1) if bh else 0
        if sof == "TECNOMETAL":
            bj = F[:bh - 1] if bh else ""
        else:
            bj = F[:bi - 1] if bi else ""
        if am == "LIC":
            bm = al
        elif O == "CH.":
            bm = "CH."
        elif O == "BR":
            bm = "BR"
        elif bg == "Laminado" and len(bf) == 2 and bf[0].upper() == "L":
            bm = bf
        elif bg == "Laminado" and len(bf) == 2 and bf[0].upper() == "W":
            bm = bf[0]
        elif bg == "Laminado" and len(bf) > 2:
            bm = bf[:2]
        else:
            bm = O
        der.append({"SOF": sof, "MARCA (SIGLA)": ak, "DESCRIÇÃO MARCA": al, "COMPONENTE x LIC": am,
                    "GRUPO LIC (BD)": an, "LOCAL PROD.": ao, "OF-TRECHO": at, "DESCRIÇÃO OF": ax, "Nº TRECHO": az,
                    "TIPO PERFIL LAMINADO": bf, "PERFIL LAMINADO": bg, "Chave #12": bj,
                    "TIPO MATERIAL/PERFIL": bm, "PAI X FILHO": "PAI" if am == "LIC" else "Filho"})
    cont = Counter(d["Chave #12"] for d in der if d["Chave #12"])
    soma_u, soma_cz, n_pai = defaultdict(float), defaultdict(float), Counter()
    for r, d in zip(linhas, der):
        d["Cont. Posição"] = cont.get(d["Chave #12"], 0) if d["Chave #12"] else 0
        d["PERFIL SOLDADO"] = "Soldado" if (d["COMPONENTE x LIC"] != "LIC" and d["Cont. Posição"] > 1) else ""
        pai = d["PAI X FILHO"] == "PAI"
        g = _dbf_num(r.get("QTA_PEZ")) or 0.0
        v = _dbf_num(r.get("Qtd")) or 0.0
        u = _dbf_num(r.get("Peso")) or 0.0
        d["QTD PÇ TT GERAL_V2"] = g if pai else v
        chave = (d["OF-TRECHO"], str(r.get("MAR_PEZ", "")).strip())
        if pai:
            n_pai[chave] += 1
        else:
            soma_u[chave] += u
            soma_cz[chave] += v
    for r, d in zip(linhas, der):
        pai = d["PAI X FILHO"] == "PAI"
        chave = (d["OF-TRECHO"], str(r.get("MAR_PEZ", "")).strip())
        u = _dbf_num(r.get("Peso")) or 0.0
        if pai:
            n = n_pai[chave] or 1
            d["PESO TT (KG)_V2"] = soma_u[chave] / (n * n)
            d["QTD COMP. TT GERAL"] = soma_cz[chave] / (n * n)
            d["COMPRIMENTO (mm)_V2"] = None
        else:
            d["PESO TT (KG)_V2"] = u
            d["QTD COMP. TT GERAL"] = d["QTD PÇ TT GERAL_V2"]
            d["COMPRIMENTO (mm)_V2"] = _dbf_num(r.get("LUN_PRO"))
        d["Nº DESENHO_V2"] = str(r.get("Desenho", "")).strip()
        an, bf, bl = d["GRUPO LIC (BD)"].upper(), d["TIPO PERFIL LAMINADO"].upper(), d["PERFIL SOLDADO"]
        d["ACESSÓRIOS"] = "ACESSÓRIOS PADRÃO" if (an == "ACESSÓRIOS" and d["LOCAL PROD."].upper() == "FILIAL") else ""
        ts = ""
        for sigla, grupo in (("TS", "TESOURA"), ("VM", "VIGA MESTRA"), ("VP", "VIGA/PILARES/SOLDADOS")):
            if an == grupo:
                if bf == "L_":
                    ts = f"{sigla} c/ Cantoneira Lam."
                elif bf == "W_":
                    ts = f"{sigla} c/ Perfil Lam."
                elif bf == "TQ_":
                    ts = f"{sigla} c/ Metalon"
                elif bl == "Soldado":
                    ts = f"{sigla} c/ Perfil Soldado"
        d["TS x VM x VP x PERFIL"] = ts
    return der


def _dbf_ord(chaves):
    return tuple((0, float(p)) if re.fullmatch(r"\d+(\.\d+)?", str(p)) else (1, str(p)) for p in chaves)


_LOGO_P_PROJEART_B64 = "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"


def _dbf_escrever_linhas(ws, linhas):
    """Equivalente a ws.append(linha) para cada linha, bem mais rápido: não cria célula pra valor vazio, e o texto comum
    (sem '=' no começo nem caractere de controle) entra direto como texto, sem a checagem célula a célula do openpyxl."""
    from openpyxl.cell.cell import Cell as _Cell
    cells = ws._cells
    r = ws._current_row
    for row in linhas:
        r += 1
        for c, v in enumerate(row, 1):
            if v is None or v == "":
                continue
            cel = _Cell(ws, row=r, column=c)
            t = type(v)
            if t is str and v[0] != "=" and v.isprintable():
                cel._value = v
                cel.data_type = "s"
            elif t is int or t is float:
                cel._value = v
                cel.data_type = "n"
            else:
                cel.value = v
            cells[(r, c)] = cel
    ws._current_row = r


def _dbf_logo_p(ws, linha=1, tam=46):
    """Coloca o "P" da Projeart (num quadrado branco, para aparecer sobre a faixa azul) no canto esquerdo da linha `linha`."""
    try:
        import base64
        from PIL import Image as _PI
        from openpyxl.drawing.image import Image as _XImg
        from openpyxl.drawing.spreadsheet_drawing import OneCellAnchor, AnchorMarker
        from openpyxl.drawing.xdr import XDRPositiveSize2D
        from openpyxl.utils.units import pixels_to_EMU
        p = _PI.open(io.BytesIO(base64.b64decode(_LOGO_P_PROJEART_B64))).convert("RGBA")
        lado = 180
        fundo = _PI.new("RGBA", (lado, lado), (255, 255, 255, 255))
        alvo = 150
        p.thumbnail((alvo, alvo))
        fundo.alpha_composite(p, ((lado - p.width) // 2, (lado - p.height) // 2))
        buf = io.BytesIO()
        fundo.convert("RGB").save(buf, "PNG")
        buf.seek(0)
        img = _XImg(buf)
        img.width = img.height = tam
        img.anchor = OneCellAnchor(_from=AnchorMarker(col=0, colOff=pixels_to_EMU(5), row=linha - 1, rowOff=pixels_to_EMU(5)),
                                   ext=XDRPositiveSize2D(pixels_to_EMU(tam), pixels_to_EMU(tam)))
        ws.add_image(img)
    except Exception:
        pass                                           # sem PIL/logo: a faixa sai igual, só sem o "P"


def _dbf_config_impressao(ws, lote, ultima_linha, ultima_col, larguras=None, linha_cab=2):
    """Deixa a aba PRONTA PARA IMPRIMIR em A4 (paisagem, 1 página de largura, cabeçalho repetido em todas as folhas)
    com o cabeçalho de página "CDI PROG LOTE nnn"."""
    from openpyxl.styles import Alignment, Border, Side
    from openpyxl.utils import get_column_letter as _gcl
    fino = Side(style="thin", color="999999")
    borda = Border(left=fino, right=fino, top=fino, bottom=fino)
    from copy import copy as _copy
    alinh = Alignment(horizontal="center", vertical="center", wrap_text=True)
    cache = {}                       # estilo de partida -> estilo final: o openpyxl só calcula o estilo UMA vez por tipo de célula
    for row in ws.iter_rows(min_row=linha_cab, max_row=ultima_linha, max_col=ultima_col):
        for c in row:
            dado = c.row > linha_cab
            chave = (tuple(c._style) if c._style is not None else (), dado)
            pronto = cache.get(chave)
            if pronto is None:
                c.border = borda
                if dado:
                    c.alignment = alinh
                cache[chave] = _copy(c._style)
            else:
                c._style = _copy(pronto)
    tot = ws.cell(row=ultima_linha, column=1)             # "TOTAL (...)": uma linha só, alinhado à esquerda
    tot.alignment = Alignment(horizontal="left", vertical="center", wrap_text=False)
    ws.page_setup.paperSize = ws.PAPERSIZE_A4
    ws.page_setup.orientation = "landscape"
    ws.page_setup.fitToWidth = 1
    ws.page_setup.fitToHeight = 0                      # largura = 1 folha; altura = quantas forem precisas
    ws.sheet_properties.pageSetUpPr.fitToPage = True
    ws.print_options.horizontalCentered = True
    ws.page_margins.left = ws.page_margins.right = 0.4
    ws.page_margins.top, ws.page_margins.bottom = 0.5, 0.7
    ws.page_margins.header, ws.page_margins.footer = 0.3, 0.3
    ws.print_title_rows = f"1:{linha_cab}"                        # faixa do LOTE + títulos das colunas repetem em cada folha
    ws.print_area = f"A1:{_gcl(ultima_col)}{ultima_linha}"
    ws.oddFooter.left.text = "Impresso em &D às &T"        # data/hora em que foi impresso
    ws.oddFooter.left.size = 9
    ws.oddFooter.center.text = "Página &P de &N"
    ws.oddFooter.center.size = 9


def formatar_aba_csc(ws, lote, ultima_linha):
    """Aba CSC do relatório no mesmo padrão das abas CDI_PROG_PCT/CLEBER: faixa azul com o título + quadro amarelo do LOTE
    + "P" da Projeart na linha 1, bordas, e pronta para imprimir em A4 (cabeçalho nas linhas 1 a 3 repetido em cada folha).
    Não mexe nas posições (cabeçalho continua na linha 3; a fórmula de concatenar em F1:F2 fica fora da área impressa)."""
    from openpyxl.styles import Font, PatternFill, Alignment
    azul = "003366"
    ws.unmerge_cells(start_row=1, start_column=1, end_row=1, end_column=2) if any(
        str(m) == "A1:B1" for m in ws.merged_cells.ranges) else None
    ws["A1"] = "CSC"
    ws["B1"] = None
    ws["A1"].font = Font(bold=True, size=18, color="FFFFFF")
    ws["A1"].alignment = Alignment(vertical="center", horizontal="left", indent=7)
    for cc in (1, 2):
        ws.cell(1, cc).fill = PatternFill("solid", fgColor=azul)
    ws.merge_cells(start_row=1, start_column=1, end_row=1, end_column=2)
    c = ws.cell(1, 3, f"LOTE {lote}" if lote else "LOTE")
    c.font = Font(bold=True, size=22, color=azul)
    c.alignment = Alignment(horizontal="center", vertical="center")
    for cc in (3, 4):
        ws.cell(1, cc).fill = PatternFill("solid", fgColor="FFD966")
    ws.merge_cells(start_row=1, start_column=3, end_row=1, end_column=4)
    ws.row_dimensions[1].height = 42
    ws.row_dimensions[2].height = 6
    _dbf_logo_p(ws)
    ws.freeze_panes = "A4"
    for row in ws.iter_rows(min_row=4, max_row=ultima_linha - 1, min_col=3, max_col=3):
        row[0].number_format = "#,##0.00"
    ws.cell(ultima_linha, 3).number_format = "#,##0.00"
    _dbf_config_impressao(ws, lote, ultima_linha, 4, linha_cab=3)


def _dbf_escrever_abas(wb, comum, linhas, der, log_fn=_log_nulo, lote=None):
    """Cria as abas CLEBER_TS x VM x VP x PERFIL, CDI_PROG_PCT e (por último) DBF AGRUPADAS."""
    from openpyxl.styles import Font, PatternFill, Alignment
    from openpyxl.utils import get_column_letter as _gcl
    cab_fill = PatternFill("solid", fgColor="1F3864")
    cab_font = Font(bold=True, color="FFFFFF")

    def cabecalho(ws, nomes, lin=1):
        ws.append(nomes)
        for c in ws[lin]:
            c.fill, c.font = cab_fill, cab_font
            c.alignment = Alignment(horizontal="center", vertical="center", wrap_text=True)
        ws.freeze_panes = f"A{lin + 1}"
        ws.row_dimensions[lin].height = 32

    def faixa_topo(ws, ncols, titulo):
        """Linha 1 no visual da GESTÃO À VISTA: faixa azul com o título e quadro amarelo com o LOTE."""
        azul = "003366"
        ws.append([None])
        ws["A1"] = titulo
        ws["A1"].font = Font(bold=True, size=18, color="FFFFFF")
        ws["A1"].alignment = Alignment(vertical="center", horizontal="left", indent=7)
        for cc in range(1, ncols - 1):
            ws.cell(1, cc).fill = PatternFill("solid", fgColor=azul)
        ws.merge_cells(start_row=1, start_column=1, end_row=1, end_column=ncols - 2)
        c = ws.cell(1, ncols - 1, f"LOTE {lote}" if lote else "LOTE")
        c.font = Font(bold=True, size=22, color=azul)
        c.alignment = Alignment(horizontal="center", vertical="center")
        for cc in (ncols - 1, ncols):
            ws.cell(1, cc).fill = PatternFill("solid", fgColor="FFD966")
        ws.merge_cells(start_row=1, start_column=ncols - 1, end_row=1, end_column=ncols)
        ws.row_dimensions[1].height = 42
        _dbf_logo_p(ws)

    # ---- CLEBER ----
    ws = wb.create_sheet(_DBF_ABA_CLEBER)
    faixa_topo(ws, 7, "TS x VM x VP x PERFIL")
    cabecalho(ws, ["TS x VM x VP x PERFIL", "OF-TRECHO_V2", "Nº DESENHO_V2", "POSIÇÃO", "COMPRIMENTO (mm)_V2",
                   "QTD PÇ TT GERAL_V2", "PESO TT (KG)_V2"], lin=2)
    ag = defaultdict(lambda: [0.0, 0.0])
    for r, d in zip(linhas, der):
        if d["TS x VM x VP x PERFIL"]:
            k = (d["TS x VM x VP x PERFIL"], d["OF-TRECHO"], d["Nº DESENHO_V2"], str(r.get("POS_PEZ", "")).strip(),
                 d["COMPRIMENTO (mm)_V2"] or 0)
            ag[k][0] += d["QTD PÇ TT GERAL_V2"]
            ag[k][1] += d["PESO TT (KG)_V2"]
    _dbf_escrever_linhas(ws, [[k[0], k[1], k[2], k[3], k[4], ag[k][0], ag[k][1]]
                              for k in sorted(ag, key=lambda x: (x[0], x[1], _dbf_ord((x[2], x[3])), x[4]))])
    n = ws.max_row
    # sem linhas de dados (n = 2) o intervalo F3:F2 viraria F2:F3 e incluiria a própria célula do total (referência circular no Excel)
    ws.append(["TOTAL (muda com o filtro)", None, None, None, None,
               f"=SUBTOTAL(109,F3:F{n})" if n >= 3 else 0, f"=SUBTOTAL(109,G3:G{n})" if n >= 3 else 0])
    for c in ws[ws.max_row]:
        c.font = Font(bold=True)
    ws.auto_filter.ref = f"A2:G{n}"
    for col, w in zip("ABCDEFG", (28, 16, 14, 14, 20, 18, 18)):
        ws.column_dimensions[col].width = w
    for row in ws.iter_rows(min_row=3, min_col=6, max_col=7):
        row[0].number_format = "#,##0"
        row[1].number_format = "#,##0.00"
    _dbf_config_impressao(ws, lote, ws.max_row, 7)
    log_fn(f"   {_DBF_ABA_CLEBER}: {n - 2} linha(s)")

    # ---- CDI ----
    ws = wb.create_sheet(_DBF_ABA_CDI)
    faixa_topo(ws, 8, "CDI PROG")
    cabecalho(ws, ["OF-TRECHO", "DESCRIÇÃO OF", "Nº TRECHO", "GRUPO LIC", "Nº DESENHO_V2", "QTDE DE PEÇAS",
                   "QTDE COMPONENTES", "PESO DESENHO"], lin=2)
    ag = defaultdict(lambda: [0.0, 0.0, 0.0])
    grupos = {g.upper() for g in _DBF_GRUPOS_CDI}
    for d in der:
        if d["COMPONENTE x LIC"] == "LIC" and d["ACESSÓRIOS"] == "" and d["PERFIL LAMINADO"] == "" \
                and d["GRUPO LIC (BD)"].upper() in grupos:
            k = (d["OF-TRECHO"], d["DESCRIÇÃO OF"], d["Nº TRECHO"], d["GRUPO LIC (BD)"], d["Nº DESENHO_V2"])
            ag[k][0] += d["QTD PÇ TT GERAL_V2"]
            ag[k][1] += d["QTD COMP. TT GERAL"]
            ag[k][2] += d["PESO TT (KG)_V2"]
    _dbf_escrever_linhas(ws, [list(k) + ag[k] for k in sorted(ag, key=lambda x: (x[0], x[3], _dbf_ord((x[4],))))])
    n = ws.max_row
    ws.append(["TOTAL (muda com o filtro)", None, None, None, None,
               f"=SUBTOTAL(109,F3:F{n})" if n >= 3 else 0, f"=SUBTOTAL(109,G3:G{n})" if n >= 3 else 0,
               f"=SUBTOTAL(109,H3:H{n})" if n >= 3 else 0])
    for c in ws[ws.max_row]:
        c.font = Font(bold=True)
    ws.auto_filter.ref = f"A2:H{n}"
    for col, w in zip("ABCDEFGH", (14, 36, 12, 26, 14, 16, 18, 16)):
        ws.column_dimensions[col].width = w
    for row in ws.iter_rows(min_row=3, min_col=6, max_col=8):
        row[0].number_format = "#,##0"
        row[1].number_format = "#,##0"
        row[2].number_format = "#,##0.00"
    _dbf_config_impressao(ws, lote, ws.max_row, 8)
    log_fn(f"   {_DBF_ABA_CDI}: {n - 2} linha(s)")

    # ---- DBF AGRUPADAS (última aba) ----
    ws = wb.create_sheet(_DBF_ABA)
    extra = ["SOF", "MARCA (SIGLA)", "DESCRIÇÃO MARCA", "COMPONENTE x LIC", "GRUPO LIC (BD)", "LOCAL PROD.", "OF-TRECHO",
             "DESCRIÇÃO OF", "Nº TRECHO", "TIPO PERFIL LAMINADO", "PERFIL LAMINADO", "Chave #12", "Cont. Posição",
             "PERFIL SOLDADO", "TIPO MATERIAL/PERFIL", "PAI X FILHO", "QTD PÇ TT GERAL_V2", "PESO TT (KG)_V2",
             "QTD COMP. TT GERAL", "COMPRIMENTO (mm)_V2", "Nº DESENHO_V2", "ACESSÓRIOS", "TS x VM x VP x PERFIL"]
    cabecalho(ws, list(comum) + ["ARQUIVO DBF"] + extra)
    saida = []
    for r, d in zip(linhas, der):
        linha = []
        for c in comum:
            v = r.get(c, "")
            if c in _DBF_COLS_NUM:
                x = _dbf_num(v)
                v = x if x is not None else v
            linha.append(v)
        linha.append(r.get("ARQUIVO DBF", ""))
        linha += [d[c] for c in extra]
        saida.append(linha)
    _dbf_escrever_linhas(ws, saida)
    ws.auto_filter.ref = f"A1:{_gcl(ws.max_column)}{ws.max_row}"
    for i in range(1, ws.max_column + 1):
        ws.column_dimensions[_gcl(i)].width = 16
    log_fn(f"   {_DBF_ABA}: {len(linhas)} linha(s), {ws.max_column} coluna(s)")
    wb.move_sheet(_DBF_ABA_CDI, offset=-1)         # ordem: CDI_PROG_PCT, CLEBER..., DBF AGRUPADAS (última)
    return ws





def linhas_de_entries(entries):
    """entries = lista de {'nome','status','rows'} (saída de dbf_agrupador._ler_dbfs). Devolve (comum, linhas[dict])."""
    nomes = ESQUEMA_DBF
    linhas = []
    for e in entries:
        if e.get("status") != "ok" or not e.get("rows"):
            continue
        arq = os.path.splitext(e.get("nome", ""))[0]
        for r in e["rows"]:
            d = {n: (r[i] if i < len(r) else "") for i, n in enumerate(nomes)}
            d["ARQUIVO DBF"] = arq
            linhas.append(d)
    pend = list(nomes)                       # colunas ainda sem nenhum valor: some da lista assim que aparece um
    for l in linhas:
        if not pend:
            break
        pend = [n for n in pend if not str(l.get(n, "")).strip()]
    ausentes = set(pend)
    comum = [n for n in nomes if n not in ausentes]
    return comum, linhas


def anexar_abas_dbf_entries(wb, entries, log_fn=_log_nulo, lote=None):
    """Cria no `wb` as abas CDI_PROG_PCT, CLEBER... e DBF AGRUPADAS (última) a partir das entradas. -> n_linhas."""
    comum, linhas = linhas_de_entries(entries)
    if not linhas:
        return 0
    der = derivar_dbf_agrupadas(linhas)
    _dbf_escrever_abas(wb, comum, linhas, der, log_fn=log_fn, lote=lote)
    return len(linhas)


def gerar_planilha_dbf_entries(entries, caminho_saida, log_fn=_log_nulo):
    from openpyxl import Workbook
    wb = Workbook()
    wb.remove(wb.active)
    n = anexar_abas_dbf_entries(wb, entries, log_fn)
    if n:
        wb.save(caminho_saida)
    return n
