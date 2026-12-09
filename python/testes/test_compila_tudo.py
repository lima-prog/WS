"""V400: nenhum arquivo .py do sistema pode ter erro de sintaxe.
(A V399 subiu um app.py que não compilava: o sistema atualizou, reiniciou e não abriu mais —
"127.0.0.1 recusou a conexão". Este teste barra isso antes de publicar.)"""
import py_compile
from pathlib import Path

RAIZ = Path(__file__).resolve().parent.parent


def test_todos_os_py_compilam():
    erros = []
    for arq in RAIZ.rglob("*.py"):
        if any(p in arq.parts for p in (".venv", "__pycache__", "gerado", ".atualizando")):
            continue
        try:
            py_compile.compile(str(arq), doraise=True)
        except py_compile.PyCompileError as e:
            erros.append(f"{arq.relative_to(RAIZ)}: {e.msg}")
    assert not erros, "Arquivo(s) com erro de sintaxe:\n" + "\n".join(erros)


def test_app_abre_o_servidor():
    """Importa o app.py de verdade (pega erro que só aparece ao carregar o módulo)."""
    import importlib.util
    spec = importlib.util.spec_from_file_location("app_ppcpm_teste", RAIZ / "app.py")
    m = importlib.util.module_from_spec(spec)
    spec.loader.exec_module(m)
    assert hasattr(m, "main") and hasattr(m, "Sistema")
