# -*- coding: utf-8 -*-
"""
Confere (e instala, se faltar) as bibliotecas Python que o PPCP Ferramentas precisa neste PC.

Roda sozinho a partir do `iniciar_ppcp.bat`, ANTES de abrir o programa:
    python verificar_dependencias.py <pasta_local_do_ppcp>

- Só usa a biblioteca padrão (por isso pode rodar mesmo com tudo faltando).
- Depois que tudo está instalado, grava um marcador na pasta local e nas próximas aberturas sai na hora.
  O marcador vale para ESTE Python; se o Python mudar (ou a lista abaixo mudar), confere de novo.
- Nunca derruba a abertura do programa: qualquer falha (sem internet, sem permissão) só vira aviso no log
  `<pasta_local>\\logs\\dependencias.txt` e o programa abre do mesmo jeito.
- Para forçar nova conferência: apague `<pasta_local>\\dependencias_ok.txt`.
"""
import importlib.util
import os
import subprocess
import sys
import time

VERSAO_LISTA = "2026-12-03a"   # mude ao acrescentar/remover biblioteca: força nova conferência em todos os PCs

# (nome no pip, nome para importar, só_no_windows, para que serve)
BIBLIOTECAS = [
    ("PyQt5", "PyQt5", False, "telas do programa"),
    ("pyqtgraph", "pyqtgraph", False, "desenho/visualizador DXF"),
    ("ezdxf", "ezdxf", False, "leitura e edição de DXF"),
    ("openpyxl", "openpyxl", False, "ler/gravar planilhas .xlsx"),
    ("Pillow", "PIL", False, "colocar a logo da Projeart nas abas do relatório (sem ela a logo sai só como a letra P)"),
    ("pandas", "pandas", False, "ler planilhas e relatórios"),
    ("xlrd", "xlrd", False, "ler planilhas .xls antigas"),
    ("pyxlsb", "pyxlsb", False, "ler planilhas .xlsb"),
    ("pymupdf", "pymupdf", False, "montar/ler os PDFs da impressão casada"),
    ("playwright", "playwright", False, "anexar a planilha sozinho no envio da Alteração de Roteiro (usa o Edge/Chrome do PC)"),
    ("pywin32", "win32com", True, "gravar a BASE pelo Excel (atualiza fluxos e tabelas dinâmicas) e imprimir etiquetas"),
]


def faltando(bibliotecas=BIBLIOTECAS, plataforma=None, achar=None):
    """Lista das bibliotecas que não estão instaladas neste Python."""
    plataforma = plataforma or sys.platform
    achar = achar or importlib.util.find_spec
    falta = []
    for pip_nome, mod, so_windows, _para in bibliotecas:
        if so_windows and plataforma != "win32":
            continue
        try:
            existe = achar(mod) is not None
        except (ImportError, ValueError):
            existe = False
        if not existe:
            falta.append((pip_nome, mod))
    return falta


def _instalar(pacote):
    """pip install <pacote>; se não tiver permissão, tenta de novo com --user. True se deu certo."""
    base = [sys.executable, "-m", "pip", "install", "--disable-pip-version-check", "--no-input", pacote]
    for extra in ([], ["--user"]):
        try:
            r = subprocess.run(base[:5] + extra + base[5:], capture_output=True, text=True, timeout=900)
        except Exception as e:           # sem pip, timeout...
            return False, str(e)
        if r.returncode == 0:
            return True, ""
        saida = (r.stderr or r.stdout or "").strip().splitlines()
        msg = saida[-1] if saida else f"pip saiu com código {r.returncode}"
    return False, msg


def garantir_pillow():
    """Rede de segurança: se a Pillow (PIL) não estiver neste Python, instala agora, em silêncio.
    Serve para quem abre o programa sem passar pelo iniciar_ppcp.bat. Devolve True se a Pillow ficou disponível."""
    try:
        if importlib.util.find_spec("PIL") is not None:
            return True
        ok, _msg = _instalar("Pillow")
        importlib.invalidate_caches()
        import site
        try:
            if site.getusersitepackages() not in sys.path:
                sys.path.append(site.getusersitepackages())
        except Exception:
            pass
        return bool(ok) and importlib.util.find_spec("PIL") is not None
    except Exception:
        return False


