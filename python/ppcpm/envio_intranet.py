# -*- coding: utf-8 -*-
"""
Abre a página de envio do intranet (Alteração de Roteiro PCP) num navegador e ANEXA a planilha gerada no campo
de arquivo — quem confere a pré-visualização e clica em "Enviar Planilha" é a PESSOA. Este script nunca envia.

Roda como programa à parte (o app chama: python envio_intranet.py <planilha.xlsx> <url>), porque o navegador
automatizado fecha junto com o processo que o abriu. Por isso é autônomo (não importa nada do projeto).

Como funciona:
  - usa o Playwright (pip install playwright) com o Edge ou o Chrome JÁ instalados no PC (não baixa navegador);
  - perfil próprio e persistente em %LOCALAPPDATA%\\PPCP_Ferramentas\\navegador_envio: se o intranet pedir login,
    entra uma vez e o navegador lembra nas próximas;
  - espera o campo de arquivo aparecer (dá tempo de fazer login), anexa a planilha e fica aberto até a pessoa
    fechar o navegador;
  - se algo falhar (sem Playwright, sem navegador, página diferente), cai no modo manual: abre a página no
    navegador padrão, mostra a planilha no Explorer e copia o caminho dela.

Código de saída: 0 ok · 2 uso errado · 3 sem Playwright · 4 falhou e caiu no modo manual.
Copiado do app "Alteração de Roteiro" (PPCP Ferramentas) para o SISTEMA - PPCPM; só a pasta do perfil mudou.
"""
import os
import subprocess
import sys
import json
import time
import traceback
import webbrowser
from urllib.parse import urlparse

SELETOR_ARQUIVO = "input[type=file]"
ESPERA_CAMPO_MS = 10 * 60 * 1000          # 10 min: tempo pra fazer login, se pedir


def _pasta_perfil():
    base = os.environ.get("LOCALAPPDATA") or os.path.join(os.path.expanduser("~"), ".ppcp_ferramentas")
    return os.path.join(base, "SISTEMA-PPCPM", "navegador_envio")


def caminho_marcador():
    """Arquivo que avisa o app que o envio terminou (o app consulta esse arquivo e mostra a janela "concluído")."""
    return os.path.join(os.path.dirname(_pasta_perfil()), "envio_concluido.json")


def _marcar(ok, status):
    try:
        with open(caminho_marcador(), "w", encoding="utf-8") as f:
            json.dump({"ok": bool(ok), "status": status, "quando": time.time()}, f)
    except Exception:
        _log(traceback.format_exc())


_JS_BANNER = """
([ok, texto]) => {
  let b = document.getElementById('ppcp_concluido');
  if (!b) { b = document.createElement('div'); b.id = 'ppcp_concluido'; (document.body || document.documentElement).appendChild(b); }
  b.style.cssText = 'position:fixed;top:0;left:0;right:0;z-index:2147483647;padding:16px 24px;font:bold 20px Segoe UI,Arial,sans-serif;'
    + 'text-align:center;color:#fff;pointer-events:none;box-shadow:0 4px 16px rgba(0,0,0,.35);background:' + (ok ? '#1b8a3a' : '#c0392b');
  b.textContent = texto;
  const x = document.createElement('span'); x.textContent = '  ✕'; x.style.cssText = 'pointer-events:auto;cursor:pointer;margin-left:18px;opacity:.8';
  x.onclick = () => b.remove(); b.appendChild(x);
}
"""


def mostrar_banner(pagina, ok, status):
    texto = ("✔ ALTERAÇÃO DE ROTEIRO CONCLUÍDA — agora confira no Focco" if ok
             else f"✖ O envio retornou erro (HTTP {status}) — verifique a página e tente de novo")
    try:
        pagina.evaluate(_JS_BANNER, [bool(ok), texto])
    except Exception:
        _log("banner: " + traceback.format_exc())


