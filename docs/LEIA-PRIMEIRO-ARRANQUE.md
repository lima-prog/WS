# ⚠️ LEIA PRIMEIRO — ARRANQUE DO CLAUDE DA EMPRESA (SISTEMA PPCPM)

> Para o **Claude da empresa** que vai assumir o SISTEMA PPCPM do Grupo Projeart.
> Dono: **Wadson Lima (PCP)**. Situação na passagem: **Versão 412 (HTML) · pacote Python 110**.
> Faça **na ordem**. Não pule passos. Em dúvida, pergunte ao Wadson — nunca adivinhe.

---

## O QUE É ISTO
Você está assumindo um sistema de produção REAL, usado todo dia pelo PCP. É **um sistema só** com duas faces sempre iguais:
- **HTML** (navegador, Vercel) — a fonte é o `index.html`.
- **Python instalado** (PC/rede) — é **gerado** do `index.html` por `python/gerar_python.py`.

**REGRA DE OURO:** toda mudança é feita **UMA VEZ** no `index.html`. **Nunca** edite o Python gerado (`python/ppcpm/gerado/`) à mão — ele sai do `index.html`. Módulos Python que **não** são gerados (`app.py`, `validador_fluxos_ppcp.py`, `ponte_focco.py`, `atualizador.py`, etc.) são editados direto e **exigem subir o pacote**.

---

## PASSO 0 — Confira o ambiente ANTES de mexer (checklist)
Marque cada item. Se algum falhar, avise o Wadson e **não comece** até resolver.
- [ ] Acesso de **git** ao repositório `lima-prog/WS` (branch `main`) — conseguir `git pull` e `git push`.
- [ ] Ferramentas de linha de comando: `git`, `gh` (GitHub CLI), `python3` com `openpyxl`, `pytest` e `playwright` (para os prints).
- [ ] Acesso à pasta de rede **X:** (`\\172.25.0.7\fileserver`), em especial `X:\WADSON  LIMA\05  -  MAPA  DO  APP\`.
- [ ] Acesso ao **pro-consulta / Focco** (servidor `172.25.0.16:8011`) — só se for puxar relatórios do Focco.
- [ ] Acesso ao projeto **Supabase** `zlbgiodxpywrqapjlldg` — só se for mexer em banco (login/usuários/fila do Focco).
- [ ] Você NÃO vai usar **PowerShell** em nada (o Bitdefender da empresa bloqueia).

---

## PASSO 1 — Pegue o código
**Opção A (recomendada):** clonar o repositório.
```
git clone https://github.com/lima-prog/WS.git
cd WS
git pull            # sempre antes de qualquer mudança
```
**Opção B (garantia/offline):** nesta mesma pasta há `CODIGO-SNAPSHOT-V412.zip` — é uma cópia congelada do código na V412. Use só se não tiver acesso ao git; mesmo assim, para publicar você precisa do repositório.

---

## PASSO 2 — Leia o handoff INTEIRO
Abra e leia por completo (está nesta pasta e também em `docs/HANDOFF-SISTEMA-PPCPM.md` no repo):
**`HANDOFF-SISTEMA-PPCPM.md`** — tem a orientação, o mapa das abas, as regras, o histórico V110→V412 e os anexos.

---

## PASSO 3 — Como o código é organizado (entenda antes de mexer)
- Cada aba do menu = um bloco `<script type="text/plain" id="src-pgN">` no `index.html`. Lista oficial: `const PROG=[…]`.
- Abas de **Produção** (pg2, pg4, pg5, pg7, pg23…) rodam por um "Qt falso" (`python/ppcpm/producao/qtfalso.py`) executando `validador_fluxos_ppcp.py`; widgets por `data-w`, métodos Python por `data-m`; `window.PR.chamar(metodo,args)` chama o Python.
- O app instalado serve a tela de `python/ppcpm/gerado/` (montado por `app.py`). Mudança **só de HTML** chega pelo `atualizar_html` (regenera `gerado`) **sem** subir pacote nem reiniciar. Mudança em módulo Python precisa **subir pacote** → o PC reinicia sozinho.

---

## PASSO 4 — Como publicar uma versão (faça EXATAMENTE assim)
1. `git pull` (outra sessão/app da rede pode ter publicado — **NUNCA** volte número de versão).
2. Mude no `index.html`. Suba `VERSAO` no `index.html` e em `versao.json`. Se mudou Python não-gerado, suba `pacote` nos **DOIS** `versao_python.json` (raiz e `python/`).
3. `cd python && python3 gerar_python.py` → tem que dizer **"remontagem IDÊNTICA"**. Se não disser, PARE e conserte.
4. `python3 -m pytest -q` → tudo passando (hoje: 14 passed, 1 skipped). Inclui `test_compila_tudo.py` (compila tudo e importa o `app.py`).
5. Confira a tela mudada com **print** (Playwright, renderizando o iframe composto: `src-pgN` + `TEMA_BOT` + `TEMA_QUADROS`).
6. Commit **"VNNN: o que mudou"**, `git push`, e espere o CI/Vercel ficar `success`:
   `gh api repos/lima-prog/ws/commits/main/status --jq .state` até dar `success`.
7. Atualize o mapa: nova entrada em `docs/mapa/04_HISTORICO_DE_VERSOES.md`; regra nova → `docs/mapa/03_REGRAS_E_PADROES.md`; commit `docs(mapa): VNNN`; copie para `X:\WADSON  LIMA\05  -  MAPA  DO  APP\01  -  MEMORIA  DO  SISTEMA\`.
8. Responda ao Wadson em **português**; se o pedido veio com print, devolva **print do resultado**.

> **Assinatura do commit:** use a SUA (não a de outra sessão). Formato:
> `Co-Authored-By: <seu modelo> <noreply@anthropic.com>` + `Claude-Session: <URL da sua sessão>`.

---

## ARMADILHAS JÁ DESCOBERTAS (não repita — custaram versões)
- **CSS por ID vence classe:** as abas internas da Comparação PCT (pg15) são estilizadas pelo bloco `#grAbas button{...!important}`. Editar só `.gr-abas button` (classe) **não tem efeito**. Mexa no bloco `#grAbas`. (V412)
- **Troca de texto no código:** sempre confira que o trecho aparece **UMA vez só** (`assert count==1`); nunca `replace` solto. Há **duas cópias** de alguns blocos de pg15 (documento principal e `src-pg15`) — às vezes troque as duas.
- **Leia planilha pelo NOME das colunas, não por posição:** a aba "ROTEIRIZAÇÃO FOCCO" pode ter cabeçalho fora da 1ª linha (linha 6) e ORDEM na 4ª coluna. (V409)
- **Planilha PCT com abas extras na frente** (ex.: "AVISOS ROTEIRIZAÇÃO"): ao achar a aba de dados, normalize acento/caixa, prefira a que tem `ROTEIRIZ`+`FOCCO` e **exclua** a de `AVISO`. (V408)
- **Erro de sintaxe quebra o app instalado** (ele não abre e não se atualiza). Rode o pytest ANTES de publicar. (V400)
- **A tela nunca recarrega** sem confirmar que o servidor local respondeu (`__recarregarSeguro`).
- Dentro de `src-pgN`, feche script escrevendo `<\/script>`.

