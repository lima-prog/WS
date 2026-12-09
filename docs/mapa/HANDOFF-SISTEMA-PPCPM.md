# PASSAGEM DO SISTEMA PPCPM — PARA O CLAUDE DA EMPRESA
> Documento de transferência gerado em 09/12/2026. Dono do sistema: **Wadson Lima (PCP — Grupo Projeart)**.
> Objetivo: outro Claude (dentro do servidor da empresa) assumir o SISTEMA PPCPM **sem perder nada** — lógica, estilo, regras e rotina.
> Situação ao gerar: **Versão 412 (HTML) · pacote Python 110**.

---

## 0. LEIA PRIMEIRO (orientação para o novo Claude)

Você está assumindo o **SISTEMA PPCPM** (PCP do Grupo Projeart). É **um sistema só** com duas faces sempre iguais:
- **HTML** (navegador, Vercel) — a fonte é o `index.html`.
- **Python instalado** (PC/rede) — é **gerado** do `index.html` por `python/gerar_python.py`.

**Regra de ouro:** toda mudança é feita **uma vez** no `index.html`. Nunca edite o Python gerado à mão — ele sai do `index.html`.
Módulos Python que NÃO são gerados (ex.: `app.py`, `validador_fluxos_ppcp.py`, `ponte_focco.py`, `atualizador.py`) são editados direto e exigem subir o **pacote**.

### Como o código está organizado
- Cada aba do menu é um bloco `<script type="text/plain" id="src-pgN">` dentro do `index.html`. Lista oficial: `const PROG=[…]`.
- As abas de **Produção** (pg2, pg4, pg5, pg7, pg23…) rodam por um "Qt falso" (`python/ppcpm/producao/qtfalso.py`) executando o motor `validador_fluxos_ppcp.py`; widgets ligados por `data-w`, métodos Python por `data-m`; `window.PR.chamar(metodo,args)` chama um método Python.
- O app instalado serve a tela a partir de `python/ppcpm/gerado/` (montado por `app.py`). Mudança **só de HTML** chega pelo `atualizar_html` (regenera `gerado`) **sem** subir pacote nem reiniciar. Mudança em módulo Python precisa subir **pacote** → o PC reinicia sozinho.

### ⚠️ Armadilhas já descobertas (não repita)
- **Especificidade de CSS por ID:** as abas internas da Comparação PCT (pg15) são estilizadas pelo bloco **`#grAbas button{...!important}`** (seletor de ID). Editar só `.gr-abas button` (classe) **não tem efeito** — o ID vence. (descoberto na V412)
- **Trocar texto no código:** sempre conferir que o trecho aparece **uma vez só** (`assert count==1`); nunca `replace` solto. Há **duas cópias** de alguns blocos de pg15 (a do documento principal e a de `src-pg15`) — às vezes é preciso trocar as duas.
- **Leitura de planilha por nome, não por posição:** a aba "ROTEIRIZAÇÃO FOCCO" pode ter cabeçalho fora da 1ª linha (linha 6) e colunas em posições diferentes (ORDEM na 4ª). Achar cabeçalho e colunas **pelo nome**, não por índice fixo. (V409)
- **Planilha PCT com abas extras na frente** (ex.: "AVISOS ROTEIRIZAÇÃO"): ao procurar a aba de dados, normalizar acento/caixa, preferir a aba com `ROTEIRIZ`+`FOCCO` e **excluir** a de `AVISO`. (V408)
- **Erros de sintaxe quebram o app instalado** (ele não abre e não consegue se atualizar). Por isso `test_compila_tudo.py` compila tudo e importa o `app.py`; rodar pytest **antes** de publicar. (V400)
- **A tela nunca recarrega sem confirmar** que o servidor local respondeu (`__recarregarSeguro`).

### Rotina de publicação (faça exatamente assim)
1. `git pull` primeiro (outra sessão/app da rede pode ter publicado — **nunca** voltar número de versão).
2. Mudar no `index.html`. Subir `VERSAO` no `index.html` e em `versao.json`. Se mudou Python não-gerado, subir `pacote` nos **dois** `versao_python.json` (raiz e `python/`).
3. `cd python && python3 gerar_python.py` → tem que dizer **"remontagem IDÊNTICA"**.
4. `python3 -m pytest -q` → tudo passando (hoje: 14 passed, 1 skipped).
5. Conferir a tela mudada com print (Playwright renderizando o iframe composto: `src-pgN` + `TEMA_BOT` + `TEMA_QUADROS`).
6. Commit **"VNNN: o que mudou"**, `git push`, esperar o CI/Vercel ficar `success` (`gh api repos/lima-prog/ws/commits/main/status --jq .state` até `success`).
7. Atualizar o mapa: nova entrada em `docs/mapa/04_HISTORICO_DE_VERSOES.md`; regra nova → `03_REGRAS_E_PADROES.md`; commit `docs(mapa): VNNN`; copiar para `X:\WADSON  LIMA\05  -  MAPA  DO  APP\01  -  MEMORIA  DO  SISTEMA\`.
8. Responder em **português**; se o pedido veio com print, devolver print do resultado.

> **Assinatura do commit:** cada sessão usa a sua. Formato: `Co-Authored-By: <modelo do Claude> <noreply@anthropic.com>` + `Claude-Session: <URL da sessão>`. **Não** copie a URL/modelo desta sessão — use os seus.

### Onde fica cada coisa (acessos)
- **GitHub:** `lima-prog/WS` (público), branch `main`. Cada versão = 1 commit.
- **Vercel:** `sistemaoperacional-grupoprojeartv92.vercel.app` (publica sozinho a cada push).
- **Supabase:** projeto `zlbgiodxpywrqapjlldg` (login/usuários, Tela inicial, `focco_relatorios`, `focco_auditoria`).
- **PC instalado:** `C:\Users\<usuário>\SISTEMA-PPCPM` (atalho "SISTEMA - PPCPM").
- **Mapa (rede):** `X:\WADSON  LIMA\05  -  MAPA  DO  APP\01  -  MEMORIA  DO  SISTEMA`.
- **pro-consulta (Focco):** MCP local (servidor `172.25.0.16:8011`) — cada pessoa só alcança as bases liberadas; em negação, falar com a TI, **não** contornar por outro perfil.

### Restrições fixas (segurança — valem sempre)
- **Nunca** usar PowerShell (o Bitdefender da empresa bloqueia); instalar/abrir é por `.bat` e Python. **Nunca** pedir para desligar o antivírus.
- APIs de arquivo só no próprio PC (`127.0.0.1` + cabeçalho `X-PPCPM:1` + conferência do Host). Quem acessa pela rede (`--rede`) **não** vê os arquivos do Wadson.
- Claude não digita nem copia senhas/chaves. O repositório é **público** → nunca pôr credencial no código.
- Avisar o Wadson a cada mudança feita dentro do app da rede.

---

## 1. Resumo do que foi feito nesta sessão (V387 → V412)
As entradas completas estão no histórico abaixo (seção 04). Em resumo, nesta leva:
- **pg15 (Gerenciamento de roteiro - ERP / Comparação PCT):** botão "Buscar relatório" (Situação das Ordens), aviso detalhado + cópia na Downloads, correção do traço obra-trecho, conferência com o Focco; **leitura da planilha PCT corrigida** para achar a aba "ROTEIRIZAÇÃO FOCCO" com "AVISOS" na frente (V408) e ler cabeçalho/colunas por nome (V409); **abas internas no tema dos botões** (V410→V412, corrigido no bloco `#grAbas`).
- **pg13 (Gerar relatórios das ordens):** "Buscar Pasta/relatório" por pacote (Liberadas x Demandas), tirando filtros, cópia na Downloads.
- **pg23 (Centro de Serviço):** "Buscar Pasta" por lote (acha a pasta do LOTE em X:, salva PDFs na raiz do LOTE), Atualizar zera tudo no Python, leitura das ordens de Centro de Serviço corrigida (setor vindo do OF-TRECHO), avisos das abas ajustáveis.
- **Privacidade:** cada usuário só vê as próprias consultas; auditoria em `focco_auditoria` (RLS próprio+admin).
- **Estabilidade:** fim do "erro 127.0.0.1" após atualizar (`test_compila_tudo.py` + `__recarregarSeguro`), mensagens traduzidas.

---


<!-- ========== 00_INDICE ========== -->

# MAPA DO SISTEMA PPCPM — Índice (comece por aqui)

> Memória organizada de tudo que foi criado e melhorado no **SISTEMA PPCPM** (Grupo Projeart · PCP · Wadson Lima).
> Situação deste mapa: **Versão 280 (HTML) / pacote Python 57 — 26/11/2026**.
> Cada arquivo é curto e trata de um assunto só: abra **só o que precisar** (economiza tempo e tokens).

## Onde está cada coisa

| Arquivo | O que tem | Quando abrir |
|---|---|---|
| `01_VISAO_GERAL.md` | O que é o sistema, as 2 versões (HTML e Python), onde fica o código, publicação, banco, pastas | Para entender ou explicar o sistema |
| `02_MAPA_DAS_ABAS.md` | Todas as abas do menu: o que fazem, onde está o código, regras de cada uma | Antes de mexer numa aba |
| `03_REGRAS_E_PADROES.md` | Regras fixas (segurança, visual, rotina de versão, Planilha Base, nomes de arquivo) | Antes de qualquer mudança |
| `04_HISTORICO_DE_VERSOES.md` | Lista de todas as versões publicadas (V110 → V280), por data | Para achar quando/como algo mudou |
| `05_PROCURAR_E_RESTAURAR.md` | Como achar algo rápido e como voltar uma versão/arquivo | Quando algo quebrar ou sumir |

## Atalhos de busca (Ctrl+F no arquivo certo)

| Procurando… | Abra | Busque por |
|---|---|---|
| Uma aba (ex.: Etiquetas) | 02 | o nome da aba |
| Quando algo mudou | 04 | palavra-chave ou `V2xx` |
| Regras da Planilha Base | 03 | `PLANILHA BASE` |
| Como publicar versão nova | 03 | `ROTINA` |
| Voltar uma versão | 05 | `VOLTAR` |

## Regra de ouro (para pessoa ou Claude)

1. Toda mudança é feita **uma vez** no `index.html`; o Python é **gerado** dele (`gerar_python.py`).
2. Toda versão nova: subir número, testar, publicar e **acrescentar 1 linha** no `04_HISTORICO_DE_VERSOES.md` (ou regenerar pelo Git).
3. Regra nova combinada com o Wadson → escrever no `03_REGRAS_E_PADROES.md`.

## Onde este mapa fica guardado

- **PC / rede:** `X:\WADSON  LIMA\05  -  MAPA  DO  APP\01  -  MEMORIA  DO  SISTEMA`
- **Dentro do sistema (GitHub):** pasta `docs/mapa/` do repositório `lima-prog/WS`
- **Projeto no Claude:** "SISTEMA PCPM - PROJEART" → `claude/MAPA-SISTEMA-PPCPM.md` (resumo)


<!-- ========== 01_VISAO_GERAL ========== -->

# 01 — Visão geral do SISTEMA PPCPM

## O que é
Sistema operacional de **PCP (Planejamento e Controle da Produção)** do **Grupo Projeart** (indústria metalúrgica).
Dono e quem pede as mudanças: **Wadson Lima (PCP)**. Reúne num lugar só as ferramentas do PCP: análise de DBF × FOCCO,
geração da Planilha Base, roteiros, impressões, etiquetas Zebra, engenharia (PDF/3D) e os apps de DXF da Preparação fábrica.

## As duas versões (sempre iguais na tela)

| | HTML (navegador) | Python (instalado no PC) |
|---|---|---|
| Onde roda | Vercel: `sistemaoperacional-grupoprojeartv92.vercel.app` | `C:\Users\<usuário>\SISTEMA-PPCPM` (atalho **SISTEMA - PPCPM** na área de trabalho) |
| De onde vem | `index.html` (fonte única) | Gerado do `index.html` por `python/gerar_python.py` + módulos `python/ppcpm/` |
| Atualiza | Sozinho a cada envio ao GitHub | Sozinho: confere a cada 1 min e avisa "Atualização obrigatória" |
| Número | `VERSAO` (ex.: Versão 280) | `pacote` (ex.: 57) em `versao_python.json` |
| O que só ele faz | — | Ler/gravar arquivos do PC e da rede, Excel (COM), Zebra pelo cabo, apps DXF, Base Preenchida |

## Código e publicação
- **GitHub:** `lima-prog/WS` (público), branch `main`. Cada versão = 1 commit "VNNN: …".
- **Vercel** publica o HTML sozinho após cada envio.
- **Supabase** (projeto `zlbgiodxpywrqapjlldg`): login/cadastro, usuários e administradores, dados da Tela inicial
  (`pacotes_impressao`: lote, of_trecho, impresso, revisão, observação), alterações de lote, configurações compartilhadas.

## Estrutura de pastas (repositório)
```
index.html                 ← FONTE ÚNICA (todas as abas: blocos <script type="text/plain" id="src-pgN">)
versao.json                ← versão do HTML
versao_python.json         ← pacote do Python (há uma cópia em python/)
docs/                      ← documentos (requisitos + este mapa em docs/mapa/)
python/
  app.py                   ← servidor local (127.0.0.1) + rotas /api/...
  gerar_python.py          ← gera python/ppcpm/gerado/ a partir do index.html (tem que dar "remontagem IDÊNTICA")
  ABRIR_SISTEMA.bat / INSTALAR.bat / INSTALAR_BIBLIOTECAS.bat / VERIFICAR_SISTEMA.bat
  ppcpm/
    producao/              ← Agrupador | Base (motor.py + qtfalso.py rodam validador_fluxos_ppcp.py)
      base_fixa/           ← BASE_PPCPM_Programação-Fábrica_rev.22_PCT.xlsx + REGRAS_GERACAO_BASE.md
      lantek_ska/          ← modelo LANTEK_SKA rev.02 (.xlsb)
      validador_fluxos/    ← validador_fluxos_ppcp.py (gera a Base pelo Excel), ska_lantek.py
    fabrica_*.py           ← backends dos 7 apps da Preparação fábrica (rot, ren, cam, esp, cor, vis, aud)
    zebra.py               ← impressão de etiquetas
    atualizador.py, instalacao.py, arquivos_pc.py …
  dados_locais/            ← dados de trabalho do PC (ex.: cópia local da LANTEK_SKA)
  testes/                  ← pytest (13 testes)
```

## Caminhos fixos usados pelo sistema
- **Base fixa:** dentro do sistema (`producao/base_fixa`), rev.22.
- **Pastas raiz das obras (fixas):**
  `G:\.shortcut-targets-by-id\1ZwSq5uhu8VPwI99yMC0iAhkM3Ep2MZB1\LIBERACOES\LIBERAÇÕES FOCCO` e
  `\\172.25.0.7\lib-eng\LIBERAÇÕES ENGENHARIA` (o sistema avisa se o PC não acessa).
- **Base gerada:** pasta **Downloads** do usuário, nome `PPCPM_Programação-Fábrica_Sistema.ppcpm_LOTE_<lote>_<aammdd>.xlsx`.
- **LANTEK_SKA:** no Google Drive (G:) se existir; senão cópia em `python/dados_locais/producao/lantek_ska/`.

## Documentos relacionados
- `docs/REQUISITOS_FLUXO_DE_TRABALHO.md` — guia detalhado do fluxo de trabalho e padrão visual (V256).
- Projeto Claude: `claude/SISTEMA-PPCPM-como-publicar-versoes.md`.

## Pastas de trabalho do Wadson (conectadas ao Claude em 26/11/2026)
> Pastas que ele usa para fazer o sistema acontecer. G: = Google Drive (atalhos compartilhados); X: = unidade de rede.