def monitorar(pagina, url):
    """Detecta o envio (POST ao mesmo servidor depois de anexar) e avisa: faixa na própria página + arquivo-marcador
    que o app lê. Só observa — nunca clica nem envia nada."""
    host = urlparse(url).netloc
    estado = {"ok": None, "status": None}

    def ao_responder(resp):
        try:
            rq = resp.request
            if rq.method != "POST" or urlparse(resp.url).netloc != host:
                return
            if rq.resource_type not in ("document", "xhr", "fetch"):
                return
            estado["ok"], estado["status"] = resp.status < 400, resp.status
            _log(f"envio detectado: POST {resp.url} -> {resp.status}")
            _marcar(estado["ok"], resp.status)
            mostrar_banner(pagina, estado["ok"], resp.status)
        except Exception:
            _log("monitorar: " + traceback.format_exc())

    def recarregou(*_a):
        if estado["ok"] is not None:                    # o envio recarregou a página: recoloca a faixa
            mostrar_banner(pagina, estado["ok"], estado["status"])

    pagina.on("response", ao_responder)
    pagina.on("domcontentloaded", recarregou)


def _log(msg):
    try:
        pasta = os.path.dirname(_pasta_perfil())
        os.makedirs(pasta, exist_ok=True)
        with open(os.path.join(pasta, "envio_intranet.log"), "a", encoding="utf-8") as f:
            f.write(msg.rstrip() + "\n")
    except Exception:
        pass


def modo_manual(caminho, url):
    """Plano B: página no navegador padrão + planilha selecionada no Explorer + caminho na área de transferência."""
    try:
        if sys.platform == "win32":
            subprocess.run(["clip"], input=os.path.normpath(caminho).encode("utf-16-le"), check=False)
            subprocess.Popen(f'explorer /select,"{os.path.normpath(caminho)}"')
    except Exception:
        _log(traceback.format_exc())
    webbrowser.open(url)


def abrir_navegador(p, pasta_perfil, canais=("msedge", "chrome", None)):
    """Abre o navegador com perfil persistente. Devolve o contexto."""
    os.makedirs(pasta_perfil, exist_ok=True)
    ultimo = None
    for canal in canais:
        try:
            kw = dict(headless=False, no_viewport=True, args=["--start-maximized"])
            if canal:
                kw["channel"] = canal
            return p.chromium.launch_persistent_context(pasta_perfil, **kw)
        except Exception as e:                      # canal não instalado: tenta o próximo
            ultimo = e
    raise ultimo


def anexar(p, caminho, url, pasta_perfil=None, canais=("msedge", "chrome", None)):
    """Abre a página e anexa a planilha. Devolve (contexto, página). Não envia nada."""
    ctx = abrir_navegador(p, pasta_perfil or _pasta_perfil(), canais)
    pagina = ctx.pages[0] if ctx.pages else ctx.new_page()
    pagina.goto(url)
    campo = pagina.locator(SELETOR_ARQUIVO).first
    campo.wait_for(state="attached", timeout=ESPERA_CAMPO_MS)
    campo.set_input_files(caminho)
    return ctx, pagina


def main(argv):
    if len(argv) < 3:
        print("uso: envio_intranet.py <planilha.xlsx> <url>")
        return 2
    caminho, url = argv[1], argv[2]
    if not os.path.isfile(caminho):
        print(f"planilha não encontrada: {caminho}")
        return 2
    try:
        from playwright.sync_api import sync_playwright
    except Exception:
        _log("playwright não instalado — modo manual")
        modo_manual(caminho, url)
        return 3
    anexou = False
    try:
        with sync_playwright() as p:
            ctx, _pagina = anexar(p, caminho, url)
            anexou = True
            _log(f"planilha anexada: {caminho}")
            try:
                os.remove(caminho_marcador())           # limpa aviso de envio anterior
            except Exception:
                pass
            monitorar(_pagina, url)
            ctx.wait_for_event("close", timeout=0)      # fica aberto até a pessoa fechar o navegador
        return 0
    except Exception:
        _log("falha ao anexar automaticamente:\n" + traceback.format_exc())
        if anexou:                                      # já anexou; o erro foi só ao fechar o navegador
            return 0
        modo_manual(caminho, url)
        return 4


if __name__ == "__main__":
    sys.exit(main(sys.argv))