---

## SEGURANÇA (nunca faça)
- **Nunca** use PowerShell; **nunca** peça para desligar o antivírus. Instalar/abrir é por `.bat` e Python.
- APIs de arquivo só no próprio PC (`127.0.0.1` + cabeçalho `X-PPCPM:1` + conferência do Host). Quem acessa pela rede (`--rede`) **não** vê os arquivos do Wadson.
- Não digite nem copie senhas/chaves pelo usuário. O repositório é **PÚBLICO** → **nunca** ponha credencial no código.
- **Avise o Wadson a cada mudança feita dentro do app da rede.**
- pro-consulta: cada pessoa só alcança as bases liberadas. Em negação, mande falar com a TI — **não** contorne por outro perfil.

---

## O QUE CONFIRMAR ANTES DE COMEÇAR (responda ao Wadson)
1. "Li o HANDOFF inteiro."
2. "Entendi a regra de ouro: toda mudança no `index.html`; o Python é gerado dele."
3. "Entendi a rotina de publicar (git pull → versão → gerar_python → pytest → print → commit → CI → mapa → X:)."
4. "Meu ambiente passou no checklist do PASSO 0 (ou: falta X, preciso de acesso)."

Só depois disso, comece a atender os pedidos. Sem pressa, sem adivinhar. **Muda só o agente de IA — o Claude continua o mesmo e o sistema também.**