| Pasta | Para que serve |
|---|---|
| `X:\` (inteiro) e `X:\WADSON  LIMA` | Área do Wadson: 00 Versões · 01 Planilhas para teste · 02 Cópias do sistema · 03 VS Code · 04 Instalador Python · 05 Mapa do app |
| `X:\WADSON  LIMA\05  -  MAPA  DO  APP\01  -  MEMORIA  DO  SISTEMA` | **Este mapa** |
| `X:\10. Programação Fábrica\16. Programação- Maquina -Lantek- 2026` | Programação das máquinas Lantek 2026 |
| `G:\…\1QJ57NfcTjhvbinkho-hL7zV2UPrjgZ4d\PCP-REDE\PPCPM` | Pasta raiz do PCP na rede (PCP-REDE) |
| `…\PPCPM\08. Base Dados Relatórios\03. LANTEK_SKA-REPORT_REL-ANALISE-NESTINGS` | Planilha LANTEK_SKA (atualizada pelo Agrupador) |
| `…\PPCPM\10. Programação Fábrica\06. Programação Preparação` | Programação da Preparação |
| `…\PPCPM\18. FOCCO ERP\04. GO LIVE\02. Validação Peso LIC x POSIÇÕES` | Validação de peso (Análise DBF × FOCCO) |
| `…\PPCPM\23. CONTROLE DE PACOTES` | Controle de pacotes (Tela inicial) |
| `…\PPCPM\24. Controle de Impressões por Pacote` | Controle de impressões por pacote |
| `…\PPCPM\1001 - Diego` | Pasta do Diego |
| `G:\…\1ZwSq5uhu8VPwI99yMC0iAhkM3Ep2MZB1\LIBERACOES` | Liberações (pasta raiz das obras: LIBERAÇÕES FOCCO) |
| `C:\Users\wadson.lima\Downloads` | Onde cai a Base gerada e os arquivos baixados |
| `C:\Users\wadson.lima\Documents` · `Pictures` · `Videos` | Documentos, prints e vídeos de explicação |
| `C:\Users\wadson.lima\Desktop\DXF` | Arquivos DXF (apps da Preparação fábrica) |


<!-- ========== 02_MAPA_DAS_ABAS ========== -->

# 02 — Mapa das abas (menu do sistema)

> Código de cada aba: no `index.html`, bloco `<script type="text/plain" id="src-pgN">`. Lista oficial: `const PROG=[…]` no `index.html`.
> "Py" = parte que só roda no sistema instalado (Python).

## TELA INICIAL
Ligada à **PLANILHA DE CONTROLE DE PACOTES ENTREGUES.xlsx** (aba LIBERAÇÃO DE PCTS).
- Pacote atual (filtro), % impresso, total realizado; tabela **Pacote para revisão** (OF-trecho, ano-semana, peso, status Impressa/Pendente, Revisão, **Observação editável** — fica no Supabase, não mexe na planilha).
- Pesquisar obra (uma ou várias), Selecionar todos, Obras para validar (pacote 9999).
- **Alteração de LOTE** (janela própria) para mover obras revisadas de lote.
- **Blocos de notas** próprio (abas, salvar .txt, localizar, zoom) com **Listar PCT**: lê o print do pacote (OCR Tesseract.js)
  e cria blocos OBRA / DBF / Nº PEDIDO / LIBERAÇÃO FOCCO | OTM. Desde V279 confere com as OF-TRECHO da planilha (corrige 2170-22-01 → 2170-2-01).

## Produção
| Aba | id | O que faz |
|---|---|---|
| **Agrupador \| Base** | pg2 | Junta DBFs das obras + Relatório de Fluxos + FOCCO ERP + relatório SKA e **gera a Planilha Base Preenchida** (Py, Excel). Base fixa rev.22 dentro do sistema; pastas raiz fixas com aviso de acesso; **Listar PCT** ao lado de Obra(s); LANTEK_SKA atualizada sozinha (com relógio do tempo); saída em Downloads. Regras da Base: ver 03 › PLANILHA BASE. Motor: `producao/motor.py` + `qtfalso.py` executando `validador_fluxos_ppcp.py` (widgets ligados por `data-w`, métodos por `data-m`). |
| Roteirização produção | pg3 | Barra de roteirização (inclui Terça Z), "Últimos usados". |
| Impressão Casada - ERP | pg4 | Impressão casada; pendências Lantek por posição + obra + lote. |
| Impressão Casada \| Multi obra | pg5 | Mesma lógica para várias obras; botão ATUALIZAR zera a tela. |
| Impressão Grupo - LIC | pg6 | Impressão por grupo LIC. |
| Impressão - FLUXO 04 | pg7 | Impressão do fluxo 04. |
| Impressão - Centro de Serviço | pg23 | (V306, do app da rede) PDF do pacote + relatório de Ordens x Fluxos → ordens do setor CENTRO DE SERVIÇO por desenho (aba BASE DE DADOS) e espessura, sem misturar desenhos; PDF ou um por obra (Py, métodos `_csc_*`). |

## Processo de validação
| Aba | id | O que faz |
|---|---|---|
| Análise da DBF X Focco - ERP | pg1 | Compara DBF × relatório FOCCO; nome do arquivo de saída se atualiza a cada Analisar: `Validação-peso__OF-<of-trecho>___ SISTEMA - PPCPM__<data>`. |

## Gerenciador de Roteiros
| Aba | id | O que faz |
|---|---|---|
| Gerar relatórios das ordens | pg13 | Relatório de Ordens x Fluxos a partir do arquivo do Focco. Desde V296, no sistema instalado usa o código Python do app da rede (regras novas + gráficos); botão "Abrir Excel do relatório" (salvo em Downloads). Desde V301: cartão **DBF das obras** (busca nas pastas raiz fixas, Listar PCT, Adicionar arquivos) → abas CDI_PROG_PCT, CLEBER e DBF AGRUPADAS (`fabrica_rot.ro_dbf_*` + `dbf_ordens.py`). Desde V313–V316 e V329 (01/12, do app da rede): esticador e dobradeira pelo maior comprimento, JOIST/PROJOIST dos trechos 11 e 12 no setor PROJOIST, aba **DET. PCT** e **avisos de roteirização ajustáveis** (abas REGRAS AVISOS e AVISOS ROTEIRIZAÇÃO). |
| Gerenciamento de roteiro - ERP | pg15 | Gerencia roteiros do ERP; regras em massa. Desde V305: aviso ALTERAÇÃO DE ROTEIRO CONCLUÍDA depois do envio no intranet. |
| Alteração de Roteiros | pg10 | Altera roteiros; regras em massa. |

## Área de impressão
| Aba | id | O que faz |
|---|---|---|
| Impressão de Etiquetas | pg12 | Lê `Relatorio_Ordens_Fluxos_LOTE_xxx.xlsx` e imprime direto na **Zebra pelo cabo** (Py). Regras: Preparação obra por obra (máquinas em sequência), Não Preparação obra por obra (setor por setor); **PERFIL L** (L1+L2), **PERFIL L - PROJOIST** (BANZO JOIST), botão **Nomes personalizados** (o usuário cria os seus), **PERFIL U/C**, **PERFIL SOLDADO** (PS_PREP) e **TUBO** (TB_PREP) = 1 etiqueta só por pacote, sem obra; Selecionar impressora; Confirmar impressão (Esc/Enter). V330: o filtro Máquina / Setor mostra quantas obras tem em cada setor do pacote. |
| Engenharia | pg14 | Desenhos PDF de pastas e .zip (zip dentro de zip), busca por obra na pasta da engenharia, **VISUALIZAR 3D** (SHX, furações, legenda, arquivos .CAM). |
| Acesso ao Intranet | pg11 | Acesso/envio para a intranet. |

## Preparação fábrica (7 apps, rodam dentro da aba — Py)
Backends `python/ppcpm/fabrica_{rot,ren,cam,esp,cor,vis,aud}.py`, carregados por `fabrica_apps.py`; rotas `/api/fabrica/<app>/<ação>`.
| App | id | backend |
|---|---|---|
| Roteirizador DXF (Roteirizador, Divergências, Peso por fluxo, Verificador) | pg22 | rot |
| Renomear DXF | pg19 | ren |
| Conversor CAM → DXF | pg20 | cam — abas Conversor · Visualizador CAM · Filtrar / Pesquisar, Cancelar e conferência do DXF (V302) |
| Espelhar DXF | pg17 | esp |
| Corte Inteligente | pg18 | cor — Edições especiais, peça vertical girada, aproveitamento de chapas + Plano de chapas na Downloads (V304); abas **Processar pasta** e **Editar peça** (corte manual de peça avulsa, V336) |
| Visualizador DXF | pg16 | vis — teclas 1–5 = Fluxo 1–4 / LASER (V303) |
| Criar Pasta / Auditoria | pg21 | aud |

## Outros itens do menu
- **Planejamento RNC** (antes Qualidade / RNC).
- **Usuários:** aprovação de cadastro, administradores (o administrador principal libera/tira acesso de administrador).
- **Configurações:** tema claro/escuro, idioma dos avisos (pt/en/es), etc.
- **Login:** e-mail e senha ou **Entrar com Google** (e-mail corporativo cria/ativa o cadastro sozinho); animação de entrada.

## Janelas próprias do sistema
PPCPM - ARQUIVOS (explorador de arquivos do PC, Py), Verificação da instalação, Alteração de LOTE, Blocos de notas, VISUALIZAR 3D —
todas arrastáveis, no tema do sistema, com zoom próprio (Ctrl+rodinha, Ctrl +/−/0).


<!-- ========== 03_REGRAS_E_PADROES ========== -->

# 03 — Regras fixas e padrões (valem para toda mudança)

## SEGURANÇA (obrigatório)
- **Não usar PowerShell em nada** (o Bitdefender da empresa bloqueia). Instalar/abrir é por `.bat` e Python.
- **Nunca** pedir para desligar o antivírus.
- APIs de arquivos só no próprio PC: `127.0.0.1` + cabeçalho `X-PPCPM: 1` + conferência do Host (`_do_proprio_pc()`).
  Quem acessa pela rede (`--rede`) **não** vê os arquivos do Wadson.
- Claude não digita nem copia senhas, chaves ou segredos pelo usuário.
- O repositório GitHub é **público**: o que vai para ele (inclusive planilhas modelo) pode ser baixado por qualquer um.

## ROTINA de cada versão nova
1. Mudar no `index.html` (blocos `src-pgN`; dentro deles escrever `<\/script>`).
2. Subir `VERSAO` no `index.html` e em `versao.json`; se mudou Python não gerado, subir `pacote` nos **dois** `versao_python.json`.
3. `cd python && python3 gerar_python.py` → tem que dizer **"remontagem IDÊNTICA"**.
4. `python3 -m pytest -q` → todos os testes passando.
5. Conferir com prints (Playwright) a tela mudada.
6. Commit **"VNNN: o que mudou"**, enviar ao GitHub e esperar o Vercel ficar `success`.
7. Responder em português; se o pedido veio com print, devolver print do resultado.
8. Acrescentar a versão no `04_HISTORICO_DE_VERSOES.md` (ou regenerar pelo Git).

## PADRÃO VISUAL
- Tema **Azul Projeart + ERP clássico**: faixa/borda azul `#0b3d91`, quadros com faixa de título e borda leve,
  botões cinza-azulado claro (`#f3f5f7 → #d9dee5`, borda `#8f9aa7`) com **letra preta**, cabeçalhos de tabela no tema dos botões.
- Avisos/perguntas: modelo **Modal Azul Projeart** (erro = faixa vermelha), arrastáveis pelo título, teclas Esc/Enter.
- **Arquivo aceito** (todas as abas): fundo verde claro `#f3faf5`, borda `#cfe8d6`, **barra verde à esquerda** `#1e8e3e`, texto escuro em negrito com ✓ (V286).
- Ícones de linha (SVG), sem emoji — inclusive no registro (log), status e avisos de erro de todas as abas (V289 produção, V295 Gerar relatórios); Base fixa = ícone banco de dados com cadeado.
- Cabeçalhos das tabelas com o texto **centralizado** (V295 Gerar relatórios, V298 Impressão de Etiquetas); nos resultados, números centralizados embaixo.
- **Linha selecionada** (V297, todas as tabelas de todas as abas): clicar numa linha marca a linha com faixa azul e borda `#0b3d91` e contorna a célula clicada; setas ↑ ↓ ← → movem a seleção, como no Excel. Não age dentro de campos de texto/listas nem com janela aberta. Código: `window.__selTabela` no `index.html` (ligado em cada aba pelo `telaViva`).
- Sem barra de rolagem de fora; tema claro e escuro; avisos no idioma escolhido (pt/en/es).

## PLANILHA BASE (Agrupador | Base → Gerar Base Preenchida) — sempre assim (V275–V278)
Código: bloco "V275 — REGRAS FIXAS" em `validador_fluxos_ppcp.py`; resumo em `producao/base_fixa/REGRAS_GERACAO_BASE.md`.
1. **DBF:** Classificar (linha 9 = cabeçalho, "Meus dados contêm cabeçalhos", níveis salvos):
   OF-TRECHO A→Z › Nº LIBERAÇÃO A→Z › MARCA A→Z › PAI X FILHO Z→A. Depois recalcular tudo.
2. **Tabelas dinâmicas (DBF até RUPTURA MP):** em **cada** tabela, Alterar Fonte de Dados = `DBF!$A$9:<última coluna><última linha COM DADO>` e Atualizar.
3. **Filtros:** PREP_Lista FLUXO PRD = Fluxo 1–4 e FILTRO TD LISTA MAQ. = X; PREP_Quadro tabela PESO POR BC = FLUXO PRD (Tudo);
   CLEBER = "VP c/ Perfil Lam."; CDI = COMPONENTE LIC, ACESSÓRIOS (vazio), PERFIL LAMINADO (vazio),
   GRUPO LIC = ESCADA, ACESSÓRIOS, VIGA/PILARES/SOLDADOS, ACESSÓRIOS BARRA, ACESSÓRIOS SOLDADOS; + filtros das observações "<<<" do modelo.
4. **PREP_Lista H5** = data do dia.
5. **Nomes e cores das abas:** DBF (mantém) · FOCCO_VISION_NDPCP301 → **FOCCO_VISION_NDPCP399** #ACB9CA · PESO X FLUXO #F4B084 ·
   DET. PCT #66FFFF · PREP_LISTA X MAQ X ORD X TRECHO #666633 · PREP_QUADRO GESTÃO A VISTA #7030A0 · CLEBER_TS x VM x VP x PERFIL #FFD966 ·
   CDI_PROG_PCT #CCFF33 · LT #FF0000 · MARLON_POSIÇÃO_PERFILADEIRA #00CC99 · ELVIS_PERFIL_LAM (sem cor) · RUPTURA MP #FF66FF · BD #3399FF · CALENDÁRIO (mantém).
6. **Quadro de aviso** no fim lista cada atualização com ✔/⚠ (só com Excel instalado).
7. **Nome do arquivo:** `PPCPM_Programação-Fábrica_Sistema.ppcpm_LOTE_<lote>_<aammdd>.xlsx`, salvo em **Downloads**.

## Outras regras combinadas
- **Nomes dos PDFs:** Impressão Casada = `impressao_casada_Sistema.ppcm_<aammdd>.pdf`; Multi obra = `impressao_casada_multiobra_Sistema.ppcm_<aammdd>.pdf` (por obra: `..._obra_<obra>.pdf`) (V288).
- **Versão nova nunca apaga o trabalho** (V287): antes de reiniciar, o sistema espera terminar o que está rodando (até 15 min) e guarda tudo (`python/ppcpm/sessao.py` → `dados_locais/sessao_antes_atualizar.pkl`; tela: `ppcpm_trabalho_antes_atualizar`); depois devolve. Só o usuário apaga (Atualizar / Limpar). Aba nova feita só no HTML com dados na memória: criar `window.__ppcpmSalvar()` / `__ppcpmRestaurar(d)`.
- **Todo arquivo gerado vai para a pasta Downloads** do usuário, em todas as abas e todos os PCs (V282) — nunca ao lado do arquivo de origem. Exceção: apps que organizam arquivos no lugar (Renomear, Espelhar, Corte, Visualizador, Criar Pasta) e o envio fixo do Gerenciamento de roteiro.
- **Filtros da Impressão de Etiquetas em cascata (V318):** escolhido o Pacote, Obra / Etapa / Máquina-Setor só mostram o que existe nele (Obra respeita a Etapa; Máquina-Setor respeita Obra e Etapa).
- **Obras do pacote (V319/V320):** depois do botão DEMANDA/LCT aparece "N obras ao total" do pacote escolhido (conta também as obras que entram nas etiquetas juntadas; o saquinho não conta). Passando o mouse: lista das obras com ✓ nas já impressas.
- **Etiquetas juntadas na importação (V317, uma por pacote, sem obra):** PERFILADEIRA L1 + L2 → **PERFIL L**; PERFILADEIRA U/C → **PERFILADEIRA U/C**; aba PS PREP (setor ARMAÇÃO, COD ITEM PS_PREP) → **PERFIL SOLDADO**; setores JOIST, BANZO JOIST, ACESSÓRIOS JOIST, PERFILADEIRA BANZO JOIST, PERFILADEIRA U JOIST **e** qualquer setor de Não Preparação de trecho terminado em **-11 ou -12** → **OBRAS JOIST** (vence as outras). Código: `grupoAuto` / `ORDEM_AUTO` no bloco `src-pg12`. O antigo filtro PERFIL L - PROJOIST saiu (virou OBRAS JOIST).
- Etiquetas: PERFIL L, **PERFIL L - PROJOIST** (setor PERFILADEIRA BANZO JOIST, V299), PERFIL U/C, PERFIL SOLDADO e TUBO = 1 etiqueta por pacote (mesma lógica). Código: `GRUPOS_SETOR` no bloco `src-pg12`. **Relatório do Focco pelo banco do sistema (V351):** quadro 2 da Análise DBF x Focco: Carregar export do FOCCO…, **Buscar relatório…**, Limpar, **Sincronizar ↻**. Tabela Supabase `public.focco_relatorios` (obra, sub_trecho, status pendente/pronto/vazio/erro, linhas jsonb, qtd_linhas, pedido_por/em, sincronizado_em; RLS só usuário ativo; usuário só grava status pendente).
- **Sincronizar**: o usuário digita obra / sub-trecho (ex.: `1923 14-01`) e o pedido fica pendente.
- **Buscar relatório**: se já sincronizado, monta um .xlsx igual ao "Gera Excel" do Focco e entra no quadro 2 (mesmo caminho da análise); se não, oferece enviar o pedido.
- **Quem puxa do Focco é o Claude**, só quando o administrador (Wadson) escreve **"sincroniza os pedidos"** no chat (não há tarefa agendada; o app não consegue acordar o Claude). Passo a passo: ler `select * from focco_relatorios where status='pendente'`; para cada um rodar no pro-consulta (perfil focco) a consulta do relatório "Relatório de Necessidades Líquidas do Pedido de venda - Comprados" (a mesma do Focco, achada em VFF_ALL_SQLS): `TITENS_COMPL_PDV c, TITENS_PDV ip, TPEDIDOS_VENDA p, TITENS_COMERCIAL cm, TITENS_EMPR e, TITENS_ENGENHARIA en, F3IGI_RETORNA_ESTRUTURA es, TITENS_EMPR e1, TITENS t1, TITENS_ENGENHARIA en1, TMASC_ITEM m1, TITENS_ESTOQUE est, TUNID_MED u` com `c.IS_PAI=0`, `p.NUM_PEDIDO LIKE '<obra>%'`, `F3IGI_RET_CONF(m1.ID,'OBRA')='<obra>'`, `F3IGI_RET_CONF(m1.ID,'SUB_TRECHO')='<sub>'`, `en.TP_ITEM='F'`, `en1.TP_ITEM='C'`, `es.ITEMPR_ID_ORIG=e.ID AND es.TMASC_ITEM_ID_ORIG=ip.TMASC_ITEM_ID AND es.ITEMPR_ID=e1.ID`; colunas OBRA, SUB TRECHO (`REPLACE(...,'-','_')`), GRP LIC, MARCA, CLASS ITEM NIV 3/4 (`RETORNA_DESC_CLAS_ITEM(en.GRP_CLAS_ID,3,1)`/`(…,4,1)`), COD ITEM, DESC TECNICA, UM, QTDE CORRIGIDA = `SUM(es.QTDE_CORRIGIDA*ip.QTDE)`; gravar `linhas` (array de objetos com essas chaves), `qtd_linhas`, `status='pronto'` (ou `'vazio'` sem linhas, `'erro'` + mensagem), `sincronizado_em=now()`. Validado: 1923 / 14-01 bate 100% com o Excel do Focco (7 linhas). V354: depois do pedido, o quadro 2 mostra a animação `#an-sinc` ("Sincronizando com o Focco <obra sub>", barra, tempo de espera) e consulta o banco a cada 3 s (até 20 min); quando o status vira pronto, carrega sozinho e avisa "carregado com sucesso"; Buscar relatório sem sincronização avisa "Falta sincronizar" e oferece Sincronizar. Wadson autorizou (04/12/2026) o Claude a puxar e gravar sem pedir permissão a cada vez. O pedido grava o nome do usuário (USER.n). Sem tarefa agendada, quem puxa é o Claude quando acionado no chat ("sincroniza os pedidos"). Oracle do Focco não tem JSON_ARRAYAGG: gravar em formato compacto (marcas, itens, marca:cod=qtde) e conferir COUNT/SUM por marca contra o Focco.

