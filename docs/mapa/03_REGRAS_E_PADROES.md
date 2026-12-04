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
- Etiquetas: PERFIL L, **PERFIL L - PROJOIST** (setor PERFILADEIRA BANZO JOIST, V299), PERFIL U/C, PERFIL SOLDADO e TUBO = 1 etiqueta por pacote (mesma lógica). Código: `GRUPOS_SETOR` no bloco `src-pg12`. **Buscar pela obra na Análise da DBF x Focco (V347):** quadro 1 tem o botão "Buscar pela obra…" (ordem: Adicionar DBF(s)…, Buscar pela obra…, Limpar): pergunta (aviso padrão, campo de uma linha) a obra / sub-trecho (várias por vírgula) e o sistema instalado procura sozinho (`ppcpm/busca_dbf.py`, rota local `/api/pc/dbf_buscar` + `dbf_estado`, em segundo plano) nas pastas raiz (V348: só estas duas — `X:\` foi tirado): `G:\.shortcut-targets-by-id\1QJ57NfcTjhvbinkho-hL7zV2UPrjgZ4d\PCP-REDE\PPCPM` e `G:\.shortcut-targets-by-id\1ZwSq5uhu8VPwI99yMC0iAhkM3Ep2MZB1\LIBERACOES\LIBERAÇÕES FOCCO` (Drive em outra letra também vale). Usa a mesma busca do Agrupador | Base (`buscar_dbfs_por_obra`: atalho pela pasta da obra, depois pasta/zip com o código na raiz; se não achar, oferece a busca completa). Só entram os **.csv** (a análise usa CSV); outros formatos achados são avisados. Os arquivos entram na lista como se tivessem sido escolhidos. Na versão aberta pelo navegador (sem o programa) avisa para usar Adicionar DBF(s)…. V349: obra com os dois desenhos (`<obra>_L1.zip` e `<obra>_L2.zip`, ex.: LIBERAÇÕES FOCCO\2135\2135-2-24_L1.zip\DBF\2135-2-24_L1.CSV) traz **os dois CSV**, em ordem L1, L2; digitar `2135-2-24_L2` traz só o L2; ignora .xlsx, _L111/_L211 e _CONFIGURADO.xml. Vale para todos os PCs com o sistema instalado.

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