def _excel_instalado():
    """True/False/None (None = não dá para saber, ex.: não é Windows)."""
    if sys.platform != "win32":
        return None
    try:
        import winreg
        winreg.CloseKey(winreg.OpenKey(winreg.HKEY_CLASSES_ROOT, "Excel.Application"))
        return True
    except OSError:
        return False
    except Exception:
        return None


def _log(pasta, texto):
    try:
        os.makedirs(os.path.join(pasta, "logs"), exist_ok=True)
        with open(os.path.join(pasta, "logs", "dependencias.txt"), "a", encoding="utf-8") as f:
            f.write(f"{time.strftime('%Y-%m-%d %H:%M:%S')}  {texto}\n")
    except Exception:
        pass


def _assinatura():
    return f"{VERSAO_LISTA}|{sys.executable}|{sys.version_info[0]}.{sys.version_info[1]}"


def main(pasta_local, instalador=_instalar):
    marcador = os.path.join(pasta_local, "dependencias_ok.txt")
    try:
        with open(marcador, "r", encoding="utf-8") as f:
            if f.read().strip() == _assinatura():
                return 0                                   # já conferido neste PC/Python: abre na hora
    except OSError:
        pass

    falta = faltando()
    tentativa = os.path.join(pasta_local, "dependencias_tentativa.txt")
    try:                                    # instalou e falhou há pouco (ex.: sem internet)? não trava a abertura de novo
        recente = (time.time() - os.path.getmtime(tentativa)) < 12 * 3600
    except OSError:
        recente = False
    if falta and recente:
        _log(pasta_local, "ainda faltam (nova tentativa só depois de 12 h): " + ", ".join(p for p, _m in falta))
        return 0
    if falta:
        print("PPCP Ferramentas: instalando bibliotecas que faltam neste PC (só na 1a vez)...")
        for pip_nome, mod in falta:
            print(f"  - {pip_nome} ...", end=" ", flush=True)
            ok, erro = instalador(pip_nome)
            _log(pasta_local, f"instalar {pip_nome}: {'OK' if ok else 'FALHOU - ' + erro}")
            print("ok" if ok else "NÃO INSTALOU (o programa abre mesmo assim; veja logs\\dependencias.txt)")
        falta = faltando()                                  # confere de novo depois de instalar
        if falta:
            try:
                os.makedirs(pasta_local, exist_ok=True)
                open(tentativa, "w", encoding="utf-8").write(_assinatura())
            except OSError:
                pass

    if sys.platform == "win32" and not any(m == "win32com" for _p, m in falta):
        if _excel_instalado() is False:
            _log(pasta_local, "AVISO: o Microsoft Excel não foi encontrado neste PC — a BASE será gravada "
                              "pela biblioteca Python (as tabelas dinâmicas NÃO são atualizadas). Gere a base num PC com Excel.")
            print("AVISO: Excel não encontrado neste PC; a base sairá sem atualizar as tabelas dinâmicas.")

    if not falta:
        try:
            os.makedirs(pasta_local, exist_ok=True)
            with open(marcador, "w", encoding="utf-8") as f:
                f.write(_assinatura())
        except OSError:
            pass
        _log(pasta_local, "bibliotecas conferidas: tudo instalado")
    else:
        _log(pasta_local, "ainda faltam: " + ", ".join(p for p, _m in falta))
    return 0


if __name__ == "__main__":
    pasta = sys.argv[1] if len(sys.argv) > 1 else os.path.join(os.environ.get("LOCALAPPDATA", "."), "PPCP_Ferramentas")
    try:
        main(pasta)
    except Exception as exc:                                # nunca impede o programa de abrir
        _log(pasta, f"erro inesperado na conferência: {exc}")
    sys.exit(0)