**Buscar pela obra na Análise da DBF x Focco (V347):** quadro 1 tem o botão "Buscar pela obra…" (ordem: Adicionar DBF(s)…, Buscar pela obra…, Limpar): pergunta (aviso padrão, campo de uma linha) a obra / sub-trecho (várias por vírgula) e o sistema instalado procura sozinho (`ppcpm/busca_dbf.py`, rota local `/api/pc/dbf_buscar` + `dbf_estado`, em segundo plano) nas pastas raiz (V348: só estas duas — `X:\` foi tirado): `G:\.shortcut-targets-by-id\1QJ57NfcTjhvbinkho-hL7zV2UPrjgZ4d\PCP-REDE\PPCPM` e `G:\.shortcut-targets-by-id\1ZwSq5uhu8VPwI99yMC0iAhkM3Ep2MZB1\LIBERACOES\LIBERAÇÕES FOCCO` (Drive em outra letra também vale). Usa a mesma busca do Agrupador | Base (`buscar_dbfs_por_obra`: atalho pela pasta da obra, depois pasta/zip com o código na raiz; se não achar, oferece a busca completa). Só entram os **.csv** (a análise usa CSV); outros formatos achados são avisados. Os arquivos entram na lista como se tivessem sido escolhidos. Na versão aberta pelo navegador (sem o programa) avisa para usar Adicionar DBF(s)…. V349: obra com os dois desenhos (`<obra>_L1.zip` e `<obra>_L2.zip`, ex.: LIBERAÇÕES FOCCO\2135\2135-2-24_L1.zip\DBF\2135-2-24_L1.CSV) traz **os dois CSV**, em ordem L1, L2; digitar `2135-2-24_L2` traz só o L2; ignora .xlsx, _L111/_L211 e _CONFIGURADO.xml. Vale para todos os PCs com o sistema instalado. V350: enquanto procura, o botão vira círculo girando + "Procurando <obra>" e aparece embaixo da lista o quadro `#an-busca` ("Procurando DBF(s) da obra <obra>", etapa à direita, barra azul andando); no fim mostra "N encontrados" com barra verde e o quadro some. Só aparece no Buscar pela obra. V352: quadro 1 = Adicionar DBF(s)…, Buscar pela obra…, Limpar, **Cancelar** (só ativo durante a busca). Cancelar para a busca na hora (`/api/pc/dbf_cancelar`; a busca antiga é descartada pelo número da busca) e reabre a pergunta já com a obra digitada, para corrigir e refazer. V353: ordem final — quadro 1: Adicionar DBF(s)…, Buscar pela obra…, Cancelar, Limpar; quadro 2: Carregar export do FOCCO…, Buscar relatório…, Sincronizar, Limpar.

**Limpar no Centro de Serviço (V343):** quadro 1 (PDF das Ordens do Pacote) tem Limpar antes de Escolher PDF (`_csc_limpar_pacote`: tira o PDF e o cache lido); quadro 3 (Desenho / Espessura / OF) tem Limpar no título (`_csc_limpar_arvore`: limpa a lista, o resultado e volta "Aguardando arquivos..."). Mesmo padrão dos Limpar do Grupo LIC (V290) e Fluxo 04 (V291).

**Gerar PDF em sequência (V342):** na Impressão Casada - ERP, seção 6 Conferência por CNC, embaixo do detalhe do CNC fica o quadro "Gerar PDF em sequência" (padrão dos quadros: faixa com ícone, texto, números CNCs · posições · ordens tirados da conferência, botão Gerar PDF no rodapé). O botão só clica no "Gerar PDF na Sequência de Impressão" (`imp_btn_gerar`) — mesma ação e mesmas travas (fica desabilitado junto). **Avisos da Produção (janela `pr-modal`, 6 telas):** padrão do sistema — faixa cinza com ícone no círculo (azul; vermelho no erro), corpo e rodapé cinza. Lembrete: dentro de `src-pgN` fechar script como `<\/script>`.

**Obras Validadas (V337):** o quadro "% Porcentagem impresso obras revisão" virou **Obras Validadas** = obras do pacote 9999 marcadas pelo usuário ("pacote 9999 · N de M obras validadas", barra). Marcar o quadrado de obra do 9999 (ou Selecionar todos só com obras do 9999) abre o aviso padrão "SISTEMA PPCPM - VALIDAR OBRA" (ícone ✓ verde, Sim, validar Enter / Cancelar Esc); Cancelar desmarca. Obras para validar = 9999 sem OK na coluna D **e ainda não validadas** pelo usuário. Desmarcar não pede confirmação. V338: clicar no quadro Obras Validadas abre o pacote 9999 só com as validadas (`PK.soValidadas`, quadro fica destacado); clicar de novo volta. O filtro de Obras para validar também esconde as já validadas. Validar/desvalidar com o filtro aberto ajusta a lista na hora. V339: a borda de quadro selecionado (`.pkvalk.pkon`) usa a cor do próprio quadro (`--c`): Validadas azul, Para validar laranja, Para revisão vermelho. V340: na coluna Impressão da Tela inicial o selo marcado diz **Validada** (não mais Impressa), em todos os pacotes; desmarcado continua Pendente.

**Tela inicial — Validada (V335):** marcar o quadrado da obra (ou Selecionar todos) troca o selo do Peso LIC / lote sem OK de "Validar" para **Validada** (verde); desmarcar volta. A coluna Impressão mostra Impressa/Pendente no selo próprio (`.pkimp`). Antes o código pegava o primeiro selo da linha e escrevia "Impressa" no Peso LIC.

**Observação editável (V334):** na Emitir etiqueta a coluna OBSERVAÇÃO tem um campo por linha (`obsCampo`, placeholder "Escrever observação…", igual à Tela inicial); grava ao apertar Enter ou sair do campo (Esc desfaz), em MAIÚSCULAS, até 50 letras, e sai impressa na etiqueta. Em etiqueta de grupo (PERFIL L…) grava em todas do grupo. Coluna DATA centralizada.

**Avisos globais no modelo padrão (V333):** `window.__avisa` (SISTEMA PPCPM - AVISA) e `window.__pergunta` (ex.: SISTEMA PPCPM - ATUALIZAR do botão Atualizar de cada tela) usam `__pjCaixa`/`__pjTitulo`/`__pjCorpo`/`__pjRodape`: fundo cinza, faixa do título cinza com ícone branco num círculo (azul; vermelho no erro), corpo e rodapé cinza, botões cinza com Esc/Enter, arrastável. ATUALIZAR usa o ícone de atualizar (refresh); "Ainda processando" usa o de alerta.

**Quadro ao passar o mouse (V331):** na Emitir etiqueta, mouse em cima do título ou do campo PACOTE ou MÁQUINA / SETOR (0,35 s) abre o quadro `.etq-dica`: "PACOTE › SETOR", "N obras no setor · M ao total" (sem setor: só o total do pacote), ✓ impressas / • pendentes e a lista de obras (✓ verde = impressa). Usa os mesmos números do indicador (V320/V330, `infoObras`). Some ao sair ou ao abrir a lista. V332: com setor escolhido, obra impressa = todas as etiquetas dela NESSE setor (e etapa) impressas (`stDe`); sem setor, continua a regra do pacote inteiro.

**Filtro pelo título STATUS (V328):** na Emitir etiqueta, cada clique no título STATUS alterna Todas → Impressas → Pendentes → Todas (`fStatus`, aplicado em `buscarClick` depois dos outros filtros); o selo no título mostra o filtro; o botão Limpar volta para Todas. A ui.Tabela aceita `aoClicarTitulo`, `tituloHtml`, `classeTitulo`, `dicaTitulo` nas colunas.

**Padrão de janela em toda a tela (V327):** a tela que define `window.__padraoJanela = true` (hoje só a Impressão de Etiquetas) faz TODO `ui.modal` (alerta, erro, confirmar, perguntar, Ajuda) sair no padrão: faixa cinza com ícone num círculo (azul info/pergunta, laranja aviso, vermelho erro, verde ok), arrastável sem sair da tela, botões cinza com Enter no último e Esc nos outros (`estiloPadrao` na biblioteca ui). Para levar a outra aba: colocar `window.__padraoJanela = true` no código dela e o CSS `.etq-pz-cab`/`.etq-nm-bt`.

**Padrão das janelas da Impressão de Etiquetas (V326):** `janelaPadrao(corpo, titulo, icone, txtEnter, icEnter)` — título na faixa cinza com ícone no círculo azul, arrastável sem sair da tela, botões do rodapé cinza (`etq-nm-bt`) com teclas Esc/Enter. Usado em Etiquetas personalizadas e Configurações da etiqueta (Layout); nesta, Imprimir calibração e Restaurar padrão ficam embaixo da prévia, com ícones de linha (sem emoji).

**Filtro Obra x Máquina/Setor (V325):** etiquetas de grupo (PERFIL L, PERFILADEIRA U/C, PERFIL SOLDADO, OBRAS JOIST, TUBO) e DEMANDA (saquinho) NÃO aparecem no filtro Obra (`ehGrupoObra`); ficam só em Máquina / Setor (DEMANDA = LCT / botão DEMANDA/LCT).

**Limpar histórico (V323):** botão ao lado de Exportar CSV no Histórico da Impressão de Etiquetas apaga TODAS as etiquetas (todos os pacotes), depois de confirmar ("Limpar tudo"). Não apaga etiquetas personalizadas, layout, operador nem impressora. Atualiza Histórico, Emitir etiqueta e filtros. V324: a confirmação usa o quadro padrão do sistema (`quadroLimpar`, igual ao "Impressão enviada": faixa cinza, borda de cima vermelha, contador, botões cinza Cancelar Esc / Limpar tudo Enter).

**Edição na etiqueta (V322):** na prévia das Etiquetas personalizadas dá para clicar no nome, no lote ou em "+ texto extra" e digitar direto (campos transparentes por cima do desenho, sincronizados com os campos de baixo). Texto extra: até 46 letras, quebra em até 2 linhas (fonte 28 na Zebra, `fonteObs`), fica salvo junto (`texto`) na lista.

**Etiquetas personalizadas (V321, substitui os Nomes personalizados de V309–V312):** aba ao lado de Histórico abre a janela (título no tema dos quadros, arrastável sem sair da tela); o usuário monta a etiqueta (nome + lote) junto da prévia, **Adicionar** salva na lista "Etiquetas salvas" (`etiquetas_config` → `etiquetas_personalizadas`, só nesta aba); clicar numa salva carrega; **Imprimir (Enter)** com **Cópias**; Cancelar (Esc). Não junta mais setores. Histórico antigo: **Nomes personalizados (V309):** botão ao lado de Histórico abre a 2ª tela; o usuário cria nome + setores + tipo ("uma por pacote" junta as obras como o PERFIL L; "uma por obra" só troca o nome impresso). Fica salvo em `etiquetas_config` → `nomes_personalizados` (servidor, vale para todos); nome igual a um fixo substitui o fixo. Desde V310: cada nome tem **SETORES** (qualquer setor, digitado) e **LOTE** (TODOS ou números, ex.: 716, 717 — o nome do lote específico vence o de TODOS); os dois editáveis direto na lista. V311: sem botão Salvar — a lista grava sozinha; o que se digita aparece na hora na etiqueta e na linha; **Imprimir (Enter)** imprime direto a etiqueta da tela (não grava no histórico), Cancelar (Esc). V312: campo Cópias (1–99; na Zebra vai como ^PQ). Código: `aplicarPersonalizados` / `dlgNomes`. Nome do grupo que não cabe numa linha (largura útil 308 pontos; letra ≈ 0,55 × largura) sai em **2 linhas** quebrando no " - " e afina a letra se preciso — nunca mandar texto maior que a caixa ^FB de 1 linha, senão a Zebra imprime por cima (V300, `linhasGrupo`).
- Base fixa e pastas raiz: fixas no sistema, iguais em todos os PCs; o sistema avisa o que falta no PC.
- Listar PCT existe no Bloco de notas e no Agrupador; digitar à mão continua valendo.
- **Janela PPCPM - ARQUIVOS** (V294, vale para todas as abas): o campo **Nome:/Pasta:** do rodapé e a barra de endereço aceitam digitar ou colar um nome (da pasta aberta) ou um caminho completo (`C:\…`, `X:\…`, `\\servidor\…`, `..\`) + **Enter**: pasta → entra nela; arquivo → abre; **Selecionar pasta** com caminho digitado escolhe essa pasta direto; Esc desfaz o que foi digitado. Código: `python/ppcpm/web/ponte.js` → `abrirDigitado`.
- Telas não perdem dados ao trocar de aba; janelas abrem no centro e podem ir para a 2ª tela.

## APP DA REDE (main.py em X:\ppcp_dxf_ferramentas)
- É outro app (PPCP — Ferramentas — Projeart), separado do SISTEMA PPCPM; o PPCPM tem uma **cópia** do Validador de Fluxos dele.
- Regra do Wadson: **avisar cada mudança** feita no app da rede; ele decide o que leva para o PPCPM. Trazer sempre mantendo as configurações do PPCPM (regras da Base, nome do arquivo, Downloads, pastas fixas).
- **Relatório de ordens x fluxos (pg13)** desde V296: no sistema instalado roda o **mesmo código Python do app da rede** (`apps/Roteirizador_DXF/roteirizador_original/roteirizador_dxf_projeart.py` → `gerar_relatorio_ordens_fluxos`), via `fabrica_rot.py` (`ro_iniciar`/`ro_estado`/`ro_abrir`); pasta arrastada é copiada só para gerar e apagada depois; arquivo vai para Downloads. Para trazer mudanças futuras do roteirizador da rede: copiar esse arquivo por cima (o PPCPM não altera ele). No navegador (Vercel) continua a versão JavaScript antiga.
- **Trazer para o PPCPM = mesmo modelo do PPCPM** (pedido do Wadson, 30/11/2026): a lógica do app da rede é copiada para `python/apps/<App>/` (ou para a cópia do Validador) e a tela é feita no `index.html` no padrão do sistema (quadros com faixa azul, botões cinza, ícones de linha, avisos do sistema, saída na Downloads) — nunca a tela Qt/Tk do app da rede. Linhas só de visual do PPCPM (cores, bordas, "SISTEMA - PPCPM") são mantidas ao copiar.
- V301–V307 (30/11/2026) trouxeram tudo que mudou no app da rede de 26 a 30/11: DBF no Relatório de ordens, escada de lança, Conversor (Cancelar, conferência, Visualizador CAM, Filtrar/Pesquisar), Visualizador (teclas 1–5, LASER), Corte (Edições especiais, aproveitamento), aviso de envio do roteiro, aba Centro de Serviço e pergunta antes de apagar/fechar tela ocupada. Ficaram de fora (só servem ao app da rede): barra duplicada ao maximizar, arrastar janela maximizada para outro monitor, log de erros do Tkinter, Agrupador DBF da ferramenta Relatório de Fluxos.
- V313–V316 (01/12/2026) trouxeram o que mudou no Roteirizador do app da rede em 30/11 à tarde e 01/12 (esticador, dobradeira, robustez na rede, DET. PCT, avisos de roteirização). O `roteirizador_dxf_projeart.py` do PPCPM ficou idêntico ao da rede; `det_pct.py` e `avisos_roteirizacao.py` entraram em `python/apps/Roteirizador_DXF/roteirizador_original/`.
- Conferência automática: tarefa agendada "Avisar mudanças no app da rede" (seg–sex 07:43), compara com `BASE_APP_REDE.json` nesta pasta.
- **PADRÃO (V301/V308): espelho do roteirizador da rede** — `python/apps/Roteirizador_DXF/roteirizador_original/` = `X:\ppcp_dxf_ferramentas\roteirizador_original\` (`roteirizador_dxf_projeart.py`, `gestao_vista.py`, `dbf_ordens.py`, `modo_embutido.py`). Quando a rede mudar, copiar **todos** os arquivos alterados por cima, subir o `pacote` e testar. O nº "v19.4" não muda na rede — conferir pela data/tamanho.
- **Antes de publicar:** `git pull` e conferir o `VERSAO`/`pacote` atuais (outra sessão pode ter publicado); **nunca** voltar número de versão.
- **Tela inicial — coluna Impressão (V355):** nos pacotes normais (721, 722…) marcar o quadrado mostra **Impressa** / Pendente (como era antes). **Validada** só aparece no pacote 9999 (quadros Obras para validar e Obras Validadas).
- **Análise DBF x Focco — temporizador (V356):** o card "Sincronizando com o Focco" mostra ⏱ tempo desde o pedido (`pedido_em`) e "de ~mm:ss" = média das últimas 10 sincronizações prontas (só as abaixo de 15 min; padrão 3 min). Passou da estimativa → fica laranja "passou da estimativa"; ao carregar fica verde "concluído".
- **Ponte Focco pelo PC (V357, opção 1 aprovada pelo TI em 07/12/2026):** `python/ppcpm/ponte_focco.py` abre o pro-consulta deste PC como servidor MCP (stdio), achando o comando no Claude Desktop (`%APPDATA%\Claude\claude_desktop_config.json` ou `Claude Extensions\*\manifest.json`; ou `dados_locais\ponte_focco.json` manual) e chama `consultar_sql` (perfil focco) com o SQL do relatório Necessidades Líquidas. Rotas locais `/api/pc/focco_ponte`, `focco_puxar?obra=&sub=`, `focco_testar`. No index (logo após `PY_LOCAL`), a cada 15 s, só no PPCPM instalado de administrador com pro-consulta: lê `focco_relatorios` pendentes, puxa e entrega pela rpc `focco_entregar(p_id,p_status,p_linhas,p_msg)` (security definer, só admin, só se ainda pendente). Erro de pro-consulta (não achou/não respondeu) desliga a ponte por 5 min e deixa o pedido pendente. Log em `dados_locais\ponte_focco.log`. Só funciona com o PC do Wadson ligado e o PPCPM aberto; senão vale o "sincroniza os pedidos" no chat. Nenhuma senha no código.
- **Tela inicial — coluna Status (V358):** nos pacotes normais, marcar o quadrado (Impressa) faz a coluna Status mostrar o selo verde **Entregue** (registro de entrega). Desmarcar volta ao status da planilha (ou —). No pacote 9999 o Status não muda.
- **Aviso com selo de tempo (V359):** `__avisa(msg,{selo,seloDica})` coloca um selo (fundo verde-claro, texto preto — V360) no canto direito do título. Usado no "Relatório do Focco carregado com sucesso": ⏱ mm:ss = `sincronizado_em − pedido_em` (do clique em Sincronizar até chegar no banco).
- **Ponte Focco em partes (V361):** o pro-consulta só entrega 300 linhas / 30 KB por consulta. `ponte_focco.puxar` pede em lotes de 120 (`ORDER BY 3,4,7,5,6,8,9,2,1 OFFSET n ROWS FETCH NEXT 120 ROWS ONLY`) até vir um lote menor, e junta tudo.
- **Exportar Excel → pasta da obra (V362):** no PPCPM instalado, o Exportar Excel da Análise DBF x Focco não baixa mais no Downloads: grava em `G:\...\PCP-REDE\PPCPM\18. FOCCO ERP\04. GO LIVE\02. Validação Peso LIC x POSIÇÕES\OF <obra> - <nome>\` (`python/ppcpm/validacao_pasta.py`, rotas `/api/pc/valid_pasta?of=` e POST `/api/pc/valid_salvar`). Pasta da obra = primeira que começa com "OF <obra>". Sem pasta → pergunta Continuar/Cancelar com o nome sugerido "OF <obra> - <nome do Focco>" (editável; `focco_relatorios.obra_nome`, preenchido pela ponte via `TPROJEART_PROJETOS_OBRA.DESCRICAO` sem "OBRA - " e " - OF n"). Se já existe na pasta da obra um Excel com "OF-<obra>-<trecho>-<sub>" e "valida" no nome (antigo FOCCO_PPCPM_… ou do sistema) → avisa "já foi validada" e NÃO salva; para refazer, apagar o relatório de lá. Nunca sobrescreve. Sucesso → aviso com selo ⏱. No navegador (sem PPCPM) ou sem acesso ao Drive → Downloads.
- **Histórico de validações (V363):** botão **Histórico** na barra das abas do resultado (Análise DBF x Focco). Cada Exportar Excel que salva (na pasta da obra ou no Downloads) grava em `public.validacoes_historico` (of_trecho, obra, obra_nome, pasta, arquivo, destino, peso_dbf, peso_focco, delta, divergencias, usuario_id, usuario_nome, criado_em). RLS: cada usuário vê só as próprias; administrador escolhe "Só as minhas" ou "Todos os usuários". Obra já validada / cancelado não grava. A janela usa `window.__pjUI` (peças do quadro padrão). Dentro de `style="..."` montado em JS, não usar aspas duplas ("Segoe UI") — corta o atributo.
- **Janelas ajustáveis (V364):** `arrastavel(card,alca)` (topo do index, usado por todos os avisos/perguntas/janelas, inclusive `window.__arrastavel` nos módulos) agora põe 8 alças invisíveis (bordas e cantos, dentro do card) para redimensionar — a borda oposta fica parada; o miolo (filho do meio com mais conteúdo) vira `flex:1` com rolagem; mín. 300×150, máx. a tela. Duplo clique na barra do título expande para a tela toda e, de novo, volta ao tamanho anterior. Tamanho padrão continua o do sistema. Histórico: Nome da obra e Salvo em quebram linha (sem barra lateral); títulos das colunas centralizados (V365).
- **A.D.C LOTE (V368, Tela inicial, ao lado de Alteração de LOTE):** janela (padrão `__pjUI`, ajustável) onde o usuário digita ou cola do Excel (Ctrl+V, várias linhas/colunas) LOTE, OF-TRECHO, ANO-SEMANA, PESO LIC/LOTE, KG PREP, KG ÑPREP, DATA INICIO ARTIA, STATUS. Ao digitar o OF-trecho, `/api/pc/adc_pesos?of=` lê a validação de peso mais recente da pasta da obra (02. Validação Peso LIC x POSIÇÕES) — aba "Análise DBF × FOCCO", bloco Grupo LIC, coluna C (Peso DBF) — e soma por SETOR (tabela `SETOR` em `python/ppcpm/adc_lote.py`: PREP → coluna E, N PREP → coluna F; grupo sem setor fica fora e avisa). Salvar: `/api/pc/adc_previa` (nova × atualiza linha existente do mesmo lote+OF; avisa se a obra está em outro lote) → confirmação → `/api/pc/adc_gravar`. Gravação célula a célula no XML da aba LIBERAÇÃO DE PCTS (sem openpyxl — preserva logo, filtros, formatação condicional, vínculo externo): atualização só troca os campos preenchidos; linha nova no fim copiando os estilos da última linha; C e G em branco = fórmulas da planilha (PROCV BASE DE DADOS (WEEK) / Artia) com valor já calculado; estende filtro, dimensão, formatação condicional e lista do STATUS; `fullCalcOnLoad`. Backup antes em `dados_locais\backup_planilha_pacotes` (30 últimos). Planilha aberta no Excel (~$) → avisa para fechar. Só no PPCPM instalado. Planilha de teste atual: cópia em Downloads (08/12/2026).
- **A.D.C LOTE × pacote 9999 (V369):** a planilha pinta de vermelho OF-TRECHO repetido (formatação condicional "valores duplicados" em B1:B1048576). Por isso, quando uma obra que está no **9999** é adicionada num lote (ex.: 723), ela **sai do 9999**: as linhas novas do lote entram logo depois do último lote (antes do bloco 9999 do fim da aba), o bloco 9999 desce e a linha antiga some — cada linha é renumerada junto com as fórmulas dela (B3029 → B3006). KG vazio herda o que estava no 9999. Obra repetida em outro lote que não seja 9999 continua avisando na confirmação ("vai ficar repetida / vermelha"). A Tela inicial acompanha porque relê a planilha. O lote da janela já vem como o próximo lote (maior lote sem o 9999 + 1).
- **A.D.C LOTE — janela (V370):** abre **sem linha** (mensagem "Nenhuma obra ainda"); o usuário clica em + Adicionar linha (ou cola do Excel com Ctrl+V em qualquer lugar da janela) e digita o lote que quer — a linha seguinte copia o lote da anterior. Toda linha nova já vem com PESO LIC / LOTE = **OK / LOTE ATRIBUIDO**. STATUS e PESO LIC abrem uma lista clara própria (estilo dos filtros do sistema), não a lista escura do navegador. A validação NÃO é mais lida sozinha: coluna **PUXAR VALIDAÇÃO** com botão por linha; sem validação (ou sem pasta da obra) → aviso "A obra … não tem validação de peso para prosseguir" + como fazer. Na confirmação aparecem as obras sem KG PREP/ÑPREP.
- **A.D.C LOTE — colunas automáticas (V371):** `ajusta()` mede (canvas `measureText`) o título e o texto de cada campo e põe a largura da coluna no maior (+ folga; mín. 64px); roda ao digitar, colar, escolher na lista, puxar validação e adicionar linha. VALIDAÇÃO fica flexível (1fr); se tudo passar da janela, aparece rolagem lateral só no miolo.
- **A.D.C LOTE — reorganiza o fim da aba (V372):** ao salvar, a região do fim da aba = bloco 9999 + qualquer lote que tenha ficado DEPOIS dele (ex.: 723 lançado no fim por versão antiga ou à mão). Nova ordem: lotes (os que já estavam lá + os novos) → bloco 9999 sem as obras que estão em algum desses lotes → 9999 novos. Linha que sobra no fim vira linha vazia com o mesmo formato. Resolve também o caso em que a obra do 723 já existia (só atualização) mas continuava no 9999.
- **Obra repetida em outro lote = REVISÃO (V373, Wadson 08/12/2026):** obra que aparece em mais de um lote (fora o 9999) é revisão e é normal ficar vermelha (repetida) na planilha — não tratar como erro. O A.D.C LOTE só informa "Já lançada em outro lote (revisão — normal)". Só o 9999 é retirado.
- **Arquivo gerado por aba (V374):** as 6 abas de Produção (Impressão Casada ERP / Multi obra, Grupo LIC, Fluxo 04, Centro de Serviço…) usam o MESMO motor (`producao/motor.py`, `_S["ultima_saida"]` é um só). Cada aba marca `minhaAcao` quando ela chama o motor (`chamar`) e só mostra a barra do arquivo gerado (`.saida`) se o arquivo novo veio de um pedido dela; se veio de outra aba, só atualiza `saidaInicial` em silêncio. O nome do PDF do Centro de Serviço continua `centro_servico_AAMMDD.pdf`.
- **Centro de Serviço — nome do arquivo (V375):** campo "Nome do arquivo de saída" (`data-w="csc_edt_nome"` ↔ `QLineEdit self.csc_edt_nome` no validador) ao lado de "Gerar um PDF separado por obra". `_csc_gerar_pdf` usa esse nome (sem caracteres inválidos, sem .pdf repetido); vazio = `Centro-de-Servico___ SISTEMA - PPCPM__AAMMDD.pdf`. Vai para Downloads (com _2, _3 se já existir).
- **Fluxo 04 — nome do arquivo (V376):** linha "Nome do arquivo de saída" logo abaixo da árvore OF / Situação (`data-w="f4_edt_nome"` ↔ `QLineEdit self.f4_edt_nome`). `_f4_gerar_pdf` usa esse nome; vazio = `Fluxo-04___ SISTEMA - PPCPM__AAMMDD.pdf` (número = fluxo alvo). Downloads, com _2, _3 se já existir.
- **Limpar quadro 3 tira o arquivo salvo (V377):** nas abas de Produção, qualquer botão com método `*_limpar_arvore` (Centro de Serviço, Grupo LIC) chama `esconderSaida()` — some a barra verde do arquivo gerado (Abrir / Mostrar na pasta / Baixar cópia). O arquivo continua na pasta Downloads.
- **Fluxo 04 — Limpar do quadro 3 (V378):** botão Limpar no cabeçalho de "3 OF / Situação" (`_f4_limpar_arvore`: limpa árvore, resultado e caches de ordens, desliga Gerar PDF, status "Aguardando arquivos..."); por terminar em `_limpar_arvore`, também tira a barra do arquivo salvo (V377). PDF do pacote e relatórios carregados continuam (têm Limpar próprio nos quadros 1 e 2).
- **Multi obra — Limpar do quadro 7 Resultado (V379):** `_impm_limpar_arvore` limpa a árvore do resultado, zera os 5 números (Obras, Conjuntos, Ordens que casam, Pendentes, Páginas do PDF → "—") e volta o status; pelo nome `_limpar_arvore` também tira a barra do arquivo salvo. Arquivos carregados (ordens, CNC, relatórios, Lantek) e a lista de obras do quadro 6 ficam.
- **Alteração de Roteiros — nome da base (V380):** o rótulo da barra da base (pg10) é **"Relatório Situação das Ordens (Apontamento):"** — o nome do relatório no Focco, pra o usuário saber onde tirar. Continua aceitando o BI_PROD_V2 (dica no mouse). A aba Gerenciamento de roteiro - ERP (pg15) ficou com o rótulo antigo.
- **Abas do resultado da Análise (V381):** "Por Grupo LIC" e "Por Marca — detalhe" usam o mesmo tema do botão Histórico (degradê cinza, borda #98a3b3, raio 4px, texto preto 700 14px); a selecionada (`.on`) fica como botão apertado (degradê invertido + sombra interna + borda #5f6b7a).
- **Lista de ordens estilo ERP (V382, Alteração de Roteiros pg10 e Gerenciamento de roteiro - ERP pg15):** `#resultsTable` com grade (linhas e colunas), linhas baixas (~26px), zebra #f6f8fa, destaque azul-claro ao passar o mouse, cabeçalho fixo em degradê cinza com texto preto MAIÚSCULO, Nº ordem em Consolas azul. Ordem já adicionada NÃO fica apagada: fundo verde-claro, faixa verde à esquerda e selo "✓ Adicionada"; ordem de separar peças = selo laranja "🔒 Travada". Botão "+ Adicionar" compacto no tema cinza.
- **Roteiros — padrão ERP no quadro 2 (V383, pg10 e pg15):** títulos das tabelas CENTRALIZADOS (lista de ordens `#resultsTable` e tabela de cada ordem `.seqtable`). Filtros Substituir / Adicionar / Excluir em massa no tema de botão cinza (selecionado = apertado). Lista de operações (`.bulk-multi-items`) com grade, zebra, destaque ao passar e marcada em azul com faixa à esquerda. `.seqtable` com cabeçalho em degradê, grade e zebra; linhas "Manter" deixam de ficar apagadas (só texto cinza).
- **Sem emoji nos selos (V384, Roteiros pg10/pg15):** "Travada" usa ícone de cadeado em linha (SVG, cor do texto), "Adicionada" usa visto em linha, "SEPARAR PEÇAS" usa triângulo de alerta em linha. Padrão para telas ERP: ícones SVG de traço (stroke currentColor), nunca emoji.
- **Linhas da ordem estilo ERP (V385, `.seqtable`):** SEQ. em Consolas negrito sem pílula; operação = código azul (Consolas) + descrição em preto na mesma linha e, abaixo, "CT nnnn" + nome do CT em cinza; Ação em select compacto (26px, borda 2px de raio) com cor por tipo — Manter cinza, Substituir azul, Excluir vermelho, Adicionar verde; Nova operação desabilitada fica cinza-claro.
- **Roteiros — Pré-visualização e aviso de carga (V386, pg10/pg15):** `.preview-table` com títulos CENTRALIZADOS, cabeçalho fixo em degradê, grade, zebra, células centralizadas em Consolas (Nº ordem em azul), "—" em cinza e selos de ação M cinza / S azul / E vermelho / A verde; botão Baixar com ícone SVG. O aviso "Carregando ordens…" (`#loadingOverlay`) segue o quadro de aviso do sistema: faixa azul em cima, barra de título "SISTEMA PPCPM - AGUARDE" com ícone azul, corpo com spinner azul.

- **(V387) Desempenho em listas grandes:** ao mudar um campo, redesenhar só a linha afetada (nunca a tela inteira). Selects com catálogo grande usam `catalogOptionsLazy` (só placeholder + valor escolhido) e são preenchidos em `fillLazySelect` no mousedown/focus/keydown. Todo aviso/janela do sistema, inclusive os de "aguarde", deve usar `top.__arrastavel(card, título)`.

- **(V388) Nome do relatório Focco:** nas abas de roteiro (pg10 e pg15) a base de ordens é sempre chamada pelo nome que aparece no Focco: "Relatório Situação das Ordens (Apontamento)".

- **(V389) Relatórios do Focco pela Ponte:** cada relatório novo usa a mesma fila `focco_relatorios` (sem mudar o banco), com um marcador em `obra` ('PCT' = Situação das Ordens por pacote em `sub_trecho`); o worker do PC do administrador escolhe a consulta pelo marcador (`focco_puxar?tipo=situacao&pacote=`). O SQL replica o relatório dinâmico do Focco (TCAB_DINAMICO / TBLOCOS_CAB_DINAMICO / TCAMPOS_CAB_DINAMICO / TLINK_BLOCOS_CAB_DINAMICO). Relatório puxado há menos de 3 min é reaproveitado.

- **(V390) Contagem de relatórios do Focco:** o Excel conta LINHAS (operações/SEQ); o sistema conta ORDENS distintas. Todo aviso mostra os dois números para não parecer divergência. Relatório puxado pelo Buscar relatório sempre deixa cópia na pasta Downloads com o nome padrão do Focco.

- **(V391/V393) Toda busca demorada no Focco tem Cancelar — dentro da barra de sincronização, à direita (nunca no título do quadro):** o cancelamento só mexe no pedido se ele ainda estiver "pendente" (o focco_entregar também só grava em pendente), então cancelar e a ponte terminando ao mesmo tempo não se atropelam.

- **(V392) Padrão visual de busca no Focco:** toda tela que puxa relatório do Focco usa a barra inline `an-busca` (Sincronizando com o Focco + código + relógio/estimativa + status + Cancelar) e, no fim, a linha verde com o nome do arquivo e o selo "Carregado com sucesso" — não usar janela de aguarde para isso.

- **(V394) Avisos sem caminho de arquivo:** quando o sistema salva uma cópia na pasta Downloads, o aviso diz só "Cópia salva na pasta Downloads." — não mostrar o caminho completo (C:\Users\...).

- **(V395) Gerenciamento de roteiro - ERP:** barra de sincronização e linha "Carregado com sucesso" ficam no quadro do título (`.gr-linha`, à esquerda do `#statRow`), nunca dentro da `.databar` dos botões.

- **(V396) Mensagens sempre em português:** nenhum aviso mostra texto técnico em inglês; erros do Focco/pro-consulta passam por `traduzir` (Python) e `ptErro` (tela). Erro passageiro de rede é repetido sozinho antes de avisar o usuário.

- **(V397) Formato obra + sub-trecho:** sempre `OBRA-SUB` com traço (ex.: 2141-106-22) em toda mensagem, barra e exemplo — nunca com espaço ou barra.

- **(V398) Relatório puxado do Focco é sempre conferido:** contar no Focco (COUNT com as mesmas ligações do relatório) e comparar com o recebido e com o carregado na tela; mostrar a conferência no aviso. Nunca dar "sucesso" sem a conferência bater.

- **(V399) Marcadores da fila focco_relatorios:** obra='PCT' → Situação das Ordens (Gerenciamento de roteiro - ERP); obra='LIB' → Ordens Liberadas x Demandas (Gerar relatórios das ordens); demais → Necessidades (Análise). Cópia em Downloads só com nomes da lista permitida em /api/pc/focco_sit_salvar.

- **(V400) Antes de publicar mudança em Python:** `python3 -m pytest -q` tem que passar com o `test_compila_tudo.py` (compila tudo e importa o app.py). Troca de texto em código: conferir que o trecho aparece UMA vez só (assert count==1) — nunca replace solto. E a tela nunca recarrega sem confirmar que o servidor local respondeu (`__recarregarSeguro`).

- **(V401) Nome de quem pede relatório do Focco é privado:** nunca gravar o nome na fila compartilhada `focco_relatorios` (lida por todos). Quem pediu vai só em `focco_auditoria` (RLS cada-um-vê-o-seu + admin vê tudo). O log das consultas em si é do servidor do pro-consulta (TI), não dá para esconder do lado do app e não se deve tentar contornar.

- **(V402) Pasta do LOTE na Lantek (Centro de Serviço):** a estrutura é `X:\10. Programação Fábrica\16. Programação- Maquina -Lantek- <ANO>\<mês MM.MMM-AAAA>\LOTE <N>\`; o relatório é `Relatorio_Ordens_Fluxos_LOTE_<N>.xlsx` na raiz do LOTE; os PDFs gerados vão para a raiz do LOTE. Botão de aba de Produção que precisa de texto do usuário: dar id ao botão + handler que chama `top.__pergunta` e depois `window.PR.chamar(metodo,[valor])` — não usar data-m direto (não pergunta). Handler fica só no bloco da aba (o wiring é compartilhado entre as abas de Produção).

- **(V403) Atualizar de aba de Produção zera o Python:** toda aba de Produção que guarda estado no Python (self.xxx no motor) precisa estar em `ZERAR_PY` (sistema.js) com um método `_<aba>_zerar_tudo`, senão o botão Atualizar só limpa a tela (iframe) e o Python mantém os dados do projeto anterior. Ao adicionar estado novo numa aba dessas (ex.: csc_pasta_destino), incluir no zerar_tudo.

- **(V404) Nota informativa no padrão do sistema:** para avisar algo que já aconteceu (sem exigir ação), usar `avisoInfo(msg)` — mesmo visual do `__avisa` (via `__pjUI`), mas sem OK e fechando sozinha. Não usar o toast simples para isso.

- **(V405) Relatório de Ordens x Fluxos, aba por setor:** nas abas agrupadas por setor (Não Preparação), o SETOR fica na coluna OF-TRECHO e a obra-trecho na coluna DESCRIÇÃO — o leitor do Centro de Serviço troca os dois quando OF-TRECHO é texto e DESCRIÇÃO começa com dígito.

- **Avisos das abas de Produção** (função `janela()` → `.pr-modal`): são ajustáveis via gancho `window.PR_janelaAberta(f)`, que o painel principal liga ao `arrastavel()` por meio de `window.__pjInstalarJanela(w)` injetado em cada iframe. Para um aviso de aba ser ajustável basta a aba chamar `window.PR_janelaAberta(f)` ao final de `janela()` (já padrão). (V406)

- **Leitura de planilha PCT (Comparação PCT, pg15)**: a aba de dados é escolhida por `findSheetByNameFuzzy`, que normaliza acento/caixa/espaços, prefere a aba com `ROTEIRIZ` + `FOCCO` e **exclui** abas de `AVISO`. Isso permite que a planilha tenha abas extras na frente (ex.: "AVISOS ROTEIRIZAÇÃO") sem quebrar a leitura. (V408)

- **Leitura da aba ROTEIRIZAÇÃO FOCCO (Comparação PCT, pg15)**: o cabeçalho pode não estar na 1ª linha (fica na linha 6) e as colunas podem mudar de posição. O leitor (`handleTargetUpload`) acha o cabeçalho pela linha que tem uma célula `SEQU…ROTEIRO` **e** uma célula exatamente `ORDEM`, e resolve ORDEM/OBRA E TRECHO/POSIÇÃO/DESC pelo nome. Nunca fixar índice de coluna. (V409)

- **Abas internas da pg15 (Comparação PCT)**: o estilo real vem do bloco `#grAbas button{…!important}` (seletor de ID + !important). Para mudar o visual dessas abas, editar ESSE bloco — editar só `.gr-abas button` (classe) não tem efeito, pois o ID vence. (V412)


<!-- ========== 04_HISTORICO_DE_VERSOES ========== -->

# 04 — Histórico de versões do SISTEMA PPCPM

> Gerado do histórico do GitHub (`lima-prog/ws`). Uma linha por versão publicada, da mais nova para a mais antiga.
> **Como procurar:** Ctrl+F pelo nome da aba (ex.: "Agrupador", "Etiquetas", "Tela inicial") ou pelo número (ex.: "V275").
> "pacote N" = versão do Python instalado nos PCs. Versões antes da V110 ficaram no projeto antigo (não estão aqui).


## 2026-12-09

### Versão 412 — Abas da Comparação PCT finalmente no tema dos botões (correção do bloco #grAbas)
- **Causa real de as V410/V411 não aparecerem:** existia um bloco `#grAbas button{…!important}` (seletor de **ID** + `!important`, especificidade maior que `.gr-abas button`) que forçava o visual cinza de aba antigo. As edições anteriores mexeram só na classe, então eram sobrescritas.
- Agora o bloco `#grAbas` usa o tema dos botões `.rtabs` ("Por Grupo LIC"): gradiente `#e3e8ee→#cdd4de`, borda `#98a3b3`, cantos 4px, 14px; hover `#d6dde5→#bfc8d4`; aba ativa "apertada" (gradiente invertido + `inset`).
- Confirmado renderizando o **iframe composto** (src-pg15 + TEMA_BOT + TEMA_QUADROS), exatamente como o app monta. Somente HTML.
- **Lição:** estilizar `.gr-abas`/abas da pg15 exige mexer no bloco `#grAbas` (ID+!important), não só na classe.


### Versão 411 — Abas internas da Comparação PCT idênticas aos botões .rtabs
- Ajusta as abas (`.gr-abas`) para ficarem **exatamente iguais** aos botões "Por Grupo LIC"/"Por Marca" (`.rtabs`): gradiente claro `#e3e8ee→#cdd4de`, borda `#98a3b3`, cantos 4px, fonte 14px Segoe UI; hover `#d6dde5→#bfc8d4`; aba ativa (`.on`) com aparência "apertada" (gradiente invertido + `inset 0 2px 3px`). Substitui o visual mais escuro da V410.
- Somente HTML.


### Versão 410 — Abas internas da Comparação PCT no tema dos botões
- As abas internas (`.gr-abas`: Comparação PCT / Selecionar ordens / Editar alterações / Pré-visualização) estavam fora do `TEMA_BOT` (visual de aba cinza). Agora usam o **mesmo tema dos botões do sistema**: gradiente `#e3e8ee→#cdd4de`, borda `#98a3b3`, texto preto, cantos 4px e sombra; hover/active iguais aos botões; a aba ativa (`.on`) fica com gradiente mais escuro + barra de seleção no topo.
- Somente HTML.


### Versão 409 — Comparação PCT lê o cabeçalho real da aba ROTEIRIZAÇÃO FOCCO
- A aba "ROTEIRIZAÇÃO FOCCO" do relatório tem o **cabeçalho na linha 6** e as colunas **SEQUÊNCIA DE ROTEIRO | OBRA E TRECHO | POSIÇÃO | ORDEM | FLUXO | DESC TÉCNICA DEMANDA | PLANEJADOR** — ou seja, **ORDEM é a 4ª coluna**, não a 2ª.
- O leitor antigo procurava ORDEM na 2ª coluna e o cabeçalho na 1ª linha → nunca achava → "Não encontrei o cabeçalho da tabela" (mesmo depois do V408).
- Agora o leitor **localiza o cabeçalho e resolve as colunas pelo NOME** (SEQUÊNCIA DE ROTEIRO, ORDEM, OBRA E TRECHO, POSIÇÃO, DESC TÉCNICA DEMANDA), em qualquer linha/posição. O roteiro completo continua vindo da coluna SEQUÊNCIA DE ROTEIRO (separado por ">"). Compatível com o formato antigo.
- Verificado no `Relatorio_Ordens_Fluxos_LOTE_724.xlsx`: 19 ordens lidas. Somente HTML.


### Versão 408 — Comparação PCT ignora a aba "AVISOS ROTEIRIZAÇÃO"
- Na aba **Gerenciamento de roteiro - ERP → Comparação PCT**, a planilha enviada passou a ter uma aba **"AVISOS ROTEIRIZAÇÃO"** como primeira aba. O leitor caía nessa aba e dava **"Não encontrei o cabeçalho da tabela"**.
- Correção em `findSheetByNameFuzzy`: normaliza acento/caixa/espaços no casamento exato e, no fallback, **prefere a aba que contém ROTEIRIZ + FOCCO e exclui a de AVISOS**. Agora lê corretamente a aba "ROTEIRIZAÇÃO FOCCO" mesmo com outras abas na frente.
- Somente HTML (pacote Python 110 inalterado).

### Versão 407 — (do app da rede) Visualizador/Verificador DXF + avisos por OF-TRECHO
- Publicada por outra sessão (app da rede), pacote **110**: Visualizador DXF abre NC1 (DSTV); Verificador "Somente DXF (sem planilha)"; avisos da roteirização acham peça sem ordem por OF-TRECHO + POSIÇÃO. (Registro resumido; detalhes no commit 7e67428.)


### Versão 406 — Avisos das abas de Produção ajustáveis
- Os avisos que aparecem nas abas de Produção (Centro de Serviço e demais), gerados pelo Python através da função `janela()`, agora podem ser **movidos pelo título, redimensionados pelas bordas e expandidos/restaurados com duplo clique no título** — igual aos avisos do próprio sistema.
- Como: definido `window.__pjInstalarJanela(w)` no painel principal, injetado em cada iframe de aba de Produção; ele liga o gancho `PR_janelaAberta` (já chamado por `janela()`) ao `arrastavel()`.
- Somente HTML (pacote Python inalterado — não precisa reiniciar o app instalado; chega pela atualização do index.html).

- **V405** (pacote Python 109) — Correção: Impressão - Centro de Serviço estava achando 0 ordens porque o relatório (Relatorio_Ordens_Fluxos_LOTE_NNN) guarda o setor na coluna **OF-TRECHO** (a aba "Não Preparação" é agrupada por setor: CENTRO DE SERVIÇO, LAMINADOS…) e a obra-trecho real fica na coluna **DESCRIÇÃO**. O leitor procurava o setor numa coluna "SETOR" (que nessa aba não existe) e caía no padrão da aba ("NÃO PREPARAÇÃO"), nunca batendo CENTRO DE SERVIÇO. `_linhas_do_relatorio_de_ordens` passou a detectar esse layout: quando há coluna DESCRIÇÃO e o OF-TRECHO não começa com dígito mas a DESCRIÇÃO começa, troca (setor=OF-TRECHO, obra-trecho=DESCRIÇÃO). Seguro para o formato antigo (OF-TRECHO numérico não troca). Conferido no LOTE 724: 61 ordens de Centro de Serviço reconhecidas. (O relatório duplicado "2 relatório(s)" é inofensivo — o leitor dedupa por nº da ordem.)
- **V404** — a mensagem "Tela zerada — pode começar outro projeto" (que aparece depois de clicar em Atualizar numa aba de Produção) passou de um toast simples para o padrão do aviso do sistema: nova função `avisoInfo` que monta o mesmo cartão do `__avisa` (via `__pjUI`: faixa azul no topo, barra "SISTEMA PPCPM" com ícone de informação), mas SEM botão OK e fechando sozinha em ~3,4 s (ou ao clicar) — é só uma informação do que aconteceu, não um modal. Só HTML (não muda o pacote Python, não reinicia).
- **V403** (pacote Python 108) — Impressão - Centro de Serviço: o botão **Atualizar** (começar outro projeto) agora apaga TODOS os dados no Python também. As abas de Produção guardam o estado no Python e o Atualizar só recriava o iframe; a Centro de Serviço não estava na lista `ZERAR_PY` (só a pg4 estava), então o PDF do pacote, o relatório, o resultado e — depois da V402 — a pasta de destino do Buscar Pasta sobreviviam ao Atualizar e o projeto seguinte herdava dados do anterior. Novo método `_csc_zerar_tudo` (zera pacote, relatório, ordens_cache, resultado, csc_pasta_destino, csc_lote, árvore, nome, botões) e `pg23:[csc,_csc_zerar_tudo]` em ZERAR_PY. Assim, ao clicar em Atualizar e confirmar, o usuário recoloca todos os dados do zero.
- **V402** (pacote Python 107) — Impressão - Centro de Serviço, quadro 2 (Relatório de Ordens x Fluxos): botão **Buscar Pasta** à esquerda de "Adicionar Relatório(s)". Digita o número do lote (prompt igual às outras abas) e o Python acha a pasta `LOTE <N>` na Programação Lantek do X: (`X:\10. Programação Fábrica\16. Programação- Maquina -Lantek- <ANO>\<mês>\LOTE <N>`, com fallback UNC `\\172.25.0.7\fileserver`; procura nas pastas de mês e também na raiz, p/ LOTE 9999), carrega o `Relatorio_Ordens_Fluxos_LOTE_<N>.xlsx` e guarda a pasta como destino. Ao gerar o PDF do Centro de Serviço (e os separados por obra), salva direto na raiz dessa pasta do LOTE, para qualquer usuário, com aviso de onde salvou. Se a pasta do lote ou o relatório não existir, avisa. Métodos: `_csc_buscar_pasta`, `_csc_lantek_base`, `_csc_achar_pasta_lote`, `_csc_achar_relatorio`; `_csc_gerar_pdf` salva no destino quando veio do Buscar Pasta (senão mantém o "Salvar como"). Conferido com a pasta real do LOTE 724.
- **V401** (pacote Python 106) — Privacidade de quem pede relatório do Focco. Antes, a fila `focco_relatorios` guardava `pedido_por` = nome de quem pediu (e a `mensagem` da ponte levava o nome), e qualquer usuário ativo lia a tabela → um colega via que foi você. Agora: (1) nova tabela `focco_auditoria` (uid=auth.uid(), usuario, obra, sub_trecho, acao, quando) com RLS — cada usuário lê só os seus (uid=auth.uid()), o administrador (TI) lê todos; (2) os três `pedir()` (Análise, Gerenciamento de roteiro - ERP, Gerar relatórios das ordens) gravam o nome na auditoria, não na fila; (3) a fila deixa de ter o nome (pedido_por fora, mensagem da ponte sem nome, aviso de pendente sem "por <nome>"). Os relatórios seguem compartilhados (fila por obra/pacote). O registro completo das consultas em si continua no servidor do pro-consulta/Focco (TI).
- **V400** (pacote Python 105) — CORREÇÃO: o app.py da V399 tinha erro de sintaxe (uma troca de texto pegou também a rota /api/pc/roteiro_salvar). O PPCPM atualizou para o pacote 104, reiniciou e não abriu mais ("127.0.0.1 recusou a conexão"), e como o sistema não abria também não conseguia se atualizar. Corrigido no repositório e o app.py trocado direto no PC do Wadson. Prevenção: teste `testes/test_compila_tudo.py` (compila todo .py e importa o app.py) — publicação só com ele passando. Tela: `__recarregarSeguro()` — "Atualizar agora", F5 e Ctrl+R (tela e abas) só recarregam depois de 2 respostas do /api/status; se o servidor sair do ar com a tela aberta aparece "SISTEMA PPCPM - AGUARDE · Reiniciando o sistema…" (com relógio) e some quando ele volta.
- **V399** (pacote Python 104) — Gerar relatórios das ordens, quadro 1: botão **Buscar relatório** (ao lado do Limpar). Pede o pacote e puxa do Focco o "Relatório de Ordens Liberadas x Demandas" (relatório dinâmico 7002) SEM os filtros FINAL=0,1 e UM=KG, pela Ponte Focco (fila focco_relatorios com obra='LIB' + pacote; partes de 50 linhas; conferência com COUNT no Focco; NOME TRECHO vazio como no Focco). Monta "RELATÓRIO DE ORDENS LIBERADAS X DEMANDAS.xlsx" (título linha 1, cabeçalho linha 4, 26 colunas, números como o Gera Excel), carrega no quadro 1 e salva cópia em Downloads. Barra "Sincronizando com o Focco" com relógio/estimativa/Cancelar no lugar da lista enquanto busca. Aviso: ordens, demandas, obras/trechos, unidades (KG/UN/L), conferência e cópia. Conferido com o arquivo do Focco do pacote 724: 246 linhas, 155 ordens, mesma leitura (131 ordens com posição).
- **V398** (pacote Python 103) — Buscar relatório (Gerenciamento de roteiro - ERP): conferência de que o relatório veio 100%. Depois de puxar, a ponte conta no próprio Focco (mesmas tabelas/ligações do relatório) as operações e ordens do pacote e compara com o que chegou (e checa linhas repetidas); se não bater, puxa de novo; se continuar diferente, dá erro "O relatório veio incompleto: X de Y…". O aviso mostra "Conferência com o Focco: OK — 235 de 235 operações / 152 de 152 ordens / 152 de 152 ordens carregadas na tela — Relatório 100% completo" (ícone de alerta se algo não bater). Conferido no Focco: pacote 724 = 235 operações, 152 ordens.
- **V397** — Análise DBF x Focco: obra e sub-trecho aparecem sempre com traço — "2141-106-22" (antes "2141 106-22" na barra Sincronizando e "2141 / 106-22" nos avisos). Vale para barra de sincronização, avisos de buscar/sincronizar/cancelar/erro e exemplos dos campos.

## 2026-12-08
- **V396** (pacote Python 102) — Ponte Focco: mensagens técnicas em inglês viram português (ex.: "the response stream ended before the remote server answered" → "a conexão com o servidor do Focco caiu antes da resposta"; timeout, sem rede, 502/503, acesso negado, ORA-xxxxx). Tradução no Python (`ponte_focco.traduzir`, o log guarda o original) e na tela (`ptErro`, para mensagens antigas gravadas no banco). Quando a conexão cai no meio, cada parte da consulta é repetida até 3 vezes (`_chamar_tentando`, espera 3 s e 6 s) antes de dar erro.
- **V395** — Gerenciamento de roteiro - ERP: a barra "Sincronizando com o Focco" e a linha verde "Carregado com sucesso" saíram da barra do relatório (encavalavam nos botões Buscar relatório / Atualizar base) e foram para o quadro de cima, à esquerda dos contadores (ordens carregadas, centros, operações, na edição). O nome do arquivo volta a aparecer normalmente na barra do relatório.
- **V394** — Gerenciamento de roteiro - ERP: o aviso "Relatório gerado com sucesso" não mostra mais o caminho do arquivo; termina só com "Cópia salva na pasta Downloads." (a cópia continua sendo salva).
- **V393** — Análise DBF x Focco: o botão **Cancelar** saiu do título do quadro 02 e foi para dentro da barra "Sincronizando com o Focco" (à direita, vermelho), igual ao Gerenciamento de roteiro - ERP. Só aparece durante a busca; some quando o relatório chega.
- **V392** — Gerenciamento de roteiro - ERP: o Buscar relatório deixou o aviso de aguarde e passou a usar, no meio da barra do relatório, a mesma barra "Sincronizando com o Focco" da Análise (pacote, relógio com estimativa, "passou da estimativa", status e botão **Cancelar** vermelho). No fim fica a linha verde "05 - RELAÓRIO SITUAÇÃO DAS ORDENS (APONTAMENTOS) - pacote N · X ordens (sincronizado).xlsx — Carregado com sucesso" (some ao usar Atualizar base).
- **V391** — Análise DBF x Focco, quadro 02 (Export FOCCO - ERP): botão **Cancelar** no canto direito do título (vermelho só enquanto sincroniza). Pergunta antes; para a espera na tela e marca o pedido no banco (status "erro" com "Busca cancelada por <usuário>", ou volta para "pronto" se já tinha relatório salvo), assim a ponte não consulta mais o Focco para ele.
- **V390** (pacote Python 101) — Buscar relatório (Gerenciamento de roteiro - ERP): salva cópia na pasta Downloads de quem buscou, "05 - RELAÓRIO SITUAÇÃO DAS ORDENS (APONTAMENTOS).xlsx" (substitui a anterior; se estiver aberta no Excel, grava com a hora no nome). PPCPM instalado grava por POST /api/pc/focco_sit_salvar; navegador/rede baixa pelo navegador. Aviso agora diz "N ordens, com M operações (cada linha é uma operação/SEQ)" — 67 linhas do Excel = 49 ordens.
- **V389** (pacote Python 100) — Gerenciamento de roteiro - ERP: botão **Buscar relatório** (à esquerda de "Atualizar base BI_PROD_V2"). Pede o nº do pacote e puxa do Focco o "Relatório Situação das Ordens (Apontamento)" (relatório dinâmico 6655) com PACOTE = nº e FINAL sem filtro, pela Ponte Focco (mesma lógica da Análise: pedido em focco_relatorios com obra='PCT' e sub_trecho=pacote; o PC do administrador puxa pelo pro-consulta em partes de 100 linhas). Monta o .xlsx "05 - RELAÓRIO SITUAÇÃO DAS ORDENS (APONTAMENTOS)" igual ao Gera Excel e carrega como base; aviso "Relatório gerado com sucesso" com selo do tempo. Aguarde com relógio. Conferido: pacote 723 = 67 linhas / 49 ordens do Excel do Focco.
- **V388** — Gerenciamento de roteiro - ERP: subtítulo agora "PCP · [ícone] Relatório Situação das Ordens (Apontamento) · abre o envio no intranet" e a barra da base passou de "Base de ordens (BI_PROD_V2 ou Situação das Ordens):" para "Relatório Situação das Ordens (Apontamento):" — o usuário já sabe qual relatório puxar no Focco.
- **V387** — Alteração de Roteiros / Gerenciamento ERP: mudar a Ação (Manter/Substituir/Excluir) não trava mais — só a linha alterada é redesenhada e a lista de operações de cada campo só é montada quando o usuário abre o campo (60 ordens: de ~4 s para ~10 ms). Aviso "SISTEMA PPCPM - AGUARDE" (Carregando ordens) agora arrasta, estica pelas bordas e expande com duplo clique, igual às outras janelas.

- `c75bdf6` V386: Roteiros — Pré-visualização estilo ERP + aviso Carregando ordens no padrão do sistema
- `d5f8992` V385: Roteiros — linhas de cada ordem no visual de ERP
- `d755a23` V384: Roteiros — ícones de linha no lugar dos emojis
- `2f685d4` V383: Roteiros — títulos centralizados + quadro 2 Editar alterações estilo ERP
- `fea0346` V382: Roteiros — lista de ordens com visual de ERP
- `dfeb4bb` V381: Análise DBF x Focco — abas Por Grupo LIC / Por Marca no tema do botão Histórico
- `5b9cccd` V380: Alteração de Roteiros — rótulo "Relatório Situação das Ordens (Apontamento)"
- `dc1dd8b` V379: Impressão Casada | Multi obra — botão Limpar no Resultado (pacote 99)
- `4b1c1db` V378: Fluxo 04 — botão Limpar no quadro 3 (pacote 98)
- `e23eacb` V377: Limpar do quadro 3 (Centro de Serviço / Grupo LIC) também tira a barra do arquivo salvo
- `eee6181` V376: Fluxo 04 — campo Nome do arquivo de saída (pacote 97)
- `bf16641` V375: Centro de Serviço — campo Nome do arquivo de saída (pacote 96)
- `449c896` V374: abas de Produção — cada aba só mostra o arquivo que ela gerou
- `233a08d` V373: A.D.C LOTE — obra em outro lote = revisão (só informa)
- `1715503` V372: A.D.C LOTE — lotes depois do 9999 sobem e a obra repetida sai do 9999 (pacote 95)
- `d741939` V371: A.D.C LOTE — colunas ajustáveis automaticamente ao maior texto
- `24dbd20` V370: A.D.C LOTE — abre sem linha, OK / LOTE ATRIBUIDO automático, listas claras, botão Puxar validação
- `385a52a` V369: A.D.C LOTE — obra do 9999 sai do 9999 e entra no lote novo; lote padrão = próximo lote (pacote 94)
- `b9eaee3` V368: Tela inicial — botão A.D.C LOTE (grava as obras do lote direto na planilha de pacotes; PREP/ÑPREP pela validação) — pacote 93
- `ec2cbda` V365: Histórico — títulos das colunas centralizados
- `d588cd9` V364: janelas ajustáveis pelas bordas + duplo clique no título expande; Histórico sem rolagem lateral
- `823476e` V363: Análise DBF x Focco — botão Histórico das validações

## 2026-12-07

- `9ac38cf` V362: Exportar Excel da Análise DBF x Focco salva direto na pasta da obra (pacote 91)
- `3f25d27` V361: Ponte Focco busca relatórios grandes em partes (pacote 90)
- `fa99b92` V360: selo de tempo do aviso do Focco com texto preto
- `3f50271` V359: aviso "carregado com sucesso" do Focco mostra o tempo que levou
- `19bfb2c` V358: Tela inicial — Status mostra Entregue quando marcada como impressa
- `dc5dd27` V357: Ponte Focco pelo PC — sincronização automática pelo pro-consulta (pacote 89)
- `5e1f522` V356: Análise DBF x Focco — temporizador na sincronização com o Focco
- `7d6603e` V355: Tela inicial — coluna Impressão: Impressa nos pacotes normais, Validada só no 9999

## 2026-12-04

- `d8be245` V354: Sincronizar com animação esperando o relatório e carregando sozinho
- `0c3dcf4` V353: Análise DBF x Focco — Limpar no fim dos dois quadros
- `02eee45` V352: Análise DBF x Focco — Cancelar a busca pela obra (pacote 88)
- `c9e00fc` V351: Análise DBF x Focco — Buscar relatório (do banco) e Sincronizar (pedido ao administrador); tabela focco_relatorios
- `65b7fcf` V350: Buscar pela obra — quadro de busca com barra e N encontrados, só durante a busca
- `f23b45a` V349: Buscar pela obra — L1 e L2 juntos (CSV de dentro dos .zip), pacote 87
- `1d84b00` V348: Buscar pela obra sem X:\ ; botões Adicionar DBF, Buscar pela obra, Limpar (pacote 86)
- `b894bd3` V347: Análise da DBF x Focco — Buscar pela obra (acha a DBF CSV nas pastas da rede, pacote 85)
- `3841ea3` V346: setor da peça perfilada, TOTAL das DBF sem referência circular, Espelhar DXF com comparação mais precisa (pacote 87)
- `d62d098` V345: igual ao app da rede de 04/12 — Perfiladeira sempre Não Preparação, escada de lança acima de 3,00 mm, Espelhar DXF com verificação pelo desenho (pacote 86)

## 2026-12-03

- `354cce6` V344: Roteirizador / Gerar relatórios — AVISOS ROTEIRIZAÇÃO é a 1ª aba do Excel e abre sozinha (pacote 85)
- `51d844f` V343: Centro de Serviço — Limpar no PDF do Pacote e na lista Desenho / Espessura / OF (pacote 84)
- `dda5430` V342: ERP — quadro Gerar PDF em sequência na Conferência por CNC; avisos da Produção no padrão
- `01d52c3` V341: Roteirizador / Gerar relatórios — igual ao app da rede de 03/12: aviso SEM ROTEIRO + fluxo sugerido pelo tamanho, TEM FURO?/TEM DOBRA? editáveis, logo com novas tentativas, Pillow automática (pacote 83)
- `ba9fe67` V340: Tela inicial — coluna Impressão mostra Validada (era Impressa)
- `cae7b4d` V339: borda do quadro selecionado na cor do quadro (Obras Validadas azul)
- `638d76d` V338: Tela inicial — clicar em Obras Validadas filtra só as validadas do 9999

## 2026-12-02

- `ffc1a48` V337: Tela inicial — quadro Obras Validadas; validar obra do 9999 com confirmação
- `6831f6c` V336: Corte Inteligente — nova aba **Editar peça** (`corte/edicao_peca.py` do app da rede de 02/12): corte manual de peça avulsa por tamanho, posições, N partes iguais ou clique na peça; partes gravadas ao lado do DXF (pacote 82)
- `5956657` V335: Tela inicial — quadrado marcado mostra Validada no Peso LIC / lote
- `ea7f7d5` V334: Emitir etiqueta — DATA centralizada; OBSERVAÇÃO editável em cada linha

## 2026-12-01

- `bcbfbb6` V333: avisos SISTEMA PPCPM (ATUALIZAR / AVISA / perguntas) no modelo padrão cinza
- `a4a47bf` V332: impressas/pendentes do setor contam só as etiquetas do setor
- `06e0d40` V331: quadro ao passar o mouse em Pacote / Máquina-Setor (obras no setor, total, impressas, lista)
- `eaf30b4` V330: Impressão de Etiquetas — filtro **Máquina / Setor** mostra quantas obras tem em cada setor do pacote (ex.: CENTRO DE SERVIÇO 6 obras); com um setor escolhido o indicador mostra "N obras no setor · M ao total"
- `2b75969` V329: Roteirizador — peças **JOIST/PROJOIST** dos trechos 11 e 12 saem no setor **PROJOIST** (não LAMINADOS), igual ao app da rede de 01/12 10:50 (pacote 81)
- `b47ae2b` V328: Emitir etiqueta — título STATUS filtra Todas / Impressas / Pendentes
- `45ab851` V327: Ajuda, avisos, perguntas e Operador da Impressão de Etiquetas no padrão de janela
- `425ff61` V326: Configurações da etiqueta no padrão do sistema (título, arrastar, botões Esc/Enter)
- `6c716b5` V325: grupos (PERFIL L, U/C, PS, OBRAS JOIST) e DEMANDA fora do filtro Obra; só em Máquina / Setor
- `7983f34` V324: confirmação do Limpar histórico no padrão do sistema
- `af837b2` V323: Impressão de Etiquetas — botão Limpar histórico (apaga tudo, com confirmação)
- `2c3899c` V322: Etiquetas personalizadas — editar direto na etiqueta da prévia (nome, lote, texto extra até 2 linhas)
- `f286ba0` V321: Etiquetas personalizadas — sem setores; etiquetas salvas (nome + lote) só nesta aba; edição junto da prévia; janela arrastável
- `0cae3a3` V320: Impressão de Etiquetas — indicador depois do DEMANDA/LCT, só "N obras ao total"
- `75b48e9` V319: Impressão de Etiquetas — indicador "X de N obras impressas" do pacote embaixo do filtro Obra
- `7f0779b` V318: Impressão de Etiquetas — filtros em cascata (pacote → obra / etapa / máquina-setor só do pacote)
- `7b024ea` V317: Impressão de Etiquetas — importação junta sozinha: PERFIL L (L1+L2), PERFILADEIRA U/C, PERFIL SOLDADO (PS PREP/ARMAÇÃO), OBRAS JOIST (setores Joist e trechos 11/12) — uma etiqueta por pacote
- `faa61b8` V316: Gerar relatórios das ordens — **avisos de roteirização ajustáveis** (`avisos_roteirizacao.py` da rede): abas **REGRAS AVISOS** (R1–R7, liga/desliga e limites em mm) e **AVISOS ROTEIRIZAÇÃO** (colunas amarelas para ajustar), coluna AVISO ROTEIRIZAÇÃO em Não Preparação e Ordens x DXF, faixa vermelha na ROTEIRIZAÇÃO FOCCO, contador no Resumo (pacote 80)
- `01e4802` V315: Gerar relatórios das ordens — nova aba **DET. PCT** depois de GESTÃO À VISTA (`det_pct.py` da rede): detalhe do pacote com fórmulas sobre a DBF AGRUPADAS e filtros nas células azuis (pacote 79)
- `55b4064` V314: Roteirizador — procura de pastas na rede com limite (não trava); relatório gravado com segurança em pasta de rede (sem sobras .tmp); arrastar e soltar não derruba o programa (pacote 78)
- `1a3ad51` V313: Roteirizador — **esticador** por qualquer forma do nome (E-3, E 3, E_3, E3, E3_U) ou descrição "ESTICADOR", limite 800 mm pelo maior comprimento; **dobradeira** PQ/3M/6M pelo maior valor entre COMP, LARG e DXF (pacote 77)

## 2026-11-30

- `63a3128` V312: Impressão de Etiquetas — "Nomes personalizados" no estilo das abas; campo **Cópias** (− / +, 1 a 99) ao lado do Cancelar
- `d332e5b` V311: Nomes personalizados — prévia e lista mudam na hora; lista grava sozinha; botão **Imprimir** (Enter) imprime direto; Cancelar (Esc)
- `e4fe85a` V310: Nomes personalizados — colunas SETORES e LOTE editáveis (setor digitado à mão; o nome vale só para os lotes escolhidos ou TODOS)
- `174f8d0` V309: Impressão de Etiquetas — botão **Nomes personalizados** (2ª tela): o usuário cria o nome da etiqueta, escolhe os setores e o tipo (uma por pacote / uma por obra)
- `824fd5d` V308: corrige os números de versão (o envio 819fa74 tinha voltado para "Versão 301" / pacote 69); pacote 76
- `819fa74` V301 (2º envio, 10:46): Relatório de ordens — GESTÃO À VISTA nova e GRÁFICOS NÃO PREP no padrão novo (`gestao_vista.py`, roteirizador e `modo_embutido.py` da rede de 30/11 09:25)
- `c191332` V307: todas as telas — Atualizar/fechar o sistema pergunta se a tela ainda está processando (pacote 75)
- `0a3d10b` V306: Produção — nova aba **Impressão - Centro de Serviço** (pg23): ordens do setor CENTRO DE SERVIÇO por desenho (aba BASE DE DADOS, sem misturar desenhos) e espessura; PDF ou um PDF por obra (pacote 74)
- `0659161` V305: Gerenciamento de roteiro - ERP — aviso **ALTERAÇÃO DE ROTEIRO CONCLUÍDA** depois de clicar em Enviar Planilha no intranet (o sistema só observa) (pacote 73)
- `0e72e1f` V304: Corte Inteligente — **Edições especiais** (padrão geral + regras por peça), peça vertical girada (contra-flecha, pontas em ângulo), **aproveitamento de chapas** (campo Espessura, 0 = nome da pasta); Plano de chapas (.xlsx) na Downloads (pacote 72)
- `ef7b688` V303: Visualizador DXF — teclas **1–5** mandam a peça para Fluxo 1/2/3/4/LASER (cria a pasta se faltar); pasta LASER reconhecida como fluxo; janela de pastas do app não trava (pacote 71)
- `3a4ee0f` V302: Conversor CAM → DXF — Cancelar (leitura e conversão), conferência de cada DXF (medida × cabeçalho do CAM), abas **Visualizador CAM** e **Filtrar / Pesquisar**; caminho com subpasta CAM aceito (pacote 70)
- `0a567c8` V301: Gerar relatórios das ordens — código do app da rede (30/11): cartão **DBF das obras** (busca nas pastas raiz fixas, Listar PCT, Adicionar arquivos) → abas CDI_PROG_PCT, CLEBER_TS x VM x VP x PERFIL e DBF AGRUPADAS (última); escada de lança (subtrecho 55, 4,75 mm); Excel salvo mais rápido (pacote 69)
- `8c29dd1` V300: etiqueta de grupo — nome que não cabe numa linha (PERFIL L - PROJOIST) sai em 2 linhas; corrige letras sobrepostas na Zebra
- `416ebed` V299: Impressão de Etiquetas — novo grupo PERFIL L - PROJOIST (setor PERFILADEIRA BANZO JOIST), uma etiqueta só por pacote
## 2026-11-27

- `be52102` V298: Impressão de Etiquetas — títulos das colunas centralizados
- `5cca07f` V297: todas as tabelas de todas as abas — clicar marca a linha (faixa azul) e a célula; setas ↑ ↓ ← → movem a seleção
- `d07c8e5` V296: código novo do app da rede (roteirizador v19.4 de 26/11) — Gerar relatórios das ordens gera pelo Python no sistema instalado (sequência divergente, ORDEM MANUAL/ULT.PROC, ordem repetida, concatenar só ordem numérica, peso líquido, xadrez, guarda-corpo, gráficos, CSC, GESTÃO À VISTA); Roteirizador DXF atualizado; saída na Downloads
## 2026-11-26

- `f183355` V295: Gerar relatórios das ordens — cabeçalho do Resultado (Ordens no relatório | Qtde | Abas do Excel | Linhas) centralizado; ícones de linha no registro, status, faixa de erro e botão Baixar Excel
- `a8dec8e` V294: janela PPCPM - ARQUIVOS (todas as abas) — campo Nome/Pasta editável: digitar ou colar nome ou caminho completo e Enter, como no Explorador
- `9702ee2` V293: botões de ação dentro das tabelas no padrão do sistema, com ícone de linha no lugar do emoji
- `cc3c162` V292: cabeçalho das tabelas no tema da Tela inicial também no Grupo LIC, Fluxo 04 e apps da Preparação fábrica
- `2d4f4b1` V291: Impressão - FLUXO 04 — 'Gerar um PDF separado por obra' sempre clicável; Limpar no PDF do Pacote
- `7342d8a` V290: Impressão Grupo - LIC — botões Limpar no PDF do Pacote e na árvore Obra / Grupo LIC / Tipo / Espessura / OF
- `4a88462` V289: mensagens de status das abas de Produção com ícones de linha (padrão ERP) no lugar dos emojis
- `1d5257e` V288: avisos no padrão do sistema (botão cinza com Enter/Esc); PDFs da Impressão Casada e Multi obra com Sistema.ppcm no nome
- `3e60464` V287: versão nova não apaga o trabalho — espera terminar o que está rodando, guarda todas as abas e devolve depois
- `d574283` V286: arquivo aceito no mesmo formato em todas as abas (verde claro, barra verde, texto escuro); cabeçalho dos resultados da Impressão Casada e Multi obra no tema da Tela inicial
- `fa34a58` V285: Impressão Casada e Multi obra — arquivo aceito em verde (✓), mesmo formato do aviso das pastas raiz
- `8e398b0` V284: Impressão Casada | Multi obra — botão Limpar no Relatório do Lantek
- `62ff567` V283: Impressão Casada - ERP — Limpar no PDF das Ordens e na Conferência por CNC; Atualizar apaga todos os dados da aba (também no Python)
- `f1a5b1e` V282: arquivos gerados em todas as abas vão para a pasta Downloads do usuário (Produção, Conversor CAM, salvar como)
- `3dc1d44` V281: Multi-Obra trazida do app da rede — CNC com peças de várias obras, bloqueio Lantek com 'gerar mesmo assim', PDF já A4 não é reescrito
- `e4c40cc` V280: nome da Base gerada = PPCPM_Programação-Fábrica_Sistema.ppcpm_LOTE_<lote>_<aammdd>
- `096ab71` V279: Listar PCT confere cada obra lida com as OF-TRECHO da planilha de pacotes (2170-22-01 lido errado vira 2170-2-01)

## 2026-11-25

- `3c99f5e` V278: Base gerada — Alterar Fonte de Dados em cada tabela dinâmica (DBF!$A$9 até a última linha com dado) e atualizar todas; filtros PREP_Lista (X) e CDI (LIC, vazio); Classificar com cabeçalho e níveis salvos na DBF
- `45bbc7f` V277: Base gerada — tabelas dinâmicas leem DBF!$A$9 só até a última linha com dado; classificação só nas linhas de dado + recálculo completo antes de atualizar
- `2ea2614` V276: quadro de aviso da Base gerada lista as atualizações da planilha (DBF classificada, tabelas dinâmicas, filtros, data, abas)
- `2508f28` V275: Planilha Base — regras fixas do vídeo: classifica a DBF, filtros fixos (CDI, CLEBER, Quadro), data H5 da PREP_Lista, nomes e cores das abas (FOCCO_VISION_NDPCP399)
- `329999f` V274: Agrupador | Base — botão Listar PCT ao lado das obras (lê o print e lista as OF-TRECHO em Obra(s)); digitar à mão continua
- `52d5b48` V273: Agrupador | Base — pastas raiz das obras fixas no sistema + aviso quando o PC não acessa

## 2026-11-24

- `20d77e0` V272: Agrupador | Base — ícone da Base fixa (banco de dados com cadeado, no padrão do sistema) no lugar do emoji
- `1152406` V271: Agrupador | Base — a base gerada vai para a pasta Downloads do usuário
- `6318807` V270: Agrupador | Base — cabeçalho da tabela do consolidado no tema da Tela inicial (cinza claro, texto preto)
- `b88d532` V269: Agrupador | Base — andamento e relógio do tempo ao lado de Atualizar a planilha LANTEK_SKA agora
- `6bdd9b1` V268: planilha LANTEK_SKA rev.02 dentro do sistema (cópia de trabalho em dados_locais quando o Google Drive não está no PC)
- `3fd18b8` V267: Agrupador | Base — Base fixa rev.22 dentro do sistema; quadro Planilha Base só com a Base fixa
- `b015e59` V266: janelas de pergunta (ex.: Atualizar) com botões no padrão do sistema, iguais ao Buscar e Carregar
- `94f0347` V265: Agrupador | Base — andamento (Gerando / Cruzando resultados…) também ao lado de DBFs a agrupar
- `598fa8b` V264: Análise DBF x FOCCO — o nome do arquivo de saída se atualiza a cada Analisar (OF/trecho da DBF/relatório)
- `cf22d25` V263: Tela inicial — coluna Observação editável (fica no servidor, não mexe na planilha)

## 2026-11-23

- `c0c4bc2` V262: Impressão de Etiquetas — COD ITEM TB_PREP vira o setor TUBO (etiqueta própria, como PERFIL L / PERFIL SOLDADO / PERFIL U/C)
- `1027f26` V261: Visualizador DXF e Criar Pasta / Auditoria rodam dentro da aba — os 7 apps da Preparação fábrica no padrão do sistema
- `1b2ceea` V260: Renomear DXF, Conversor CAM → DXF, Espelhar DXF e Corte Inteligente rodam dentro da aba
- `9244f1c` V259: Roteirizador DXF roda dentro da aba (Roteirizador, Relatório de divergências, Peso por fluxo, Verificador)
- `71eaa72` V258: janela Verificação da instalação (e Alteração de LOTE / Bloco de notas) volta a ser arrastável
- `edbcdd2` V257 / pacote 44: menu Planejamento vira Preparação fábrica com 7 apps (Roteirizador, Renomear, Conversor CAM, Espelhar, Corte Inteligente, Visualizador, Criar Pasta/Auditoria)
- `72f4b95` docs: documento de requisitos do fluxo de trabalho e padrões (para reutilizar em projeto novo)

## 2026-11-19

- `0720169` V256: Etiquetas — sem o aviso Impressão enviada depois de imprimir (a confirmação antes já basta)
- `5355b37` V255: Etiquetas — Confirmar impressão no modelo do sistema (impressora em etiqueta, Esc/Enter), arrastável
- `e9d432f` V254: Etiquetas — IMPORTAR DADOS já vai direto para Emitir etiqueta; sai o botão Ir para Emitir etiqueta
- `7603414` V253: quadros Impressão enviada e Formato inválido/erro com a faixa colorida em cima do título (mesmo padrão da Selecionar impressora)
- `7b0a802` V252 / pacote 43: Selecionar impressora no modelo novo (busca, tabela Impressora/Conexão/Situação, grupos Etiquetas/Documentos/Arquivo, faixa azul em cima)
- `672fd53` V251: Etiquetas — aviso 'Impressão enviada' no modelo do sistema (contador, pacote/etapas, impressora) com botão Reimprimir
- `eda0d3a` V250: Etiquetas — barra de situação (importadas · pacote · operador · impressora) no resumo; sai o selo de etiquetas e a linha de status abaixo
- `087304d` V249: Etiquetas — resumo da importação aparece dentro do quadro 1 (padrão 'Carregado com sucesso'), sem janela por cima
- `d79a6f6` V248: Etiquetas — resumo da importação no modelo novo (faixa verde, tabela com ícones, botão Ir para Emitir etiqueta)
- `f983cbb` V247: quadro 'Formato de documento inválido' no modelo novo em todas as abas (arquivo recusado e erros de arquivo do sistema), com 'Escolher outro arquivo'
- `ea0dacc` Pacote 42: instalação de bibliotecas mais rápida — pymupdf fixo em 1.x (2.x baixava onnxruntime/layout, +100 MB) e opcionais instaladas por último

## 2026-11-18

- `09e2002` V246: Entrar com Google + e-mail corporativo cria/ativa o cadastro sozinho (sem chave); cadastro normal continua igual
- `731cad7` V245: com zoom próprio, janelas e abas se reajustam inteiras (altura/largura da tela divididas pelo zoom)
- `53b856c` V244: zoom próprio em todas as abas (Ctrl+rodinha / Ctrl +/−/0 sobre a aba), sem mexer na tela principal
- `d38656d` V243 / pacote 41: Alteração de LOTE sem barras de rolagem; janelas separadas com zoom próprio (Ctrl+rodinha, Ctrl +/−/0)
- `8f0a9a6` V242: Alteração de LOTE — Impressa/Pendente no modelo da Tela inicial (selo branco com bolinha)
- `5cb0716` V241: Alteração de LOTE no padrão do sistema (quadros com faixa de título, tabela clara, selos com ícone, faixa colorida por obra)
- `4e608c1` V240 / pacote 40: só um aviso de atualização — o app instalado também usa a Atualização obrigatória
- `96102bf` V239: Blocos de notas — botões no tema claro com letra preta, Salvar .txt azul, ícone do título branco
- `90511e8` V238: Blocos de notas — botão Listar PCT lê o print do pacote (OCR) e preenche OBRA/DBF/Nº PEDIDO/LIBERAÇÃO por obra
- `8f357c6` V237: ajuste automático da altura da aba preservando o tamanho original (sem barra de rolagem de fora)
- `66a1447` V235: barra de rolagem da janela — menu sem altura fixa e área da aba se ajusta sozinha ao tamanho real da tela
- `1285e89` V234: Gerenciamento de roteiro - ERP com o Sistema online ao lado do Atualizar e título no centro
- `fe36a15` V233: botão Atualizar de todas as abas no tema dos botões
- `640119c` V232: menu lateral não aumenta mais a janela (sem barra de rolagem de fora em nenhuma aba)
- `d0777a3` V231: Regras em massa (Alteração / Gerenciamento de roteiro) no tema dos quadros, abas e filtros
- `5189caf` V230: avisos de erro no idioma escolhido pelo usuário (pt/en/es) em todas as abas
- `c7933a8` V229: Análise DBF × Focco — títulos das colunas da tabela no centro
- `e05fd77` V228: Tela inicial — tabela um pouco mais baixa para não aparecer barra de rolagem na janela
- `2ba3717` V227: aviso de Atualização obrigatória no tema Projeart (Agora como padrão, contagem, salva e restaura a tela)
- `b1fcc17` V226: cabeçalhos das tabelas (Roteiros, Etiquetas, Engenharia…) no tema dos botões
- `1a4aed5` V225: Tela inicial — seletor do pacote no modelo do Fluxo alvo
- `4a1d4a6` V224: quadros no modelo do Agrupador em todas as abas (Produção, Análise DBF, Roteiros, Intranet, Etiquetas, Engenharia)
- `b185165` V223: Impressão Casada - ERP — quadros, cartões e listas no mesmo modelo do Agrupador
- `1d3cac7` V222: Agrupador | Base — corpo dos quadros na cor do fundo da página
- `3020061` V221: Roteirização — fundo do quadro na mesma cor do fundo da página
- `d067470` V220: Roteirização produção — quadros no mesmo modelo do Agrupador
- `910ac34` V219: Agrupador | Base — quadros no modelo cinza com faixa de título
- `de92930` V218: Tela inicial — faixa da planilha volta com a borda azul; trocar planilha / ler agora no modelo anterior
- `151083f` V217: Tela inicial — faixa da planilha, botões e busca no tema dos botões
- `d950645` V216: Etiquetas — PERFIL SOLDADO vira uma etiqueta só por pacote, sem obra (igual PERFIL L)
- `a4aaf4f` V215: cartões de KPI da Produção no padrão do sistema (ícones de linha, número grande)
- `2963997` V214: Tela inicial — cabeçalho da tabela no tema dos botões
- `1b906b3` V213: todos os botões das abas no tema cinza-azulado claro com letra preta (mesmo do Agrupador)

## 2026-11-17

- `11ebf79` V212: Tela inicial — nomes do cabeçalho da tabela no centro, negrito
- `b3d9ae7` V211: Tela inicial — Alteração de LOTE no modelo dos botões do Agrupador; cabeçalho com letra preta
- `d252990` V210: Roteirização produção — Últimos usados (abre de novo com um clique)
- `cf1b16c` V209: Agrupador — todos os botões e o Nome do Lote no mesmo modelo
- `b911c4f` V208: Agrupador — Adicionar/Testar pasta no mesmo modelo e botões um pouco mais fortes
- `45b74b7` V207: Agrupador — botões principais no modelo claro
- `d437c88` V206: Agrupador — caminho do arquivo aceito fica verde (base, fluxos, FOCCO, SKA)
- `98cc9e8` V205: botões cinza de Produção com a letra preta
- `8d4cfeb` V204: janelas de escolher pasta/arquivo no modelo novo (ícone, separador, validação)
- `b86bb59` V203: Verificação da instalação no modelo novo (e listas de arquivos no mesmo padrão)
- `0a6d373` V202 / pacote 39: Produção com a lógica nova do Validador de Fluxos
- `9e0e58a` V201: Agrupador | Base — cabeçalho da tabela na cor do botão, letra preta
- `b7c4575` V200: Agrupador | Base — cabeçalho da tabela com borda no tema do sistema, letra preta
- `25b8237` V199: Gerar relatórios — arquivo aceito em verde, seletor de pasta do sistema e avisos no padrão
- `4501244` V198: Gerar relatórios — arquivo do Focco aparece embaixo, no mesmo estilo da lista de pastas

## 2026-11-16

- `e4671a4` V197: status das etiquetas no mesmo estilo da Tela inicial
- `e0e6ce4` V196: Impressão de Etiquetas no modelo novo (ícones, tabela, status)
- `24aab8d` V195: Acesso ao Intranet no modelo da imagem 01
- `09ecd66` V194: Alteração de Roteiros no modelo da imagem 02 (tabela no mesmo padrão também no Gerenciamento ERP)
- `ed361f5` V193: Impressão - FLUXO 04 no padrão da imagem 01
- `5943b3d` V192: Impressão Grupo - LIC no padrão da imagem 01
- `876f091` V191: Impressão Casada no padrão da imagem 02
- `f33b3fc` V190: aba Gerenciamento de roteiro - ERP no modelo da imagem 01
- `61c9c92` V189 / pacote 38: nova aba Gerenciamento de roteiro - ERP
- `99f6a52` V188: Impressão de Etiquetas — avisos e Selecionar impressora no modelo do sistema
- `093e8e0` V187: padrão novo (quadros brancos, faixa azul, borda leve, botões cinza-azulado) em todas as abas restantes
- `3eb21aa` V186 / pacote 37: pastas raiz fixadas acham a pasta em qualquer letra (caminho de rede + troca de letra)
- `7c9dc3c` V185: Agrupador | Base — pastas raiz fixadas no servidor para todos os usuários e PCs
- `5e06b21` V184: janelas Blocos de notas e Alteração de LOTE acompanham o tema do sistema (escuro/claro)
- `da9f253` V183: Blocos de notas próprio do sistema (janela própria, abas, salvar/abrir .txt, localizar/substituir, zoom)
- `c7bc241` V182 / pacote 36: botão Blocos de notas em Obras para validar (abre o Bloco de Notas do Windows)

## 2026-11-13

- `b889241` V181: avisos e confirmações no mesmo padrão do aviso de erro (botão cinza-azulado com borda)
- `c75c6c7` V180: avisos de erro no padrão SISTEMA PPCPM - ERRO (faixa vermelha, frase principal e explicação)
- `7aca673` V179: Análise DBF × Focco no padrão novo (quadros brancos, faixa azul, borda leve, botões cinza-azulado)
- `569ef46` V178: menu — grupo aberto dentro de um quadro com borda
- `8db7abc` V177: Agrupador | Base — leve borda preta em todos os quadros (faixa azul mantida)
- `a37470c` V176: Agrupador | Base no padrão novo (quadros brancos, faixa azul, botões cinza-azulado)

## 2026-11-12

- `7d49188` V175: 'só obras em revisão' no mesmo estilo do botão Revisão
- `454228d` V174: etiqueta 'veio do lote' no mesmo estilo (bolinha e borda)
- `f82fafc` V173: leve borda preta nos quadros da Tela inicial
- `608bbf1` V172: Tela inicial — cabeçalho da tabela cinza-azulado e barra da planilha com faixa azul
- `be84f95` V171: etiquetas com bolinha de cor e borda (Tela inicial e Alteração de LOTE)
- `d2946c7` V170: botão Revisão quadrado (Tela inicial e Alteração de LOTE)
- `021128f` V169: etiquetas quadradas também na Tela inicial
- `18f9252` V168: etiqueta Impressa/Pendente quadrada na Alteração de LOTE
- `c9aaa5e` V167 / pacote 35: verificação da instalação — o sistema avisa o que falta no PC e oferece para instalar
- `17be270` V166: pacote selecionado e botão Alterar lote na cor do cabeçalho
- `27ccd2a` V165: cabeçalho da Alteração de LOTE no formato de cores pedido
- `cbf1be1` V164: janela Alteração de LOTE com ícone da Projeart e sem o X duplicado
- `24b44c5` V163: Alteração de LOTE abre em janela própria (pode ir para a segunda tela)
- `4148d64` V162: Alteração de LOTE — janela para mover obras (revisadas) para outro lote
- `1528d72` V161: Observação obrigatória ao colocar obra em revisão e card % impresso obras revisão
- `6ab9639` V160: Tela inicial — tabela única Pacote para revisão, coluna Revisão e quadro Obras para revisão
- `cf045ba` V159: quadro Obras para validar ligado direto no pacote 9999

## 2026-11-11

- `4f62fa2` V158: tema claro — menu lateral e Sistema online visíveis
- `dc1d26f` V157: quadros de aviso no modelo Modal Azul Projeart
- `1ad5cae` V156 / pacote 34: botão Atualizar da Tela inicial zera os pacotes para colocar uma planilha nova
- `84b9845` V155: Tela inicial alinhada e botões trocar planilha / ler agora com borda e sombra
- `5c93b70` V154: Tela inicial — Selecionar todos, filtro TODOS, Obras para validar (coluna D), pesquisa no tema do sistema
- `37928a3` V153: Tela inicial — Pesquisar obra (uma ou várias) e botão Atualizar
- `6ac0fdb` V152 / pacote 33: Tela inicial ligada à PLANILHA DE CONTROLE DE PACOTES ENTREGUES (filtro de pacote, marcação de impresso, % e lista de obras)
- `8c0ee51` Pacote 32: ícones do painel da esquerda da janela de arquivos maiores
- `ffd8516` V151: borda azul das janelas de aviso mais grossa
- `cf0cb7f` V150: borda das janelas de aviso na cor azul do sistema
- `bacacb8` V149 / pacote 31: filtro por coluna na janela de arquivos (como no Explorador); tira os botões Atualizar de dentro das telas
- `0595b3a` Pacote 30: painel da janela de arquivos se ajusta ao maior nome; alça visível; nome completo no balão
- `28fb854` Pacote 29: janela PPCPM - ARQUIVOS com colunas e painel ajustáveis (cursor ↔), tamanho guardado por usuário
- `30f398d` V148: janelas de aviso/pergunta podem ser arrastadas pelo título (abrem no centro; duplo clique volta ao centro)
- `746dd05` V147: pergunta do Atualizar e avisos rápidos no centro, no padrão SISTEMA PPCPM
- `d3e695c` V146: botão Atualizar (modelo claro com ícone) em todas as abas, ao lado do Sistema online
- `b4abf20` V145: telas ficam vivas ao trocar de aba (não perdem dados); botão ATUALIZAR na Multi obra zera a tela
- `101d424` V144: pendências Lantek mostram a obra ao lado de cada posição
- `e30e7e2` V143: Multi obra/Impressão casada — pendência Lantek considera posição + obra (OF/trecho) + lote da ordem
- `8f63d96` V142: tira Capacidade, Indicadores e Relatórios do menu; Qualidade / RNC vira Planejamento RNC

## 2026-11-10

- `986a5ea` V141 / pacote 28: base preenchida sempre pelo Python (aceita fórmulas compartilhadas/matriz); janela nunca monta base grande
- `6d986f9` V140: menu 'Gerar relatórios das ordens'
- `5ce3516` V139 / pacote 27: Gerenciador de roteiros (Relatório de Ordens x Fluxos) no grupo Gerenciador de Roteiros, acima de Alteração de Roteiros
- `b520003` V138 / Python pacote 26: Gerar Base Preenchida montada pelo Python do sistema (sem Out of Memory)
- `aefa5d2` V137: Gerar Base Preenchida sem estourar a memória (aba DBF escrita direto no XML, linha por linha)

## 2026-11-09

- `0b2524f` V136: Etiquetas — filtros digitáveis e setor PERFIL SOLDADO (aba PS PREP, COD ITEM = PS_PREP)
- `7a691e4` Python pacote 25: cópia do drive não se atualiza nem mexe no atalho; gerado/ se recupera sozinho
- `8bafc4b` Python pacote 24: desliga o modo Selecionar da janela preta (pausava o sistema e a atualização)
- `0a4c9ce` Python pacote 23: atualização não trava com 'Acesso negado' em gerado_velho
- `cb7388a` V135: botão Entrar com Google na tela de login (mesma conta do cadastro aprovado)
- `77d5d50` V134: tira a frase da animação obrigatória para quem não é administrador
- `b5ec8b7` V133: botão da animação só para o administrador; administrador principal libera/tira acesso de administrador na aba Usuários
- `2c1a764` V132: pacote atual 700 (teste de atualização)
- `b152caa` Python pacote 22: INSTALAR copia sempre para o PC (mesmo do drive da rede), cria o atalho e instala as bibliotecas
- `26072db` Python pacote 21: atalho da Área de Trabalho volta sozinho; .venv copiado de outro PC é recriado na instalação

## 2026-11-06

- `eb95de0` V131: busca automática por obra acha a pasta da obra mesmo abaixo de subpastas
- `2b0c0bd` Python pacote 20: o Acesso rápido do Windows não trava mais "Adicionar arquivos" / "Adicionar pasta"
- `fc514c7` V130: etiqueta do PERFIL L / PERFIL U/C sem o 1º traço e com o nome mais para baixo
- `b71ebb3` V129: PERFIL L e PERFIL U/C — todas as obras num saco só (uma etiqueta com só o nome)
- `098adc6` V128: filtro PERFIL L junta a mesma obra de L1 e L2 numa etiqueta só
- `d4b494f` V127: Impressão de Etiquetas — filtro "PERFIL L" (PERFILADEIRA L1 + L2)
- `d814b13` V126: tela de login não fica mais "travada" no botão girando

## 2026-11-05

- `0c9fc18` Python pacote 19: escolher pasta sem o aviso "Permitir que este site veja e copie arquivos?"
- `77fe92a` Python pacote 18: PPCPM - ARQUIVOS com pastas fixadas e seleção de vários arquivos (como no Explorador)
- `e35128b` Python pacote 17: janela PPCPM - ARQUIVOS no estilo do Explorador de Arquivos (Windows 11)
- `3fbecef` V125 + Python pacote 16: VISUALIZAR 3D abre como janela de aplicativo (sem barra de endereço)
- `11c929b` V124: VISUALIZAR 3D lê arquivos .CAM da máquina (formato ENTITY4)
- `8f66ba5` V123: VISUALIZAR 3D usa a legenda do desenho (nome do arquivo, soldas e emendas)
- `ea6fca8` V122: VISUALIZAR 3D mostra as furações (furos de verdade + destaque laranja)
- `35c0fd2` V121: VISUALIZAR 3D lê desenhos com texto em traços (AutoCAD SHX) e monta estruturas (viga mestra / treliça)
- `276b1d5` V120 + Python pacote 15: VISUALIZAR 3D na aba Engenharia
- `0b4cb05` V119: nova aba Área de impressão › Engenharia — desenhos PDF de pastas, .zip (e zip dentro de zip), busca por obra na pasta da engenharia (Python), ver, imprimir e baixar juntos
- `b940a7c` Python pacote 14: atualização mais rápida — confere a cada 1 minuto pela Vercel (sem o cache de 5 min do GitHub)
- `8e9168a` Python pacote 13: sistema abre como aplicativo (sem barra de endereço) e janela PPCPM - ARQUIVOS sem about:blank
- `cf41e40` V118: animação na tela de login — carregando no ENTRAR, erro (card treme e campos vermelhos), sucesso (✓ BEM-VINDO verde e card sumindo)

## 2026-11-04

- `06785c9` Python pacote 12: janela PPCPM - ARQUIVOS separada do navegador (arrasta para o outro monitor, reabre onde ficou)
- `c09dcfb` V117: nova aba Produção › Relatórios dos fluxos (Relatório de Ordens x Fluxos, pg13)
- `3be7131` V116: regras de impressão das etiquetas — saquinho, Preparação obra por obra (máquinas em sequência), Não Preparação obra por obra (setor por setor); filtro Etapa
- `6df9449` V115: Impressão de Etiquetas lê o Relatorio_Ordens_Fluxos_LOTE_xxx.xlsx
- `71e25cd` V114 + Python pacote 11: Impressão de Etiquetas direto na Zebra pelo cabo
- `7a8dd26` Python pacote 10: ícone do atalho fixo e atualização arquivo por arquivo (o ícone não some mais)
- `9acc5d2` V113: remove a aba Validação de Peso | Análise; Análise da DBF X Focco - ERP passa para Processo de validação
- `73dc1c2` Python pacote 9: aviso de versão nova também para atualizações do Python; confere a cada 5 minutos
- `e8c8025` Python pacote 8: abrir .zip/.tar/.7z/.rar como pasta na janela PPCPM - ARQUIVOS
- `e43a3f3` Python pacote 7: ícones e textos da barra da janela PPCPM - ARQUIVOS em branco

## 2026-11-03

- `4b4b5a6` Python pacote 6: botão Sair com [S] Sim encerra o sistema por completo neste PC
- `51eebd1` Python pacote 5: janela PPCPM - ARQUIVOS redimensionável, título central no tema do sistema, ícones corporativos
- `b1bee49` Python pacote 4: instalador e abertura sem PowerShell (Bitdefender da empresa bloqueia)
- `0c4715a` Python pacote 3: Arquivos do PC em todos os programas, atualização automática HTML+Python, bibliotecas por seção, instalador com atalho
- `58202df` README: ajusta diagrama
- `8044bc5` Python sem instalações: servidor só com biblioteca padrão, ABRIR_SISTEMA.bat acha o Python sozinho ou baixa um portátil (PC da empresa)

## 2026-10-31

- `cf2e401` Python: ABRIR_SISTEMA.bat para abrir pelo CMD/Terminal do Windows e opção --rede
- `9754e17` V112: lista de Obras com colunas Obra, Sub-trecho, Pacote e Status; obra para impressão em uma linha
- `c318eb6` V111: obra 2139-5-01 em Obras para impressão, aviso de versão nova/atualizada no login e pasta python/ (gerador + app Flask)

## 2026-10-29

- `9c4932c` V110: adiciona Terça Z na barra de Roteirização


<!-- ========== 05_PROCURAR_E_RESTAURAR ========== -->

# 05 — Como procurar e como restaurar

## Procurar rápido
| Quero achar… | Onde |
|---|---|
| Quando uma aba mudou | `04_HISTORICO_DE_VERSOES.md` → Ctrl+F no nome da aba |
| O código de uma aba | `index.html` → Ctrl+F `id="src-pgN"` (número da aba no `02_MAPA_DAS_ABAS.md`) |
| A geração da Planilha Base | `python/ppcpm/producao/validador_fluxos/validador_fluxos_ppcp.py` → Ctrl+F `REGRAS FIXAS` |
| Botões/campos do Agrupador | `index.html` bloco `src-pg2` (`data-w` = campo, `data-m` = ação do Python) |
| Listar PCT (leitura do print) | `index.html` → Ctrl+F `function pctObras` / `pctCorrigir` / `ntListarPct` |
| Apps da Preparação fábrica | `python/ppcpm/fabrica_<app>.py` |
| Versão publicada agora | rodapé do sistema ("Versão NNN") e `versao.json` / `versao_python.json` |

## VOLTAR uma versão (quando algo quebrar)
- **Pelo Claude (mais fácil):** pedir "volte a aba X para como estava na VNNN" ou "desfaça a VNNN".
  O Claude acha o commit no `04_HISTORICO_DE_VERSOES.md` (código entre crases, ex.: `3c99f5e`) e publica uma versão nova com a correção.
- **Pelo GitHub:** em `github.com/lima-prog/WS/commits/main`, abrir o commit da versão → ver o que mudou → "Revert".
- **Um arquivo só:** no GitHub, abrir o arquivo → History → escolher a versão → copiar o conteúdo.
- Nunca apagar o histórico; voltar sempre publicando uma **versão nova** (assim todos os PCs se atualizam sozinhos).

## Restaurar o sistema num PC
1. Rodar `INSTALAR.bat` (copia para `C:\Users\<usuário>\SISTEMA-PPCPM`, cria o atalho e instala as bibliotecas).
2. Se faltar algo: `VERIFICAR_SISTEMA.bat` ou janela **Verificação da instalação** no próprio sistema.
3. Sem PowerShell e sem desligar antivírus.

## Manter este mapa em dia
- A cada versão: 1 linha nova no histórico; regra nova → `03`; aba nova → `02`.
- Pedir ao Claude: **"atualize o mapa do sistema"** — ele regenera os arquivos e salva nos 3 lugares (pasta X:, GitHub `docs/mapa/`, projeto Claude).


<!-- ========== ANEXO A: REQUISITOS_FLUXO_DE_TRABALHO ========== -->

# ANEXO A — Requisitos / Fluxo de trabalho

# Documento de Requisitos — Fluxo de Trabalho e Padrões do SISTEMA PPCPM

> **Para que serve este documento:** registrar, com detalhe, **como** o SISTEMA PPCPM (Grupo Projeart) é construído, publicado, testado e mantido, para que um **projeto novo** siga exatamente o mesmo fluxo e o mesmo padrão visual.
> Ele vale como guia para quem desenvolve (pessoa ou Claude). Situação de referência: **Versão 256 (HTML) / pacote Python 43**, novembro de 2026.

---

## Sumário

1. [Visão geral](#1-visão-geral)
2. [Arquitetura](#2-arquitetura)
3. [Estrutura de pastas e arquivos](#3-estrutura-de-pastas-e-arquivos)
4. [Fluxo de cada mudança (o ciclo de versão)](#4-fluxo-de-cada-mudança-o-ciclo-de-versão)
5. [Versionamento](#5-versionamento)
6. [Testes e conferência](#6-testes-e-conferência)
7. [Publicação e atualização automática](#7-publicação-e-atualização-automática)
8. [Segurança e restrições obrigatórias](#8-segurança-e-restrições-obrigatórias)
9. [Login, cadastro e banco de dados](#9-login-cadastro-e-banco-de-dados)
10. [Padrão visual (tema do sistema)](#10-padrão-visual-tema-do-sistema)
11. [Padrão das janelas de aviso (quadros)](#11-padrão-das-janelas-de-aviso-quadros)
12. [Comportamentos globais obrigatórios](#12-comportamentos-globais-obrigatórios)
13. [Bibliotecas e instalação nos PCs](#13-bibliotecas-e-instalação-nos-pcs)
14. [Comunicação com o usuário](#14-comunicação-com-o-usuário)
15. [Checklist de cada versão](#15-checklist-de-cada-versão)
16. [Como adaptar para um projeto novo](#16-como-adaptar-para-um-projeto-novo)

---

## 1. Visão geral

| Item | Como é no SISTEMA PPCPM |
|---|---|
| Objetivo | Sistema operacional de PCP (Planejamento e Controle da Produção) com várias abas/programas |
| Dono / quem pede mudanças | Wadson (PCP), sempre em português do Brasil |
| Versões do sistema | **Duas, sempre iguais na tela:** (1) **HTML** publicado no Vercel e (2) **Python** instalado nos PCs |
| Fonte única da verdade | O arquivo **`index.html`** na raiz do repositório |
| Banco e login | Supabase (Postgres + Auth + Edge Functions) |
| Hospedagem do HTML | Vercel, publicando sozinho a cada envio ao GitHub |
| Repositório | GitHub (`lima-prog/ws`), branch `main` |

**Requisito central:** qualquer mudança é feita **uma vez** no `index.html`; a versão Python é **gerada** a partir dele. As duas versões nunca podem divergir.

---

## 2. Arquitetura

```
 Pedido de mudança (texto + print)
          │
          ▼
 index.html  ──► git push (main) ──► Vercel publica o HTML (link público com login)
          │
          └─► python/gerar_python.py separa o index.html em partes ──► python/ppcpm/gerado/
                                                                         │
 PC com o sistema instalado ◄── atualizador confere a cada 1 minuto ◄─────┘
 (C:\Users\<usuário>\SISTEMA-PPCPM)   • HTML novo   → regenera as partes
                                      • pacote Python novo → baixa o .zip, troca e reabre
                                      • GitHub bloqueado → pega da Vercel

 Navegador ──► app.py (127.0.0.1:5000) ──► página + ponte.js em cada aba
                  │
                  ├─► /api/pc/...   arquivos do PC (somente local)
                  ├─► /api/prod/... motor Python das abas de Produção (somente local)
                  └─► login e dados: Supabase (o mesmo do HTML)
```

### 2.1 O `index.html`
- Contém a casca do sistema: tela de login, cabeçalho, menu lateral, Tela inicial, avisos e o tema.
- **Cada aba/programa** fica embutido como um bloco:
  ```html
  <script type="text/plain" id="src-pgN"> ...HTML completo da aba... </script>
  ```
  e é aberto num `<iframe srcdoc>` quando o usuário entra na aba.
- **Regra crítica:** dentro de um módulo nunca pode existir `</script` literal. Escrever `<\/script>`. O módulo termina no primeiro `\n</script>` após o início.
- O menu é definido por duas listas: `PROG` (id, nome no menu, título da página) e `GRP` (agrupamento das abas no menu, ex.: `rot:['pg13','pg10','pg15','pg11']`).
- Recursos comuns (tema dos botões, quadros, zoom, tradução de erros, filtro de arquivos) são **injetados em todas as abas** no momento de montar o `srcdoc` — nunca copiados aba por aba.

### 2.2 A versão Python (`python/`)
- `app.py`: servidor só com a biblioteca padrão do Python (abre em `http://127.0.0.1:5000`).
- `gerar_python.py`: separa o `index.html` em `ppcpm/gerado/` (molde, CSS, JS, módulos) e **confere que a remontagem é idêntica**.
- `ppcpm/web/ponte.js`: liga as abas ao PC (janela "ARQUIVOS DO PC", impressão Zebra, aviso de atualização).
- `ppcpm/atualizador.py`: atualização automática (GitHub e Vercel como reserva).
- `ppcpm/producao/`: abas de Produção rodando a lógica Python original de forma *headless* (um PyQt5 "falso" registra o estado dos widgets e a página web desenha esse estado).
- `dados_locais/`: o que é só daquele PC (favoritos, recentes, logs). **A atualização nunca apaga.**

---

## 3. Estrutura de pastas e arquivos

| Caminho | Função |
|---|---|
| `index.html` | Sistema inteiro (fonte da verdade) |
| `versao.json` | `{"versao": "Versão N", "publicado": "<ISO UTC>"}` — lido pelo aviso de atualização |
| `versao_python.json` (raiz) e `python/versao_python.json` | `{"pacote": N, "data": "...", "notas": "..."}` — **os dois iguais** |
| `vercel.json` | Cabeçalho `Cache-Control: public, max-age=0, must-revalidate` (sempre a versão nova) |
| `python/app.py` | Servidor local |
| `python/gerar_python.py` | Gerador + conferência |
| `python/testes/test_sistema.py` | Testes automáticos (pytest) |
| `python/ppcpm/bibliotecas.py` | Lista oficial de bibliotecas por seção (gera `python/bibliotecas/*.txt`) |
| `python/ppcpm/instalacao.py` | Instalação de bibliotecas pela tela do sistema |
| `python/*.bat` | `INSTALAR`, `ABRIR_SISTEMA`, `VERIFICAR_SISTEMA`, `INSTALAR_BIBLIOTECAS`, `BAIXAR_PACOTES_OFFLINE` |
| `docs/` | Documentação (este arquivo) |

---

## 4. Fluxo de cada mudança (o ciclo de versão)

Toda mudança, por menor que seja, segue **sempre** esta sequência:

1. **Entender o pedido.** Normalmente vem com um print com as partes marcadas em vermelho e um texto curto. Ler o print com atenção: o que está marcado é o que muda; o resto **não mexe**.
2. **Localizar no código.** Achar a aba (`src-pgN`) ou a casca. Nas abas de Produção, editar as fontes de montagem e remontar.
3. **Alterar o `index.html`** com a menor mudança possível que resolva o pedido.
4. **Subir a versão:** `const VERSAO='Versão N+1'` no `index.html` **e** `versao.json` (com `publicado` em UTC).
   - Se mudou qualquer arquivo de `python/` que não seja gerado (ex.: `ponte.js`, `zebra.py`, `instalacao.py`), subir também o **pacote** nos **dois** `versao_python.json`.
5. **Gerar e conferir:** `cd python && python3 gerar_python.py` → tem que imprimir **"Conferência: remontagem IDÊNTICA ao index.html"**.
6. **Testar:** `python3 -m pytest -q` (todos passando) **e** teste visual com Playwright (ver seção 6).
7. **Conferir o print do resultado** antes de entregar (abrir a imagem e olhar se ficou igual ao pedido).
8. **Commit e push** na `main`:
   - Mensagem: `VN: <o que mudou, em português>` (+ `/ pacote M` quando houver).
   - Rodapé obrigatório de coautoria (`Co-Authored-By: ...`) e link da sessão, quando houver.
9. **Esperar o Vercel:** repetir `gh api repos/<dono>/<repo>/commits/main/status --jq .state` até `success`.
10. **Responder ao usuário** em português (ver seção 14), **enviando o print do resultado** sempre que ele tiver mandado print no pedido.

> Nunca entregar sem: versão subida, conferência idêntica, testes passando, print conferido e Vercel em `success`.

---

## 5. Versionamento

| Número | Onde | Quando sobe |
|---|---|---|
| **Versão** (HTML) | `VERSAO` no `index.html` + `versao.json` | **Toda** mudança publicada |
| **Pacote** (Python) | `python/versao_python.json` + `versao_python.json` | Quando muda código Python/ponte não gerado |

- Versões são sequenciais e nunca repetem.
- O número aparece no rodapé do sistema ("… · Versão N") — é o jeito de o usuário conferir se o PC já atualizou.
- Ao corrigir algo publicado com problema, **sobe nova versão** (não reescreve a anterior).

---

## 6. Testes e conferência

### 6.1 Automáticos (pytest)
Os testes mínimos que todo projeto deve ter:
- Remontagem do HTML idêntica ao original.
- Número da versão no `index.html` igual ao `versao.json`.
- Gerador funcionando em outra pasta.
- Ponte injetada em todos os programas.
- Regras de negócio da Tela inicial.
- Leitura de pastas/arquivos do PC (com pasta temporária).
- Listas de bibliotecas atualizadas.
- Casos específicos (ex.: ZPL com acento na Zebra).

### 6.2 Visuais (Playwright)
- Subir o app local: `python3 app.py --sem-navegador --sem-atualizar`.
- Abrir com Chromium, **bloquear chamadas externas** (`https`) e simular o login escondendo a tela de login e chamando `go('pgN')`.
- Tirar print da aba alterada (viewport de PC, ex.: 1600×900) e, quando for detalhe, recortar a área.
- Para janelas/quadros: chamar a função do quadro com dados de exemplo e tirar o print.
- Testar interações relevantes: arrastar o quadro, apertar Enter/Esc, digitar na busca, trocar de aba, mudar a altura da janela.
- **Sempre abrir o print gerado** e conferir antes de dizer que está pronto.
- Avisos como "Sistema Buffer" no print de teste são normais (sem internet) e devem ser explicados ao usuário.

---

## 7. Publicação e atualização automática

### 7.1 HTML (Vercel)
- Publica sozinho a cada push na `main`.
- O site é público, mas **só a tela de login** aparece sem conta; os dados ficam protegidos por login + RLS no Supabase.

### 7.2 Aviso "Atualização obrigatória" (único aviso de atualização)
- Aparece no canto superior direito quando há versão nova (checagem do `versao.json`).
- Opções: **Atualizar em: Agora / 1 / 2 / 3 minutos** — **"Agora" é o padrão**.
- Se ninguém mexer em 30 s, agenda sozinho para 3 minutos (contagem com barra vermelha; aviso nos últimos 30 s).
- Etapas: *Salvando o que você estava fazendo → Baixando a versão nova → Reiniciando o sistema*.
- **Salva e restaura** a aba aberta e os campos digitados; depois mostra "Sistema atualizado. Seu trabalho foi restaurado."
- O app instalado (ponte.js) **usa o mesmo aviso** — nunca pode existir um segundo aviso de atualização.

### 7.3 Versão Python nos PCs
- `atualizador.py` confere a cada **1 minuto** (arquivo leve de versão).
- HTML novo → baixa o `index.html` (Vercel primeiro, GitHub de reserva) e regenera as partes.
- Pacote novo → baixa o `.zip` do GitHub, troca os arquivos (sem tocar em `dados_locais/`) e reabre.
- Se o repositório virar privado, o atualizador precisa ser adaptado **antes** (ele depende de GitHub raw/codeload e do Vercel).

---

## 8. Segurança e restrições obrigatórias

1. **Nunca usar PowerShell** em nada do sistema (o antivírus Bitdefender da empresa bloqueia). Usar `.bat`, `cmd` e Python.
2. **Nunca orientar o usuário a desligar o antivírus.**
3. **APIs de arquivos do PC só locais:** aceitar apenas `127.0.0.1`, com cabeçalho `X-PPCPM: 1` e checagem do `Host`.
4. **Modo rede (`--rede`):** outros PCs podem abrir o sistema, mas **nunca** veem os arquivos do PC que serve.
5. **Credenciais e segredos:** quem desenvolve nunca digita, copia ou expõe senhas/chaves pelo usuário; configurar segredos é tarefa do dono. A chave do Supabase no HTML é a pública (anon); a de serviço fica só nas Edge Functions.
6. **Login obrigatório** para qualquer dado; banco com RLS.
7. Mudanças que não podem ser desfeitas (apagar dados, tornar repositório privado, etc.) só com confirmação explícita do dono.

---

## 9. Login, cadastro e banco de dados

- **Login normal:** login + senha (+ "Salvar senha").
- **Cadastro normal (CADASTRE-SE):** login, senha e e-mail corporativo → Edge Function `cadastro` (ação `solicitar`) gera **chave de acesso de 5 minutos** enviada ao administrador; o usuário ativa com a chave (ação `ativar`).
- **Entrar com Google:**
  - E-mail corporativo (`@projeart.ind.br`) e verificado → se for a primeira vez, o cadastro é **criado/ativado sozinho, sem chave** (ação `google`). Login tirado do e-mail (`nome.sobrenome`, com número se repetir), perfil "Usuário".
  - Conta Google de fora do domínio → recusada ("Use o seu e-mail corporativo").
  - Usuário bloqueado continua bloqueado.
  - O administrador recebe e-mail a cada novo usuário criado pelo Google.
- Tabelas principais: `perfis` (id = `auth.users.id`, login único, `ativo`, `aprovado_em`, `admin`) e `solicitacoes`.
- Configurações compartilhadas entre usuários ficam numa tabela de configuração (ex.: pastas raiz das obras), resolvidas por PC via caminho de rede (UNC).

---

## 10. Padrão visual (tema do sistema)

### 10.1 Cores de referência
| Uso | Valor |
|---|---|
| Azul Projeart (faixas, ícones, destaque) | `#0b3d91` (escuro `#082e6e`) |
| Fundo da página das abas | `#eef1f5` |
| Botão padrão (fundo) | `linear-gradient(#e3e8ee, #cdd4de)` |
| Botão padrão (borda / hover) | `#98a3b3` / `linear-gradient(#d9dfe7, #c2cad5)` borda `#808c9e` |
| Faixa de título dos quadros | `linear-gradient(#d7dce3, #c2c9d3)` com linha `#aab2bd` |
| Borda escura dos quadros | `#545659` |
| Campos (input/select) | `linear-gradient(#f3f5f8, #e6eaf0)`, borda `#98a3b3`, texto preto negrito; ao focar fica branco |
| Verde OK / sucesso | `#1e9e4a` · fundo `#dcf5e3` · texto `#15803d` |
| Vermelho erro | `#c62828` · fundo `#fdeeee` · borda `#f1b9b9` |
| Laranja "Validar" | `#ea580c` / `#c2410c` |

### 10.2 Botões
- **Todos** os botões de ação: fundo cinza-azulado claro, borda cinza, **letra e ícone pretos**, cantos 4px, sombra leve.
- Botão desativado: mesmo tema, opacidade ~0,55.
- **Exceções:** abas de navegação (Início/Emitir/Histórico, passos 1/2/3) mantêm o estilo próprio para mostrar a aba ativa; botão principal de uma janela pode ser azul (`#0b3d91`, letra branca) quando o modelo pedir (ex.: "Salvar .txt", "Atualizar agora").
- Botão **Atualizar** do topo de cada aba: mesmo tema dos botões, sempre com o indicador **"Sistema online"** ao lado (verde/amarelo/vermelho).

### 10.3 Quadros (cards) das abas
- Fundo `#eef1f5`, borda `#545659`, **faixa azul de 3px no topo**, cantos 4px.
- Título numa **faixa cinza** própria, com linha separando do conteúdo; badge numerado (1, 2, 3…) em azul.
- Área de arrastar arquivo: fundo `#eef1f5`, tracejado fino `#a3acb8`; ao passar o mouse escurece.
- Aviso de vazio ("nenhum arquivo"): barra cinza `#c9d0d8`, letra preta negrito.
- Arquivo aceito: linha verde clara com "✓ Carregado com sucesso".

### 10.4 Tabelas
- Cabeçalho no tema dos botões (cinza-azulado claro), **letra preta negrito, centralizada**, divisórias `#98a3b3`.
- Linhas brancas alternando com `#f6f7f9`; hover `#eef4fb`; selecionada `#dbe8fb`.
- Faixa colorida de 4px à esquerda da linha indicando situação (verde impressa, laranja validar, vermelho revisão).
- Situação **Impressa/Pendente**: selo branco com **bolinha colorida** (verde / amarela).

### 10.5 Cartões de indicadores (KPI)
- Ícone de **linha** azul-marinho dentro de um quadradinho claro, rótulo em maiúsculas/negrito, número grande preto.

### 10.6 Tipografia e ícones
- Fonte do sistema (Segoe UI/Roboto/Arial); números de obra em fonte monoespaçada.
- Ícones sempre em SVG de linha (sem emojis coloridos nos quadros novos).

---

## 11. Padrão das janelas de aviso (quadros)

Toda janela/aviso novo segue **o mesmo molde**:

```
┌──────────────────────────────────────────────┐  ← faixa colorida de 4px EM CIMA
│ [ícone]  Título                              │  ← faixa cinza (#f3f5f7 → #d9dee5)
├──────────────────────────────────────────────┤
│  Conteúdo (caixa colorida conforme o tipo,   │
│  etiquetas brancas para nomes de arquivo /   │
│  impressora, tabela com ícones, etc.)        │
├──────────────────────────────────────────────┤
│                        [Botão]  [Botão]      │  ← rodapé cinza, botões no tema
└──────────────────────────────────────────────┘
```

| Tipo | Cor da faixa | Exemplos |
|---|---|---|
| Sucesso | Verde `#1e9e4a` | Impressão enviada, dados importados |
| Erro / recusa | Vermelho `#c62828` | Formato de documento inválido, erro do sistema |
| Pergunta / escolha | Azul `#0b3d91` | Confirmar impressão, Selecionar impressora |
| Atualização | Vermelho | Atualização obrigatória |

Regras:
- **Faixa colorida sempre em cima do título** (não na lateral).
- **Arrastável pelo título** para qualquer lado; duplo clique no título volta ao centro.
- **Teclado:** Enter = ação principal, Esc = cancelar/fechar; mostrar a tecla no botão quando fizer sentido (`Cancelar [Esc]`, `Imprimir [Enter]`).
- Fundo escurecido atrás; foco inicial no botão principal.
- Não mostrar janela de sucesso redundante: se já houve confirmação antes, não exibir outra depois (ex.: impressão).
- Resumos de resultado preferem ficar **na própria tela** (dentro do quadro da etapa) em vez de janela por cima, quando o usuário pedir "mais à vista".

### 11.1 Formato de documento inválido
- Título "Formato de documento inválido"; caixa rosada: "O arquivo selecionado não é compatível com esta etapa e **não foi adicionado**".
- Nome do arquivo em etiqueta; "**Formato aceito:**" por extenso + extensões em selos verdes (`.csv`, `.xlsx`…).
- Botões: **Escolher outro arquivo** (abre o seletor de novo) e **Entendi**.
- Vale para arquivo escolhido **e** arrastado, em **todas** as abas (filtro global pelos `accept`/`data-aceita`).

---

## 12. Comportamentos globais obrigatórios

1. **Sem barra de rolagem na janela principal.** A página tem sempre a altura da janela; quem rola é a área interna (tabela/aba). O menu lateral nunca empurra a página (rola por dentro, sem barra visível). A altura das áreas se ajusta ao tamanho real da janela (escala do Windows incluída).
2. **Zoom próprio por aba e por janela separada** (Ctrl + rodinha, Ctrl +/−, Ctrl 0), salvo por PC, **sem mexer no zoom da tela principal**. Com zoom, tudo que usa altura/largura da tela se reajusta (sem sobrar espaço vazio).
3. **Erros no idioma do usuário** (pt/en/es): mensagens técnicas do navegador/Windows/Python são trocadas por frases claras no idioma escolhido.
4. **Filtro de arquivos global** (seção 11.1).
5. **Janelas separadas** (Bloco de notas, Alteração de LOTE, Arquivos, 3D) seguem o mesmo tema e o mesmo zoom próprio.
6. **Tema claro/escuro:** os quadros e janelas novas mantêm o mesmo visual claro nos dois temas quando o modelo pedir.
7. **Funcionamento nunca muda por causa de ajuste visual.** Pedido de "tema/estilo" mexe só em aparência.

---

## 13. Bibliotecas e instalação nos PCs

- Lista oficial em `ppcpm/bibliotecas.py`, **por seção/aba**, com obrigatórias e **opcionais**.
- A tela "Verificação da instalação" mostra o que falta e instala pela própria tela.
- Instalação em duas etapas: **primeiro as obrigatórias**, depois as opcionais (opcional que falha não derruba a instalação).
- Fixar versões quando uma versão nova trouxer dependências pesadas desnecessárias (ex.: `pymupdf>=1.24,<2`, porque a 2.x baixa +100 MB).
- Sem internet: `BAIXAR_PACOTES_OFFLINE.bat` num PC liberado e copiar a pasta `pacotes`.
- Python 3.12+ pela Microsoft Store (sem administrador) ou python.org com "Add to PATH".

---

## 14. Comunicação com o usuário

- **Sempre em português do Brasil**, linguagem simples, sem jargão técnico desnecessário.
- Começar dizendo o que vai fazer em uma frase; terminar com o resultado.
- **Se o pedido veio com print, responder com print do resultado** (arquivo de imagem).
- Explicar **o que mudou** e **onde**, em tópicos curtos; dizer o que **não** mudou quando houver dúvida.
- Sempre informar: versão publicada, se o Vercel atualizou e que os PCs recebem pela atualização automática.
- Avisar limitações reais (ex.: "testei sem impressora de verdade", "não consegui abrir o Vercel daqui").
- Quando a interpretação do pedido for incerta, dizer qual interpretação foi usada e oferecer o ajuste.
- Perguntar antes de decisões irreversíveis; nas demais, fazer e informar.

---

## 15. Checklist de cada versão

- [ ] Pedido entendido (partes marcadas no print identificadas)
- [ ] Alteração mínima no `index.html` (ou fontes de montagem + remontagem)
- [ ] `VERSAO` e `versao.json` atualizados
- [ ] Pacote Python atualizado (se mudou código Python não gerado) — nos dois arquivos
- [ ] `gerar_python.py` → "remontagem IDÊNTICA"
- [ ] `pytest` todo passando
- [ ] Print com Playwright conferido visualmente
- [ ] Nenhum PowerShell, nenhum segredo exposto, APIs locais protegidas
- [ ] Commit com mensagem `VN: ...` + coautoria
- [ ] Push na `main` e Vercel em `success`
- [ ] Resposta em português com o print do resultado

---

## 16. Como adaptar para um projeto novo

1. Criar repositório no GitHub com a mesma estrutura (`index.html`, `versao.json`, `vercel.json`, `python/`, `docs/`).
2. Ligar o repositório ao Vercel (publicação automática da `main`).
3. Criar o projeto no Supabase: tabelas `perfis` e `solicitacoes`, RLS ativo, Edge Function de cadastro (chave de 5 min + entrada pelo Google com domínio corporativo).
4. Copiar a casca (login, menu, Tela inicial, aviso de atualização, quadros, tema, zoom, filtro de arquivos, tradução de erros) e trocar: nome do sistema, logo, domínio de e-mail permitido, URLs do Vercel/GitHub no `atualizador.py`.
5. Criar as abas como módulos `src-pgN` e registrar em `PROG`/`GRP`.
6. Adaptar `bibliotecas.py` às necessidades das novas abas.
7. Manter os testes mínimos da seção 6.1 desde a primeira versão.
8. Seguir o ciclo da seção 4 e o checklist da seção 15 em **toda** mudança.

---

*Documento mantido junto do código. Ao mudar o fluxo ou o padrão visual, atualizar este arquivo na mesma versão.*


<!-- ========== ANEXO B: REGRAS_GERACAO_BASE ========== -->

# ANEXO B — Regras de geração da Planilha Base

# Regras fixas da geração da Planilha Base (SISTEMA PPCPM — Agrupador | Base)

Definidas pelo Wadson (vídeo "ATUALIZAÇÃO DA PLANILHA", 25/11/2026). O sistema faz isso **sempre** que gera a Base
(caminho pelo Excel). O código fica em `validador_fluxos/validador_fluxos_ppcp.py` (bloco "V275 — REGRAS FIXAS").

1. **DBF** — Classificar (A9 até a última linha, "Meus dados contêm cabeçalhos" marcado, níveis salvos na aba): OF-TRECHO (A→Z) › Nº LIBERAÇÃO (A→Z) › MARCA (A→Z) › PAI X FILHO (Z→A).
2. **Tabelas dinâmicas** — em CADA tabela de DBF até RUPTURA MP: Alterar Fonte de Dados = `DBF!$A$9:<última coluna><última linha COM DADO>` (ex.: `$GE$1004`) e Atualizar.
3. **Filtros**
   - PREP_Lista: FLUXO PRD = Fluxo 1, 2, 3 e 4.
   - PREP_Quadro Gestão à Vista: tabela PESO POR BC com FLUXO PRD = (Tudo); as outras ficam com Fluxo 1–4.
   - CLEBER_TS x VM x VP x PERFIL: só "VP c/ Perfil Lam.".
   - PREP_Lista: FILTRO TD LISTA MAQ. = X.
   - CDI_Prog PCT: COMPONENTE x L LIC = LIC; ACESSÓRIOS = (vazio); PERFIL LAMINADO = (vazio); GRUPO LIC = ESCADA, ACESSÓRIOS, VIGA/PILARES/SOLDADOS, ACESSÓRIOS BARRA, ACESSÓRIOS SOLDADOS.
   - Demais filtros: os das observações "<<< Filtrar apenas…" / "<<< Desmarcar filtro…" do próprio modelo.
4. **PREP_Lista** — célula H5 = data do dia.
5. **Nomes e cores das abas**

| Aba no modelo | Nome na Base gerada | Cor |
|---|---|---|
| DBF | DBF | (mantém azul) |
| FOCCO_VISION_NDPCP301 | FOCCO_VISION_NDPCP399 | #ACB9CA |
| Peso x Fluxo | PESO X FLUXO | #F4B084 |
| Det. PCT | DET. PCT | #66FFFF |
| PREP_Lista x Máq x Ord x Trecho | PREP_LISTA X MAQ X ORD X TRECHO | #666633 |
| PREP_Quadro Gestão à Vista | PREP_QUADRO GESTÃO A VISTA | #7030A0 |
| CLEBER_TS x VM x VP x PERFIL | CLEBER_TS x VM x VP x PERFIL | #FFD966 |
| CDI_Prog PCT | CDI_PROG_PCT | #CCFF33 |
| LT | LT | #FF0000 |
| MARLON_Posição x Perfiladeira | MARLON_POSIÇÃO_PERFILADEIRA | #00CC99 |
| ELVIS_Perfil Lam. | ELVIS_PERFIL_LAM | (sem cor) |
| Ruptura MP | RUPTURA MP | #FF66FF |
| BD | BD | #3399FF |
| Calendário | CALENDÁRIO | (mantém) |


<!-- ========== O QUE NÃO ESTÁ NESTE DOCUMENTO (de propósito) ========== -->

# O que fica no repositório (não é colado aqui)

Este documento é o **mapa de conhecimento** completo. O **código-fonte** NÃO é colado aqui porque é grande e vive no GitHub — é de lá que o novo Claude deve trabalhar:

- **Repositório:** `lima-prog/WS` (público), branch `main`. Clonar e trabalhar a partir dele.
- `index.html` — fonte única de todas as abas (~1,5 MB).
- `python/` — `app.py`, `gerar_python.py`, `ppcpm/` (módulos, `producao/`, `fabrica_*`, `atualizador.py`, `ponte_focco.py`, etc.) e `testes/`.
- `docs/mapa/MAPA_DE_PRODUCAO_PPCPM.html` — versão visual (HTML) do mapa de produção (mesmo conteúdo das seções acima, em página).
- Modelos/binários: Base fixa rev.22, LANTEK_SKA, etc. (dentro de `python/ppcpm/producao/`).

Resumindo: **todo o conhecimento está neste documento; todo o código está no repositório `lima-prog/WS`**. Com os dois, o novo Claude continua exatamente de onde paramos (Versão 412 · pacote 110).
