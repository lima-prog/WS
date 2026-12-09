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
