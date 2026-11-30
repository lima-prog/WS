# -*- coding: utf-8 -*-
"""
Preparação do processo do Roteirizador quando ele é aberto DENTRO do unificador
(variável de ambiente PPCP_EMBUTIDO=1, definida por desktop/externo_embutido.py).

O script do roteirizador só ganhou o parâmetro `modo` (roteirizador/ordens). Aqui só se faz, antes dele rodar:
  1. DPI: o Windows só aceita janela-filha entre processos com a MESMA "consciência de DPI".
     O unificador (Qt) é "por monitor" (2); o roteirizador chama SetProcessDpiAwareness(1) sozinho.
     Então, se o unificador for por monitor, travamos o mesmo modo aqui antes (a chamada do
     script depois é ignorada pelo Windows, sem erro).
  2. a janela do Tk nasce TRANSPARENTE (alpha 0) e só aparece quando já foi encaixada (ou após
     12 s, por segurança) — evita ela "piscar" solta na tela antes de entrar na janela do unificador.
Qualquer falha aqui é ignorada: o roteirizador abre normalmente.
"""
import os
import time


def _dpi():
    try:
        import ctypes
        nivel = os.environ.get("PPCP_DPI")
        if nivel == "2":
            try:
                ctypes.windll.user32.SetProcessDpiAwarenessContext(ctypes.c_void_p(-4))   # per-monitor v2
            except Exception:
                ctypes.windll.shcore.SetProcessDpiAwareness(2)
    except Exception:
        pass


def _transparente_ate_encaixar():
    import ctypes
    import tkinter as tk
    original = tk.Tk.__init__
    user32 = ctypes.windll.user32
    user32.GetParent.restype = ctypes.c_void_p
    user32.GetParent.argtypes = [ctypes.c_void_p]

    def init(self, *a, **k):
        original(self, *a, **k)
        try:
            self.attributes("-alpha", 0.0)
        except Exception:
            return
        t0 = time.time()

        def checar():
            try:
                moldura = int(self.wm_frame(), 16)
                if (moldura and user32.GetParent(moldura)) or time.time() - t0 > 12:
                    self.attributes("-alpha", 1.0)
                    return
            except Exception:
                try:
                    self.attributes("-alpha", 1.0)
                except Exception:
                    pass
                return
            self.after(60, checar)
        self.after(60, checar)
    tk.Tk.__init__ = init


def proteger():
    """O Roteirizador / Relatório de Ordens (Tkinter) roda como processo à parte, SEM console: qualquer erro sumia
    sem deixar rastro (e o programa 'fechava sozinho'). Aqui ele passa a gravar no MESMO log do unificador: erros
    não tratados, erros dentro de botões/eventos do Tk (o programa continua aberto, como sempre) e quedas nativas
    (faulthandler). Qualquer falha aqui é ignorada."""
    try:
        import sys
        import threading
        from nucleo.logging_config import registrar_erro_fatal, LOG_PATH

        for _nome in ("stdout", "stderr"):                 # sem console o print() pode falhar (ou não aceitar emoji)
            _f = getattr(sys, _nome, None)
            try:
                _f.reconfigure(encoding="utf-8", errors="replace")
                _f.write("")
            except Exception:
                try:
                    setattr(sys, _nome, open(os.devnull, "w", encoding="utf-8"))
                except Exception:
                    pass

        def gancho(tipo, valor, tb):
            if issubclass(tipo, KeyboardInterrupt):
                return
            registrar_erro_fatal("ERRO NO ROTEIRIZADOR / RELATÓRIO DE ORDENS (não tratado)", (tipo, valor, tb))
        sys.excepthook = gancho

        def gancho_thread(args):
            if args.exc_type is SystemExit:
                return
            registrar_erro_fatal("ERRO EM THREAD DO ROTEIRIZADOR", (args.exc_type, args.exc_value, args.exc_traceback))
        threading.excepthook = gancho_thread

        try:
            import tkinter as tk

            def erro_callback(self, exc, val, tb):
                registrar_erro_fatal("ERRO NUM BOTÃO/EVENTO DO ROTEIRIZADOR (o programa continua aberto)", (exc, val, tb))
            tk.Tk.report_callback_exception = erro_callback
        except Exception:
            pass
        try:
            import faulthandler
            global _arq_falha
            _arq_falha = open(LOG_PATH, "a", encoding="utf-8")
            faulthandler.enable(file=_arq_falha, all_threads=True)
        except Exception:
            pass
    except Exception:
        pass


_arq_falha = None


def preparar():
    try:
        _dpi()
    except Exception:
        pass
    try:
        _transparente_ate_encaixar()
    except Exception:
        pass
