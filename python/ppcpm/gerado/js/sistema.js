
/* ===== IDIOMA E TEMA (Versão 31) =====
   Textos do sistema ficam em português no código. Para inglês e espanhol, cada texto é trocado por este dicionário
   (TX). DICT = texto exato; RXL = textos com números/nomes no meio. Os dados cadastrados (produtos, nomes) nunca são traduzidos. */
const UI_KEY='projeart_pcp:ui',HL={pt:'pt-BR',en:'en',es:'es'},LOC={pt:'pt-BR',en:'en-US',es:'es-ES'};
let LANG='pt',THEME='dark';
try{const u=JSON.parse(localStorage.getItem(UI_KEY));if(u){if(HL[u.idioma])LANG=u.idioma;if(u.tema==='light')THEME='light'}}catch(e){}
const Tf=(p,e,s)=>LANG==='en'?e:LANG==='es'?s:p;
const DICT=[
["se é pra fazer,","if it's worth doing,","si vale la pena hacerlo,"],
["faça bem feito !","do it right!","¡hazlo bien hecho!"],
["Sistema Operacional","Operations System","Sistema de Operaciones"],
["Sistema Operacional · Grupo Projeart","Operations System · Grupo Projeart","Sistema de Operaciones · Grupo Projeart"],
["SISTEMA - PPCPM","Operations System · Grupo Projeart · Version 31","Sistema de Operaciones · Grupo Projeart · Versión 31"],
["Versão 31","Version 31","Versión 31"],
["Planejamento e Controle da Produção","Production Planning and Control","Planificación y Control de la Producción"],
["Acesse com suas credenciais.","Sign in with your credentials.","Accede con tus credenciales."],
["LOGIN | NOME","USERNAME | NAME","USUARIO | NOMBRE"],["login | nome","username | name","usuario | nombre"],["LOGIN","USERNAME","USUARIO"],["Login","Username","Usuario"],["login","login","login"],["logout","logout","cierre de sesión"],
["SENHA","PASSWORD","CONTRASEÑA"],["E-MAIL","E-MAIL","CORREO"],["E-mail","E-mail","Correo"],
["Digite seu login","Enter your username","Escribe tu usuario"],
["Digite sua senha","Enter your password","Escribe tu contraseña"],
["Digite seu e-mail","Enter your e-mail","Escribe tu correo"],
["Mostrar senha","Show password","Mostrar contraseña"],["Ocultar senha","Hide password","Ocultar contraseña"],
["Salvar senha","Remember password","Recordar contraseña"],
["CADASTRE-SE","SIGN UP","REGÍSTRATE"],
["Criar cadastro para acessar o sistema","Create an account to access the system","Crear una cuenta para acceder al sistema"],
["ENTRAR","SIGN IN","ENTRAR"],["BEM-VINDO","WELCOME","BIENVENIDO"],["Conectando ao servidor…","Connecting to the server…","Conectando al servidor…"],["Conferindo usuário…","Checking user…","Verificando usuario…"],["Carregando o sistema…","Loading the system…","Cargando el sistema…"],["O servidor demorou para responder.","The server took too long to respond.","El servidor tardó en responder."],["A internet está lenta ou o servidor não respondeu a tempo. Clique em ENTRAR de novo.","The connection is slow or the server did not respond in time. Click SIGN IN again.","La conexión está lenta o el servidor no respondió a tiempo. Haz clic en ENTRAR otra vez."],
["ACESSO SEGURO · GRUPO PROJEART","SECURE ACCESS · GRUPO PROJEART","ACCESO SEGURO · GRUPO PROJEART"],
["Criar cadastro","Create account","Crear cuenta"],
["Solicite seu acesso ao sistema.","Request access to the system.","Solicita tu acceso al sistema."],
["O administrador vai analisar o seu pedido.","The administrator will review your request.","El administrador revisará tu solicitud."],
["NOME COMPLETO","FULL NAME","NOMBRE COMPLETO"],
["Digite seu nome e sobrenome","Enter your first and last name","Escribe tu nombre y apellido"],
["Ex.: joao.silva","E.g.: john.smith","Ej.: juan.perez"],
["Mínimo de 6 caracteres","At least 6 characters","Mínimo 6 caracteres"],
["CONFIRMAR SENHA","CONFIRM PASSWORD","CONFIRMAR CONTRASEÑA"],
["Digite a senha novamente","Enter the password again","Escribe la contraseña otra vez"],
["Cadastro enviado!","Request sent!","¡Solicitud enviada!"],
["Seu pedido foi registrado e o e-mail para o administrador foi aberto no seu programa de e-mail.","Your request was recorded and the e-mail to the administrator was opened in your mail app.","Tu solicitud fue registrada y el correo para el administrador se abrió en tu programa de correo."],
["Confira e clique em Enviar.","Check it and click Send.","Revísalo y haz clic en Enviar."],
["Você poderá entrar assim que o cadastro for aprovado.","You can sign in as soon as your registration is approved.","Podrás entrar en cuanto se apruebe tu registro."],
["Abrir e-mail ao administrador","Open e-mail to the administrator","Abrir correo al administrador"],
["Copiar mensagem","Copy message","Copiar mensaje"],
["Já foi aprovado? Ativar com o código de liberação","Already approved? Activate with the release code","¿Ya fue aprobado? Activar con el código de liberación"],
["Cole aqui o e-mail ou o código que começa com PJT-LIB:","Paste the e-mail or the code starting with PJT-LIB: here","Pega aquí el correo o el código que empieza con PJT-LIB:"],
["Ativar acesso","Activate access","Activar acceso"],
["← Voltar para o login","← Back to sign in","← Volver al inicio de sesión"],
["Aparência e idioma","Appearance and language","Apariencia e idioma"],
["Sair","Sign out","Salir"],["Menu","Menu","Menú"],
["Início","Home","Inicio"],["Produção","Production","Producción"],
["Ordens de Produção","Production Orders","Órdenes de Producción"],["Área de impressão","Print Area","Área de impresión"],["ÁREA DE IMPRESSÃO","PRINT AREA","ÁREA DE IMPRESIÓN"],
["Materiais / Estoque","Materials / Inventory","Materiales / Inventario"],
["Planejamento","Planning","Planificación"],["Preparação fábrica","Factory preparation","Preparación de fábrica"],["Capacidade","Capacity","Capacidad"],
["Qualidade / RNC","Quality / NCR","Calidad / NC"],["Planejamento RNC","NCR Planning","Planificación NC"],["Indicadores","KPIs","Indicadores"],
["Relatórios","Reports","Informes"],["Usuários","Users","Usuarios"],["Configurações","Settings","Configuración"],
["Indústria Metalúrgica","Metalworking Industry","Industria Metalúrgica"],
["Produto","Product","Producto"],["Quantidade","Quantity","Cantidad"],["Produzido","Produced","Producido"],
["Apontar produção","Log production","Registrar producción"],
["Gire o anel: sentido horário soma peças, anti-horário tira. Giro rápido conta 10 vezes mais.","Turn the ring: clockwise adds pieces, counter-clockwise removes. A fast spin counts 10 times more.","Gira el anillo: sentido horario suma piezas, antihorario resta. Un giro rápido cuenta 10 veces más."],
["Peças por passo","Pieces per step","Piezas por paso"],
["Tirar um passo","Remove one step","Quitar un paso"],["Somar um passo","Add one step","Sumar un paso"],
["Completar OP","Complete PO","Completar OP"],
["Processo","Process","Proceso"],["Prazo","Deadline","Plazo"],["Status","Status","Estado"],
["Excluir","Delete","Eliminar"],["Cancelar","Cancel","Cancelar"],["Salvar","Save","Guardar"],
["Peças produzidas","Pieces produced","Piezas producidas"],
["Nova ordem de produção","New production order","Nueva orden de producción"],
["Corte","Cutting","Corte"],["Dobra","Bending","Doblado"],["Solda","Welding","Soldadura"],["Pintura","Painting","Pintura"],["Montagem","Assembly","Montaje"],
["Em aberto","Open","Abierta"],["Em produção","In production","En producción"],["Concluída","Completed","Concluida"],["Atrasada","Late","Atrasada"],["Em risco","At risk","En riesgo"],
["Visão geral do dia","Daily overview","Resumen del día"],
["Todos os processos","All processes","Todos los procesos"],["Todos os status","All statuses","Todos los estados"],
["OPs totais","Total POs","OPs totales"],["Produção realizada","Production completed","Producción realizada"],
["peças","pieces","piezas"],["Meta x realizado","Target vs actual","Meta vs realizado"],
["OPs atrasadas","Late POs","OPs atrasadas"],["OPs em risco","POs at risk","OPs en riesgo"],["OPs em aberto","Open POs","OPs abiertas"],
["vencem em até 2 dias","due within 2 days","vencen en hasta 2 días"],["aguardando início","waiting to start","esperando inicio"],
["Planejado x realizado por processo","Planned vs actual by process","Planificado vs realizado por proceso"],
["(azul planejado · verde realizado)","(blue planned · green actual)","(azul planificado · verde realizado)"],
["Status das OPs","PO status","Estado de las OPs"],["OPs","POs","OPs"],
["Carga x capacidade","Load vs capacity","Carga vs capacidad"],["(peças pendentes)","(pending pieces)","(piezas pendientes)"],
["OPs atrasadas / em risco","Late / at-risk POs","OPs atrasadas / en riesgo"],["Ordens em andamento","Orders in progress","Órdenes en curso"],
["OP","PO","OP"],["Qtde","Qty","Cant."],["Atraso","Delay","Retraso"],
["Nenhuma OP nesta lista.","No POs in this list.","Ninguna OP en esta lista."],
["Buscar por OP ou produto","Search by PO or product","Buscar por OP o producto"],["Buscar","Search","Buscar"],
["+ Nova OP","+ New PO","+ Nueva OP"],
["Planejamento · prazos de entrega","Planning · delivery deadlines","Planificación · plazos de entrega"],
["Mês anterior","Previous month","Mes anterior"],["Próximo mês","Next month","Mes siguiente"],
["Dom","Sun","Dom"],["Seg","Mon","Lun"],["Ter","Tue","Mar"],["Qua","Wed","Mié"],["Qui","Thu","Jue"],["Sex","Fri","Vie"],["Sáb","Sat","Sáb"],
["Este módulo chega em uma versão futura.","This module arrives in a future version.","Este módulo llega en una versión futura."],
["Diga o que ele precisa fazer e montamos o próximo.","Tell us what it needs to do and we'll build the next one.","Dinos qué necesita hacer y armamos el siguiente."],
["Banco de dados deste navegador","Database in this browser","Base de datos de este navegador"],
["Tudo o que você cadastra é salvo na hora, aqui no navegador, organizado em tabelas iguais às de um banco de dados. Quando o banco da empresa estiver pronto, use","Everything you register is saved instantly, here in the browser, organized in tables identical to a database's. When the company database is ready, use","Todo lo que registras se guarda al instante, aquí en el navegador, organizado en tablas iguales a las de una base de datos. Cuando la base de la empresa esté lista, usa"],
["e rode o arquivo no PostgreSQL ou Supabase.","and run the file in PostgreSQL or Supabase.","y ejecuta el archivo en PostgreSQL o Supabase."],
["Exportar para banco (SQL)","Export to database (SQL)","Exportar a base de datos (SQL)"],
["Exportar backup (JSON)","Export backup (JSON)","Exportar copia de seguridad (JSON)"],
["Importar backup","Import backup","Importar copia de seguridad"],
["Restaurar dados de exemplo","Restore sample data","Restaurar datos de ejemplo"],
["Ordens de produção","Production orders","Órdenes de producción"],["Apontamentos","Production logs","Registros de producción"],
["Histórico de ações","Action history","Historial de acciones"],["Solicitações de cadastro","Registration requests","Solicitudes de registro"],
["Preferências","Preferences","Preferencias"],
["Último salvamento","Last saved","Último guardado"],["· Espaço usado","· Space used","· Espacio usado"],
["Identificação deste computador","This computer's ID","Identificación de este equipo"],
["Aparência","Appearance","Apariencia"],["Tema","Theme","Tema"],["Idioma","Language","Idioma"],["Escuro","Dark","Oscuro"],["Claro","Light","Claro"],
["Mostrar a animação de abertura ao entrar no sistema","Show the opening animation when signing in","Mostrar la animación de apertura al entrar al sistema"],
["▶ Ver animação agora","▶ Watch animation now","▶ Ver animación ahora"],
["Últimas ações registradas","Latest recorded actions","Últimas acciones registradas"],
["Quando","When","Cuándo"],["Usuário","User","Usuario"],["Ação","Action","Acción"],["Registro","Record","Registro"],
["Nenhuma ação registrada ainda.","No actions recorded yet.","Ninguna acción registrada todavía."],
["Sobre o sistema","About the system","Acerca del sistema"],
["Módulos desta versão: Tela inicial, Ordens de Produção, Planejamento, Usuários e Configurações.","Modules in this version: Home, Production Orders, Planning, Users and Settings.","Módulos de esta versión: Inicio, Órdenes de Producción, Planificación, Usuarios y Configuración."],
["Previstos para a próxima versão: Produção, Materiais / Estoque, Capacidade, Qualidade / RNC, Indicadores e Relatórios.","Planned for the next version: Production, Materials / Inventory, Capacity, Quality / NCR, KPIs and Reports.","Previstos para la próxima versión: Producción, Materiales / Inventario, Capacidad, Calidad / NC, Indicadores e Informes."],
["editar","edit","editar"],["criar","create","crear"],["excluir","delete","eliminar"],["login_falhou","failed login","inicio fallido"],
["exportar_json","export JSON","exportar JSON"],["exportar_sql","export SQL","exportar SQL"],["importar_backup","import backup","importar copia"],
["restaurar_exemplo","restore sample data","restaurar datos de ejemplo"],["solicitar_cadastro","request registration","solicitar registro"],
["aprovar","approve","aprobar"],["recusar","reject","rechazar"],["bloquear","block","bloquear"],["desbloquear","unblock","desbloquear"],
["importar_pedido","import request","importar solicitud"],["ativar_por_codigo","activate by code","activar por código"],
["Usuários e cadastros","Users and registrations","Usuarios y registros"],
["Nome","Name","Nombre"],["Pedido em","Requested on","Solicitado el"],
["✓ Aprovar","✓ Approve","✓ Aprobar"],["✕ Recusar","✕ Reject","✕ Rechazar"],
["Nenhum pedido aguardando aprovação.","No requests awaiting approval.","Ninguna solicitud pendiente de aprobación."],
["Recebeu uma solicitação por e-mail?","Received a request by e-mail?","¿Recibiste una solicitud por correo?"],
["Copie a chave de acesso do e-mail (a sequência que começa com eyJ), cole abaixo e clique em Importar. O pedido aparece na lista acima para você aprovar. A chave vale por 5 minutos.","Copy the entire e-mail (or just the code starting with PJT-CAD:), paste it below and click Import. The request appears in the list above for you to approve.","Copia el correo completo (o solo el código que empieza con PJT-CAD:), pégalo abajo y haz clic en Importar. La solicitud aparece en la lista de arriba para que la apruebes."],
["Cole aqui a chave de acesso...","Paste the e-mail or the PJT-CAD: code here...","Pega aquí el correo o el código PJT-CAD:..."],
["Importar solicitação","Import request","Importar solicitud"],
["Último acesso","Last access","Último acceso"],["Situação","Status","Situación"],
["Administrador","Administrator","Administrador"],["Ativo","Active","Activo"],["Bloqueado","Blocked","Bloqueado"],
["Bloquear","Block","Bloquear"],["Desbloquear","Unblock","Desbloquear"],["Reenviar liberação","Resend release","Reenviar liberación"],
["Pedidos recusados recentes","Recently rejected requests","Solicitudes rechazadas recientes"],["Recusado em","Rejected on","Rechazado el"],
["Estoque","Inventory","Inventario"],["Qualidade","Quality","Calidad"],
["“Dados da produção conectados em um só lugar.”","“Production data connected in one place.”","“Datos de producción conectados en un solo lugar.”"],
["Iniciando…","Starting…","Iniciando…"],["Conectando estoque…","Connecting inventory…","Conectando inventario…"],
["Conectando ordens de produção…","Connecting production orders…","Conectando órdenes de producción…"],
["Conectando planejamento…","Connecting planning…","Conectando planificación…"],["Conectando capacidade…","Connecting capacity…","Conectando capacidad…"],
["Conectando qualidade…","Connecting quality…","Conectando calidad…"],["Conectando gestão de dados…","Connecting data management…","Conectando gestión de datos…"],["Gestão de Dados","Data Management","Gestión de Datos"],["Entrando no sistema…","Entering the system…","Entrando al sistema…"],
["Animação de abertura: dados da produção entrando no sistema","Opening animation: production data entering the system","Animación de apertura: datos de producción entrando al sistema"],
["Pular","Skip","Omitir"],
["nome","name","nombre"],["senha","password","contraseña"],["confirmar senha","confirm password","confirmar contraseña"],["e-mail","e-mail","correo"],
["Preencha todos os campos.","Fill in all fields.","Completa todos los campos."],
["E-mail inválido.","Invalid e-mail.","Correo no válido."],
["Digite um e-mail no formato nome@empresa.com.br.","Enter an e-mail in the format name@company.com.","Escribe un correo con el formato nombre@empresa.com."],
["Acesso bloqueado.","Access blocked.","Acceso bloqueado."],
["Seu usuário está bloqueado. Fale com o administrador do sistema.","Your user is blocked. Talk to the system administrator.","Tu usuario está bloqueado. Habla con el administrador del sistema."],
["Cadastro em análise.","Registration under review.","Registro en revisión."],
["Seu cadastro ainda está aguardando a aprovação do administrador.","Your registration is still waiting for the administrator's approval.","Tu registro aún espera la aprobación del administrador."],
["Cadastro não aprovado.","Registration not approved.","Registro no aprobado."],
["Seu pedido de acesso foi recusado. Fale com o administrador.","Your access request was rejected. Talk to the administrator.","Tu solicitud de acceso fue rechazada. Habla con el administrador."],
["Erro no login.","Sign-in error.","Error al iniciar sesión."],
["Login, senha ou e-mail incorretos. Confira os dados e tente de novo.","Incorrect username, password or e-mail. Check your details and try again.","Usuario, contraseña o correo incorrectos. Revisa los datos e inténtalo de nuevo."],
["Nome incompleto.","Incomplete name.","Nombre incompleto."],["Digite seu nome completo.","Enter your full name.","Escribe tu nombre completo."],
["Login inválido.","Invalid username.","Usuario no válido."],
["Use de 3 a 30 caracteres: letras sem acento, números, ponto, hífen ou sublinhado, sem espaços. Ex.: joao.silva","Use 3 to 30 characters: letters without accents, numbers, dot, hyphen or underscore, no spaces. E.g.: john.smith","Usa de 3 a 30 caracteres: letras sin acento, números, punto, guion o guion bajo, sin espacios. Ej.: juan.perez"],
["Login indisponível.","Username unavailable.","Usuario no disponible."],
["Esse login já existe ou já tem um pedido em análise. Escolha outro.","This username already exists or already has a request under review. Choose another.","Ese usuario ya existe o ya tiene una solicitud en revisión. Elige otro."],
["Senha muito curta.","Password too short.","Contraseña muy corta."],["A senha precisa ter pelo menos 6 caracteres.","The password must have at least 6 characters.","La contraseña debe tener al menos 6 caracteres."],
["As senhas não conferem.","Passwords do not match.","Las contraseñas no coinciden."],["Digite a mesma senha nos dois campos.","Enter the same password in both fields.","Escribe la misma contraseña en los dos campos."],
["Código inválido.","Invalid code.","Código no válido."],
["Cole o código completo que começa com PJT-LIB: e termina com :FIM.","Paste the full code that starts with PJT-LIB: and ends with :FIM.","Pega el código completo que empieza con PJT-LIB: y termina con :FIM."],
["Acesso ativado! Digite sua senha e clique em Entrar.","Access activated! Enter your password and click Sign in.","¡Acceso activado! Escribe tu contraseña y haz clic en Entrar."],
["Não foi possível copiar","Could not copy","No se pudo copiar"],
["Não foi possível salvar: armazenamento do navegador cheio ou bloqueado. Exporte um backup.","Could not save: browser storage is full or blocked. Export a backup.","No se pudo guardar: el almacenamiento del navegador está lleno o bloqueado. Exporta una copia de seguridad."],
["Animação de abertura ligada","Opening animation on","Animación de apertura activada"],["Animação de abertura desligada","Opening animation off","Animación de apertura desactivada"],
["Dados de exemplo restaurados","Sample data restored","Datos de ejemplo restaurados"],
["Apagar todas as OPs e voltar aos dados de exemplo?","Delete all POs and go back to the sample data?","¿Borrar todas las OPs y volver a los datos de ejemplo?"],
["Backup exportado","Backup exported","Copia de seguridad exportada"],["Arquivo SQL exportado","SQL file exported","Archivo SQL exportado"],
["Backup importado","Backup imported","Copia de seguridad importada"],
["Arquivo inválido. Use um backup exportado por este sistema.","Invalid file. Use a backup exported by this system.","Archivo no válido. Usa una copia de seguridad exportada por este sistema."],
["Cadastro recusado","Registration rejected","Registro rechazado"],
["Essa solicitação já foi importada.","This request was already imported.","Esta solicitud ya fue importada."],
["Código não reconhecido. Cole o código completo, de PJT-CAD: até :FIM.","Code not recognized. Paste the full code, from PJT-CAD: to :FIM.","Código no reconocido. Pega el código completo, de PJT-CAD: hasta :FIM."],
["Preencha produto, quantidade e prazo","Fill in product, quantity and deadline","Completa producto, cantidad y plazo"],
["OP excluída","PO deleted","OP eliminada"],["OP salva","PO saved","OP guardada"],
["Cadastro realizado","Registration completed","Registro realizado"],
["Aguarde o administrador enviar a chave de acesso por e-mail ou por outro meio de comunicação.","Wait for the administrator to send the access key by e-mail or another means of communication.","Espera a que el administrador envíe la clave de acceso por correo u otro medio de comunicación."],
["Confira o e-mail aberto para o administrador e clique em Enviar.","Check the e-mail opened for the administrator and click Send.","Revisa el correo abierto para el administrador y haz clic en Enviar."],
["% Porcentagem impresso","% Printed","% Impreso"],["Total já realizados","Total completed","Total ya realizados"],["Obras para impressão","Jobs to print","Obras para impresión"],["Obras impressas","Printed jobs","Obras impresas"],["Obras pendente","Pending jobs","Obras pendientes"],
["Tempo restante para ativar:","Time left to activate:","Tiempo restante para activar:"],
["Código expirado","Code expired","Código caducado"],
["Código expirado.","Code expired.","Código caducado."],
["O prazo de 5 minutos terminou. Faça um novo cadastro.","The 5-minute limit has ended. Please register again.","El plazo de 5 minutos terminó. Haz un nuevo registro."],
["O prazo de 5 minutos acabou. Toque em CADASTRE-SE e refaça o cadastro.","The 5-minute limit is over. Tap SIGN UP and register again.","El plazo de 5 minutos terminó. Toca REGÍSTRATE y vuelve a registrarte."],
["Refazer cadastro","Register again","Volver a registrarse"],
["Recebeu a chave de acesso? Ativar acesso","Received the access key? Activate access","¿Recibiste la clave de acceso? Activar acceso"],
["Cole aqui a chave de acesso enviada pelo administrador","Paste here the access key sent by the administrator","Pega aquí la clave de acceso enviada por el administrador"],
["Chave inválida.","Invalid key.","Clave no válida."],
["Cole a chave de acesso completa que você recebeu por e-mail.","Paste the full access key you received by e-mail.","Pega la clave de acceso completa que recibiste por correo."],
["E-mail não autorizado.","E-mail not authorized.","Correo no autorizado."],
["Use seu e-mail corporativo, terminado em @projeart.ind.br.","Use your corporate e-mail, ending in @projeart.ind.br.","Usa tu correo corporativo, terminado en @projeart.ind.br."],
["Esse login já está em uso por outra conta.","This username is already used by another account.","Ese usuario ya está en uso por otra cuenta."],
["Login indisponível.","Username unavailable.","Usuario no disponible."],
["Chave expirada: o usuário precisa refazer o cadastro.","Key expired: the user must register again.","Clave caducada: el usuario debe volver a registrarse."],
["Chave não reconhecida. Cole a chave de acesso completa recebida por e-mail.","Key not recognized. Paste the full access key received by e-mail.","Clave no reconocida. Pega la clave de acceso completa recibida por correo."],
["Copie a chave de acesso do e-mail (a sequência que começa com eyJ), cole abaixo e clique em Importar. O pedido aparece na lista acima para você aprovar. A chave vale por 5 minutos.","Copy the access key from the e-mail (the sequence starting with eyJ), paste it below and click Import. The request appears in the list above for you to approve. The key is valid for 5 minutes.","Copia la clave de acceso del correo (la secuencia que empieza con eyJ), pégala abajo y haz clic en Importar. La solicitud aparece en la lista de arriba para que la apruebes. La clave vale 5 minutos."],
["Cole aqui a chave de acesso...","Paste the access key here...","Pega aquí la clave de acceso..."],
["Este módulo chega em uma versão futura.","This module arrives in a future version.","Este módulo llega en una versión futura."],
["expirado","expired","caducado"]
,
["O administrador já recebeu a chave por e-mail automaticamente.","The administrator has automatically received the key by e-mail.","El administrador ya recibió la clave por correo automáticamente."],
["Banco de dados na nuvem","Cloud database","Base de datos en la nube"],
["Tudo o que você cadastra é salvo na hora no servidor privado da empresa (Supabase). Só usuários ativos e autenticados conseguem ver os dados.","Everything you register is saved instantly on the company's private server (Supabase). Only active, signed-in users can see the data.","Todo lo que registras se guarda al instante en el servidor privado de la empresa (Supabase). Solo los usuarios activos y autenticados pueden ver los datos."],
["Última atualização","Last update","Última actualización"],
["Conexão","Connection","Conexión"],
["online","online","en línea"],
["sem conexão","offline","sin conexión"],
["Sem conexão com o servidor","No connection to the server","Sin conexión con el servidor"],
["Sem conexão com o servidor.","No connection to the server.","Sin conexión con el servidor."],
["Confira a internet e tente de novo.","Check your internet and try again.","Revisa tu internet e inténtalo de nuevo."],
["Não foi possível falar com o servidor. Confira a internet e tente de novo.","Could not reach the server. Check your internet and try again.","No se pudo conectar con el servidor. Revisa tu internet e inténtalo de nuevo."],
["Você não tem permissão para fazer isso.","You do not have permission to do that.","No tienes permiso para hacer eso."],
["Acesso ainda não ativado.","Access not activated yet.","Acceso aún no activado."],
["Use a chave de acesso enviada pelo administrador (CADASTRE-SE › Ativar acesso). Se já passaram 5 minutos, refaça o cadastro.","Use the access key sent by the administrator (SIGN UP › Activate access). If 5 minutes have passed, register again.","Usa la clave de acceso enviada por el administrador (REGÍSTRATE › Activar acceso). Si pasaron 5 minutos, repite el registro."],
["Acesso bloqueado.","Access blocked.","Acceso bloqueado."],
["Seu usuário está bloqueado. Fale com o administrador do sistema.","Your user is blocked. Talk to the system administrator.","Tu usuario está bloqueado. Habla con el administrador del sistema."],
["Senha inválida.","Invalid password.","Contraseña inválida."],
["A senha precisa ter de 6 a 72 caracteres.","The password must be 6 to 72 characters long.","La contraseña debe tener de 6 a 72 caracteres."],
["E-mail já cadastrado.","E-mail already registered.","Correo ya registrado."],
["Esse e-mail já tem um cadastro. Se foi há mais de 5 minutos sem ativar, aguarde um instante e tente de novo.","This e-mail already has a registration. If it was over 5 minutes ago without activating, wait a moment and try again.","Este correo ya tiene un registro. Si fue hace más de 5 minutos sin activar, espera un momento e inténtalo de nuevo."],
["Muitos pedidos.","Too many requests.","Demasiadas solicitudes."],
["Muitos cadastros em pouco tempo. Aguarde alguns minutos e tente de novo.","Too many registrations in a short time. Wait a few minutes and try again.","Demasiados registros en poco tiempo. Espera unos minutos e inténtalo de nuevo."],
["Não foi possível avisar o administrador.","Could not notify the administrator.","No se pudo avisar al administrador."],
["O e-mail para o administrador não pôde ser enviado. Tente de novo em instantes.","The e-mail to the administrator could not be sent. Try again shortly.","No se pudo enviar el correo al administrador. Inténtalo de nuevo en unos instantes."],
["Não foi possível cadastrar.","Could not register.","No se pudo registrar."],
["Tente de novo em instantes.","Try again shortly.","Inténtalo de nuevo en unos instantes."],
["Aguardando chave","Awaiting key","Esperando clave"],
["Ativado","Activated","Activado"],
["Expirado","Expired","Expirado"],
["Recusado","Declined","Rechazado"],
["Vale até","Valid until","Válida hasta"],
["Perfil","Profile","Perfil"],
["Pedidos recentes","Recent requests","Solicitudes recientes"],
["A chave de acesso chega no seu e-mail. Para aprovar, clique em Aprovar agora (mais simples) ou envie a chave ao e-mail corporativo da pessoa em até 5 minutos.","The access key arrives in your e-mail. To approve, send the key to the person's corporate e-mail within 5 minutes.","La clave de acceso llega a tu correo. Para aprobar, envía la clave al correo corporativo de la persona en hasta 5 minutos."],
["Ações registradas (últimas)","Logged actions (latest)","Acciones registradas (últimas)"],
["Carregar OPs de exemplo","Load sample OPs","Cargar OP de ejemplo"],
["Dados de exemplo carregados","Sample data loaded","Datos de ejemplo cargados"],
["Exportar backup (JSON)","Export backup (JSON)","Exportar copia (JSON)"]
,
["✓ Aprovar agora","✓ Approve now","✓ Aprobar ahora"],
["A chave de acesso chega no seu e-mail. Para aprovar, clique em Aprovar agora (mais simples) ou envie a chave ao e-mail corporativo da pessoa em até 5 minutos.","The access key arrives in your e-mail. To approve, click Approve now (simpler) or send the key to the person's corporate e-mail within 5 minutes.","La clave de acceso llega a tu correo. Para aprobar, haz clic en Aprobar ahora (más simple) o envía la clave al correo corporativo de la persona en hasta 5 minutos."],
["Esse pedido já expirou: a pessoa precisa refazer o cadastro.","This request has expired: the person must register again.","Esta solicitud ya expiró: la persona debe registrarse de nuevo."],
["Não foi possível aprovar agora. Tente de novo.","Could not approve now. Try again.","No se pudo aprobar ahora. Inténtalo de nuevo."]
,
["desenvolvido por","developed by","desarrollado por"]
,
["(opção só do administrador)","(administrator-only option)","(opción solo del administrador)"],
["A animação de abertura é obrigatória ao entrar no sistema.","The opening animation is mandatory when entering the system.","La animación de apertura es obligatoria al entrar en el sistema."]
,
["Tela inicial","Home","Pantalla de inicio"],
["Módulos desta versão: Tela inicial, Ordens de Produção, Planejamento, Usuários e Configurações.","Modules in this version: Home, Production Orders, Planning, Users and Settings.","Módulos de esta versión: Pantalla de inicio, Órdenes de Producción, Planificación, Usuarios y Configuración."],
["Tema claro","Light theme","Tema claro"],
["Tema escuro","Dark theme","Tema oscuro"]
,
["Mudar para o tema claro","Switch to light theme","Cambiar al tema claro"],
["Mudar para o tema escuro","Switch to dark theme","Cambiar al tema oscuro"],
["Mudar tema","Change theme","Cambiar tema"]
];
const RXL=[
[/^(.+) aprovado\(a\)\. Avise a pessoa: ela já pode entrar com login, e-mail e senha\.$/,"$1 approved. Tell the person: they can now sign in with login, e-mail and password.","$1 aprobado(a). Avisa a la persona: ya puede entrar con login, correo y contraseña."],
[/^Editar (OP-\d+)$/,"Edit $1","Editar $1"],
[/^Excluir (OP-\d+)\?$/,"Delete $1?","¿Eliminar $1?"],
[/^(\d+) concluídas · (\d+) em produção$/,"$1 completed · $2 in production","$1 concluidas · $2 en producción"],
[/^meta: (.+) peças$/,"target: $1 pieces","meta: $1 piezas"],
[/^(\d+)% do total$/,"$1% of total","$1% del total"],
[/^(\d+) OP\(s\)\. Toque numa linha para apontar produção ou editar\.$/,"$1 PO(s). Tap a row to log production or edit.","$1 OP(s). Toca una fila para registrar producción o editar."],
[/^Sistema online · dados salvos neste navegador · (.+)$/,"System online · data saved in this browser · $T1","Sistema en línea · datos guardados en este navegador · $T1"],
[/^(Sistema online|Sem conexão com o servidor) · dados salvos no servidor · (.+)$/,"$T1 · data saved on the server · $T2","$T1 · datos guardados en el servidor · $T2"],
[/^Último salvamento: (.+)$/,"Last saved: $1","Último guardado: $1"],
[/^· (Versão \d+)$/,"· $T1","· $T1"],
[/^· Estrutura v(\d+)$/,"· Schema v$1","· Estructura v$1"],
[/^Solicitações pendentes \((\d+)\)$/,"Pending requests ($1)","Solicitudes pendientes ($1)"],
[/^Usuários com acesso \((\d+)\)$/,"Users with access ($1)","Usuarios con acceso ($1)"],
[/^Falta preencher: (.*)\.$/,"Missing: $L1.","Falta completar: $L1."],
[/^Login, senha ou e-mail incorretos\. Confira os dados e tente de novo\. Tentativa (\d+)\.$/,"Incorrect username, password or e-mail. Check your details and try again. Attempt $1.","Usuario, contraseña o correo incorrectos. Revisa los datos e inténtalo de nuevo. Intento $1."],
[/^Mensagem copiada\. Cole no seu e-mail e envie para (.+)$/,"Message copied. Paste it in your e-mail and send it to $1","Mensaje copiado. Pégalo en tu correo y envíalo a $1"],
[/^Já existe um usuário com o login (.+)$/,"A user with username $1 already exists","Ya existe un usuario con el usuario $1"],
[/^O login (.+) já está em uso ou com pedido pendente\.$/,"The username $1 is already in use or has a pending request.","El usuario $1 ya está en uso o tiene una solicitud pendiente."],
[/^Solicitação de (.+) importada$/,"Request from $1 imported","Solicitud de $1 importada"],
[/^(.+) aprovado\(a\)\. Envie a chave de acesso para ele\(a\) entrar\.$/,"$1 approved. Send the access key so they can sign in.","$1 aprobado(a). Envía la clave de acceso para que pueda entrar."],
[/^(.+) desbloqueado\(a\)$/,"$1 unblocked","$1 desbloqueado(a)"],
[/^(.+) bloqueado\(a\)$/,"$1 blocked","$1 bloqueado(a)"],
[/^Recusar o cadastro de (.+) \((.+)\)\?$/,"Reject the registration of $1 ($2)?","¿Rechazar el registro de $1 ($2)?"],
[/^Cadastro aprovado![\s\S]*?enviar a chave de acesso para (.+) \((.+)\)\?$/,"Registration approved!\n\nOpen an e-mail to send the access key to $1 ($2)?","¡Registro aprobado!\n\n¿Abrir un correo para enviar la clave de acceso a $1 ($2)?"]
];
const I18N=new Map(DICT.map(d=>[d[0],{en:d[1],es:d[2]}]));
function lookupTX(k){const h=I18N.get(k);if(h)return h[LANG];
 if(k.endsWith(':')){const h2=I18N.get(k.slice(0,-1));if(h2)return h2[LANG]+':'}
 for(const x of RXL){const m=k.match(x[0]);if(m)return x[LANG==='en'?1:2].replace(/\$(T|L)?(\d)/g,(_,f,i)=>{const g=m[i]??'';return f==='T'?TX(g):f==='L'?g.split(', ').map(TX).join(', '):g})}
 return null}
function TX(s){if(LANG==='pt'||typeof s!=='string')return s;const k=s.trim();if(!k)return s;const r=lookupTX(k);if(r===null)return s;const i=s.indexOf(k);return s.slice(0,i)+r+s.slice(i+k.length)}
const NO=new WeakMap(),AO=new WeakMap(),ATT=['placeholder','aria-label','title','alt'];
function applyI18n(root){root=root||document.body;if(!root)return;
 const w=document.createTreeWalker(root,NodeFilter.SHOW_TEXT,{acceptNode:n=>/^(SCRIPT|STYLE|TEXTAREA)$/.test(n.parentNode.nodeName)?NodeFilter.FILTER_REJECT:NodeFilter.FILTER_ACCEPT}),ns=[];
 while(w.nextNode())ns.push(w.currentNode);
 for(const n of ns){let r=NO.get(n);if(!r||n.data!==r.l)r={o:n.data,l:n.data};const t=TX(r.o);if(t!==n.data)n.data=t;r.l=n.data;NO.set(n,r)}
 const els=[...root.querySelectorAll('[placeholder],[aria-label],[title],[alt]')];if(root.getAttribute&&ATT.some(a=>root.hasAttribute(a)))els.push(root);
 for(const el of els){let m=AO.get(el);if(!m){m={};AO.set(el,m)}
  for(const a of ATT){if(!el.hasAttribute(a))continue;const cur=el.getAttribute(a);let r=m[a];if(!r||cur!==r.l)r={o:cur,l:cur};const t=TX(r.o);if(t!==cur)el.setAttribute(a,t);r.l=t;m[a]=r}}}
function saveUI(){try{localStorage.setItem(UI_KEY,JSON.stringify({tema:THEME,idioma:LANG}))}catch(e){}}
const SUN_SVG='<svg class="ic" viewBox="0 0 24 24" aria-hidden="true"><circle cx="12" cy="12" r="4.3"/><path d="M12 2.6v2.6M12 18.8v2.6M2.6 12h2.6M18.8 12h2.6M5.4 5.4l1.8 1.8M16.8 16.8l1.8 1.8M5.4 18.6l1.8-1.8M16.8 7.2l1.8-1.8"/></svg>',MOON_SVG='<svg class="ic" viewBox="0 0 24 24" aria-hidden="true"><path d="M20.5 14.6A8.4 8.4 0 1 1 9.4 3.5a6.7 6.7 0 0 0 11.1 11.1z"/></svg>';
function markUI(){const t1=document.getElementById('tt1');if(t1){t1.innerHTML=THEME==='dark'?SUN_SVG:MOON_SVG;const tx=THEME==='dark'?'Mudar para o tema claro':'Mudar para o tema escuro';t1.title=TX(tx);t1.setAttribute('aria-label',TX(tx))}document.querySelectorAll('[data-th]').forEach(b=>{const on=b.dataset.th===THEME;b.classList.toggle('on',on);b.setAttribute('aria-pressed',on)});
 document.querySelectorAll('[data-lg]').forEach(b=>{const on=b.dataset.lg===LANG;b.classList.toggle('on',on);b.setAttribute('aria-pressed',on)})}
function setTheme(t){THEME=t==='light'?'light':'dark';document.documentElement.setAttribute('data-theme',THEME);saveUI();markUI()}
function setLang(l){if(!HL[l])return;LANG=l;saveUI();document.documentElement.lang=HL[l];limpaErro();cLimpa();document.title=TX('SISTEMA - PPCPM');applyI18n();clock();
 if(USER){setUserLabel();render()}else markUI()}
function pop(on){const p=$('#gp'),b=$('#gb'),v=on===undefined?p.classList.contains('hide'):on;p.classList.toggle('hide',!v);b.setAttribute('aria-expanded',v)}

const $=(s,e=document)=>e.querySelector(s),KEY='projeart_pcp_ops_v1',PROC=['Corte','Dobra','Solda','Pintura','Montagem'],CAP={Corte:6000,Dobra:5000,Solda:4500,Pintura:4000,Montagem:3500},STS=['Em aberto','Em produção','Concluída'];
const COL={'Em produção':'#2b8cff','Concluída':'#22c55e','Atrasada':'#ef4444','Em aberto':'#8fa6cf','Em risco':'#f5b301'};
const VERSAO='Versão 408';const PROG=[["pg1", "Análise da DBF X Focco - ERP", "PPCPM - ANÁLISE DBF × FOCCO ERP"], ["pg2", "Agrupador | Base", "PPCPM - AGRUPADOR | BASE"], ["pg3", "Roteirização produção", "PPCPM - ROTEIRIZAÇÃO DE PRODUÇÃO"], ["pg4", "Impressão Casada - ERP", "PPCPM - IMPRESSÃO CASADA - ERP"], ["pg5", "Impressão Casada | Multi obra", "PPCPM - IMPRESSÃO CASADA | MULTI OBRA"], ["pg6", "Impressão Grupo - LIC", "PPCPM - IMPRESSÃO GRUPO - LIC"], ["pg7", "Impressão - FLUXO 04", "PPCPM - IMPRESSÃO - FLUXO 04"], ["pg23", "Impressão - Centro de Serviço", "PPCPM - IMPRESSÃO - CENTRO DE SERVIÇO"], ["pg10", "Alteração de Roteiros", "PPCPM - ALTERAÇÃO DE ROTEIROS"], ["pg15", "Gerenciamento de roteiro - ERP", "PPCPM - GERENCIAMENTO DE ROTEIRO - ERP"], ["pg11", "Acesso ao Intranet", "PPCPM - ACESSO AO INTRANET"], ["pg12", "Impressão de Etiquetas", "PPCPM - IMPRESSÃO DE ETIQUETAS"], ["pg13", "Gerar relatórios das ordens", "PPCPM - GERAR RELATÓRIOS DAS ORDENS"], ["pg14", "Engenharia", "PPCPM - ENGENHARIA"], ["pg16", "Visualizador DXF", "PPCPM - VISUALIZADOR DXF"], ["pg17", "Espelhar DXF", "PPCPM - ESPELHAR DXF"], ["pg18", "Corte Inteligente", "PPCPM - CORTE INTELIGENTE"], ["pg19", "Renomear DXF", "PPCPM - RENOMEAR DXF"], ["pg20", "Conversor CAM → DXF", "PPCPM - CONVERSOR CAM → DXF"], ["pg21", "Criar Pasta / Auditoria", "PPCPM - CRIAR PASTA / AUDITORIA"], ["pg22", "Roteirizador DXF", "PPCPM - ROTEIRIZADOR DXF"]];const PACOTE_ATUAL=700;const OBRA_IMPRESSAO='2139-5-01';
const iso=d=>d.getFullYear()+'-'+String(d.getMonth()+1).padStart(2,'0')+'-'+String(d.getDate()).padStart(2,'0');
const addD=n=>{const d=new Date();d.setDate(d.getDate()+n);return iso(d)},today=()=>iso(new Date());
const fd=s=>s.split('-').reverse().slice(0,2).join('/'),sum=(a,k)=>a.reduce((s,o)=>s+(+o[k]||0),0),nf=n=>Math.round(n).toLocaleString(LOC[LANG],{useGrouping:'always'});
const esc=s=>String(s).replace(/[&<>"']/g,c=>({'&':'&amp;','<':'&lt;','>':'&gt;','"':'&quot;',"'":'&#39;'}[c]));
function seed(){return[['Estrutura Metálica',1200,'Solda',-3,700,'Em produção'],['Suporte Industrial',800,'Pintura',3,300,'Em produção'],['Base Equipamento',500,'Dobra',-2,150,'Em produção'],['Perfil Estrutural',1000,'Corte',1,600,'Em produção'],['Chapa Metálica',600,'Montagem',5,0,'Em aberto'],['Suporte',900,'Solda',-5,200,'Em produção'],['Peça Especial',400,'Pintura',2,100,'Em produção'],['Viga Treliçada',1500,'Corte',6,0,'Em aberto'],['Pilar Metálico',700,'Dobra',8,0,'Em aberto'],['Terça Galvanizada',2000,'Corte',-1,2000,'Concluída'],['Guarda-corpo',350,'Montagem',-4,350,'Concluída']].map((r,i)=>({id:'OP-'+(1050+i),produto:r[0],qtde:r[1],proc:r[2],prazo:addD(r[3]),feito:r[4],st:r[5]}))}
/* ===== BANCO DE DADOS LOCAL =====
   Cada tabela fica salva separada no navegador (localStorage), com id, datas e usuário em cada registro.
   A estrutura (TAB) é a mesma das tabelas do banco: em Configurações dá para exportar em SQL (PostgreSQL/Supabase)
   ou JSON. Para ligar um banco real depois, basta trocar get/put por chamadas à API, sem mexer nas telas. */
let USER=null,ops=[],lastSync=null,OFF=false;
const SB_URL='https://zlbgiodxpywrqapjlldg.supabase.co',SB_KEY='sb_publishable_mYX9vBcW3BQnjZYnnrMmhA_EDWpzHQA';
const _mem={},AS={getItem:k=>{try{return sessionStorage.getItem(k)}catch(e){return _mem[k]??null}},setItem:(k,v)=>{try{sessionStorage.setItem(k,v)}catch(e){_mem[k]=v}},removeItem:k=>{try{sessionStorage.removeItem(k)}catch(e){delete _mem[k]}}};
window.__SB=function(){return SB};window.__USER=function(){return USER};/* V351: telas internas (Análise DBF x Focco) usam o banco do app */
let SB=null;try{SB=window.supabase.createClient(SB_URL,SB_KEY,{auth:{storage:AS,persistSession:true,autoRefreshToken:true,detectSessionInUrl:false,flowType:'pkce'}})}catch(e){console.error(e)}
const DB=(()=>{
 const C={perfis:[],solicitacoes:[],historico:[],nAp:0},now=()=>new Date().toISOString();
 async function refresh(){if(!USER||!SB)return false;
  try{const q=[SB.from('ops').select('*').order('id'),SB.from('perfis').select('*').order('criado_em')];
   if(USER.adm)q.push(SB.from('solicitacoes').select('*').order('solicitado_em',{ascending:false}).limit(50),SB.from('historico').select('*').order('em',{ascending:false}).limit(8),SB.from('apontamentos').select('id',{count:'exact',head:true}));
   const r=await Promise.all(q);if(r.some(x=>x.error))throw r.find(x=>x.error).error;
   ops=r[0].data;C.perfis=r[1].data;if(USER.adm){C.solicitacoes=r[2].data;C.historico=r[3].data;C.nAp=r[4].count||0}
   lastSync=now();OFF=false;return true}catch(e){console.error(e);OFF=true;return false}}
 return{now,refresh,get:t=>C[t]||[],nAp:()=>C.nAp,meta:()=>({atualizado_em:lastSync}),
  log(tabela,registro_id,acao,detalhes){if(!SB||!USER)return;SB.from('historico').insert({tabela,registro_id:registro_id==null?null:String(registro_id),acao,detalhes:detalhes||null}).then(()=>{},()=>{})}}})();
function falha(e){console.error(e);toast(e&&e.code==='42501'?'Você não tem permissão para fazer isso.':'Não foi possível falar com o servidor. Confira a internet e tente de novo.')}
let _pt=null;
function savePrefs(){if(!USER||!SB)return;clearTimeout(_pt);_pt=setTimeout(()=>{SB.from('preferencias').upsert({usuario:USER.id,valor:{filtros:{p:F.p,s:F.s,q:F.q},tela:cur,mes:iso(CM),passo:Dial.getStep(),anim:ANIM},atualizado_em:DB.now()}).then(()=>{},()=>{})},600)}
async function loadPrefs(){let v={};try{const r=await SB.from('preferencias').select('valor').maybeSingle();v=(r.data&&r.data.valor)||{}}catch(e){}
 if(v.filtros)Object.assign(F,v.filtros);if(v.mes){const d=new Date(v.mes+'T00:00');if(!isNaN(d)){CM=d;CM.setDate(1)}}if(v.passo)Dial.setStep(v.passo);ANIM=USER&&USER.adm?v.anim!==false:true;return v.tela&&(NAV.some(n=>n[0]===v.tela)||PROG.some(p=>p[0]===v.tela))?v.tela:'home'}
const hm=iso=>iso?new Date(iso).toLocaleString(LOC[LANG],{day:'2-digit',month:'2-digit',year:'numeric',hour:'2-digit',minute:'2-digit'}):'—';
const stat=o=>o.st==='Concluída'?o.st:(o.prazo<today()?'Atrasada':o.st),risk=o=>o.st!=='Concluída'&&o.prazo>=today()&&o.prazo<=addD(2);
const bd=o=>{const s=risk(o)?'Em risco':stat(o);return`<span class="b" style="--c:${COL[s]}">${s}</span>`};
const confirmT=m=>confirm(TX(m)),alertT=m=>alert(TX(m));
function toast(m){const t=document.createElement('div');t.id='toast';t.textContent=TX(m);document.body.append(t);setTimeout(()=>t.remove(),2200)}
/* V404: nota informativa no padrão do aviso do sistema (mesmo cartão do __avisa), mas sem OK e fechando sozinha —
   usada quando é só uma informação do que acabou de acontecer (ex.: "Tela zerada"). */
function avisoInfo(msg){try{
 var U=window.__pjUI;if(!U)return toast(msg);
 var w=document.createElement('div');w.className='pj-nota';
 w.style.cssText='position:fixed;top:16px;left:50%;z-index:2147483200;max-width:min(520px,calc(100vw - 32px));transform:translateX(-50%) translateY(-14px);opacity:0;transition:opacity .22s ease,transform .22s ease';
 var c=document.createElement('div');c.style.cssText=U.caixa;
 var t=U.titulo(document,'SISTEMA PPCPM','info');
 var m=document.createElement('div');m.style.cssText=U.corpo+'font-size:14px;line-height:1.5;white-space:pre-wrap;color:#000';m.textContent=TX(msg);
 c.appendChild(t);c.appendChild(m);w.appendChild(c);document.body.appendChild(w);
 requestAnimationFrame(function(){w.style.opacity='1';w.style.transform='translateX(-50%) translateY(0)'});
 var fim=function(){w.style.opacity='0';w.style.transform='translateX(-50%) translateY(-14px)';setTimeout(function(){w.remove()},260)};
 var tmr=setTimeout(fim,3400);w.addEventListener('click',function(){clearTimeout(tmr);fim()});
}catch(e){toast(msg)}}

$('#lg2').src=$('#lg1').src;

/* ===== CADASTRO DE USUÁRIOS (aprovação do administrador) ===== */
const sha256=(()=>{const K=[],P=[];for(let n=2;P.length<64;n++)if(P.every(p=>n%p))P.push(n);P.forEach(p=>K.push((Math.cbrt(p)%1)*2**32>>>0));
 return str=>{const b=new TextEncoder().encode(str),l=b.length,n=((l+9+63)>>6)<<6,m=new Uint8Array(n);m.set(b);m[l]=128;const dv=new DataView(m.buffer);dv.setUint32(n-4,l*8);
  let H=[0x6a09e667,0xbb67ae85,0x3c6ef372,0xa54ff53a,0x510e527f,0x9b05688c,0x1f83d9ab,0x5be0cd19];const w=new Int32Array(64),r=(x,k)=>x>>>k|x<<32-k;
  for(let i=0;i<n;i+=64){for(let t=0;t<16;t++)w[t]=dv.getUint32(i+t*4);for(let t=16;t<64;t++){const a=w[t-15],c=w[t-2];w[t]=w[t-16]+(r(a,7)^r(a,18)^a>>>3)+w[t-7]+(r(c,17)^r(c,19)^c>>>10)|0}
   let[a,bb,c,d,e,f,g,h]=H;for(let t=0;t<64;t++){const T1=h+(r(e,6)^r(e,11)^r(e,25))+(e&f^~e&g)+K[t]+w[t]|0,T2=(r(a,2)^r(a,13)^r(a,22))+(a&bb^a&c^bb&c)|0;h=g;g=f;f=e;e=d+T1|0;d=c;c=bb;bb=a;a=T1+T2|0}
   H=[a,bb,c,d,e,f,g,h].map((v,j)=>H[j]+v|0)}return H.map(v=>(v>>>0).toString(16).padStart(8,'0')).join('')}})();
const EMAIL_OK=/^[^\s@]+@[^\s@]+\.[^\s@]+$/,b64e=o=>btoa(unescape(encodeURIComponent(JSON.stringify(o)))),b64d=t=>JSON.parse(decodeURIComponent(escape(atob(t))));
const salGerar=()=>[...crypto.getRandomValues(new Uint8Array(12))].map(x=>x.toString(16).padStart(2,'0')).join('');
const uObj=p=>({id:p.id,l:p.login,n:p.nome||p.login,e:p.email,r:p.perfil||'Usuário',adm:!!p.admin});

const vencida=r=>!r||!r.expira_em||Date.now()>Date.parse(r.expira_em);
async function chamar(acao,corpo,tok){try{const h={'Content-Type':'application/json',apikey:SB_KEY};if(tok)h.Authorization='Bearer '+tok;const r=await fetch(SB_URL+'/functions/v1/cadastro',{method:'POST',headers:h,body:JSON.stringify({acao,...corpo})});const j=await r.json();return j&&typeof j==='object'?j:{erro:'erro_interno'}}catch(e){return{erro:'rede'}}}
async function chamarRetry(acao,corpo,tok){let r=await chamar(acao,corpo,tok);if(r.erro==='rede'||r.erro==='erro_interno'){await new Promise(z=>setTimeout(z,1500));r=await chamar(acao,corpo,tok)}return r}
const CK='projeart_pcp:cad';let ULT=null,CT=null;
function ultSet(u){ULT=u;try{u?localStorage.setItem(CK,JSON.stringify(u)):localStorage.removeItem(CK)}catch(e){}}
try{ULT=JSON.parse(localStorage.getItem(CK))}catch(e){}
const CN={'#cu':'login | nome','#cp':'senha','#cp2':'confirmar senha','#ce':'e-mail'};
function cLimpa(){$('#cer').innerHTML='';document.querySelectorAll('#cf .in').forEach(x=>x.classList.remove('bad'))}
function cErro(t,m,campos,foco){cLimpa();t=TX(t);m=TX(m);$('#cer').innerHTML=ico('warn')+'<span><b>'+t+'</b>'+m+'</span>';campos.forEach(c=>$(c).closest('.in').classList.add('bad'));
 const c=$('#cf');c.classList.remove('shk');void c.offsetWidth;c.classList.add('shk');$(foco||campos[0]).focus()}
function lErro(t,m){$('#clerr').innerHTML=t?ico('warn')+'<span><b>'+TX(t)+'</b>'+TX(m)+'</span>':''}
function vForm(){clearInterval(CT);CT=null;$('#cok').classList.add('hide');$('#cexp').classList.add('hide');$('#cfx').classList.remove('hide');$('.lib').classList.remove('hide');cLimpa();lErro()}
function vOk(){$('#cr1').textContent=(ULT&&ULT.login)||'—';$('#cr2').textContent=(ULT&&ULT.email)||'—';$('#cfx').classList.add('hide');$('#cexp').classList.add('hide');$('#cok').classList.remove('hide');$('.lib').classList.remove('hide');lErro();$('.lib').open=true;ctick();clearInterval(CT);CT=setInterval(ctick,1000)}
function vExp(){clearInterval(CT);CT=null;$('#cfx').classList.add('hide');$('#cok').classList.add('hide');$('.lib').classList.add('hide');$('#cexp').classList.remove('hide');lErro()}
function ctick(){if(!ULT)return;const f=Date.parse(ULT.expira_em)-Date.now();if(f<=0){vExp();return}$('#ctm').textContent=String(Math.floor(f/60000)).padStart(2,'0')+':'+String(Math.floor(f%60000/1000)).padStart(2,'0')}
function telaCad(on){const a=on?$('#lf'):$('#cf'),b=on?$('#cf'):$('#lf');a.classList.add('hide');b.classList.remove('hide','sw');void b.offsetWidth;b.classList.add('sw');
 if(on){if(ULT&&!vencida(ULT))vOk();else if(ULT){vExp()}else{vForm();["#cu","#cp","#cp2","#ce"].forEach(x=>{$(x).value=""});$('#cu').focus()}}
 else{limpaErro();$('#lu').focus()}}
$('#cemb').src=$('#lf .emb').src;
$('#addu').onclick=()=>telaCad(true);$('#cback').onclick=()=>telaCad(false);
$('#cnew').onclick=()=>{ultSet(null);vForm();$('#cu').focus()};
$('#clib').addEventListener('input',()=>lErro());
$('#cf').addEventListener('input',e=>{const i=e.target.closest('.in');if(i)i.classList.remove('bad')});
$('#ceye').onclick=()=>{const v=$('#cp').type==='password';['#cp','#cp2'].forEach(x=>$(x).type=v?'text':'password');$('#ceye').innerHTML=ico(v?'eyo':'eye');$('#ceye').setAttribute('aria-label',v?'Ocultar senha':'Mostrar senha');applyI18n($('#cf'))};
function animCad(){return new Promise(res=>{if(!document.getElementById('intro')){document.body.insertAdjacentHTML('beforeend',introHTML());applyI18n($('#intro'));runIntro()}const iv=setInterval(()=>{if(!document.getElementById('intro')){clearInterval(iv);res()}},150);setTimeout(()=>{clearInterval(iv);res()},12000)})}
const ERC={login_invalido:['Login inválido.','Use de 3 a 30 caracteres: letras sem acento, números, ponto, hífen ou sublinhado, sem espaços. Ex.: joao.silva',['#cu']],
 login_indisponivel:['Login indisponível.','Esse login já existe ou já tem um pedido em análise. Escolha outro.',['#cu']],
 email_indisponivel:['E-mail já cadastrado.','Esse e-mail já tem um cadastro. Se foi há mais de 5 minutos sem ativar, aguarde um instante e tente de novo.',['#ce']],
 email_invalido:['E-mail inválido.','Digite um e-mail no formato nome@empresa.com.br.',['#ce']],
 email_nao_autorizado:['E-mail não autorizado.','Use seu e-mail corporativo, terminado em @projeart.ind.br.',['#ce']],
 senha_invalida:['Senha inválida.','A senha precisa ter de 6 a 72 caracteres.',['#cp']],
 muitos_pedidos:['Muitos pedidos.','Muitos cadastros em pouco tempo. Aguarde alguns minutos e tente de novo.',['#cu']],
 email_nao_enviado:['Não foi possível avisar o administrador.','O e-mail para o administrador não pôde ser enviado. Tente de novo em instantes.',['#cu']],
 rede:['Sem conexão com o servidor.','Confira a internet e tente de novo.',['#cu']]};
$('#cf').onsubmit=async e=>{e.preventDefault();cLimpa();
 const l=$('#cu').value.trim().toLowerCase(),s=$('#cp').value,s2=$('#cp2').value,m=$('#ce').value.trim().toLowerCase();
 const vz=[['#cu',!l],['#cp',!s],['#cp2',!s2],['#ce',!m]].filter(x=>x[1]).map(x=>x[0]);
 if(vz.length)return cErro('Preencha todos os campos.','Falta preencher: '+vz.map(x=>CN[x]).join(', ')+'.',vz);
 if(!/^[a-z0-9._-]{3,30}$/.test(l))return cErro(...ERC.login_invalido);
 if(s.length<6)return cErro('Senha muito curta.','A senha precisa ter pelo menos 6 caracteres.',['#cp']);
 if(s!==s2)return cErro('As senhas não conferem.','Digite a mesma senha nos dois campos.',['#cp','#cp2'],'#cp2');
 if(!EMAIL_OK.test(m))return cErro(...ERC.email_invalido);
 if(!/@projeart\.ind\.br$/.test(m))return cErro(...ERC.email_nao_autorizado);
 const b=$('#cfx .btn');b.disabled=true;const r=await chamarRetry('solicitar',{login:l,email:m,senha:s});b.disabled=false;
 if(!r.ok){const x=[...(ERC[r.erro]||['Não foi possível cadastrar.','Tente de novo em instantes.',['#cu']])];if(!ERC[r.erro]||r.erro==='email_nao_enviado')x[1]=TX(x[1])+' ('+(r.detalhe||r.erro||'?')+')';return cErro(...x)}
 ultSet({login:l,email:m,expira_em:r.expira_em});$('#cf').reset();vOk()};
$('#clibb').onclick=async()=>{const k=$('#clib').value.replace(/\s+/g,'');
 if(!/[A-Za-z0-9_-]{32}$/.test(k))return lErro('Chave inválida.','Cole a chave de acesso completa que você recebeu por e-mail.');
 const b=$('#clibb');b.disabled=true;const r=await chamarRetry('ativar',{chave:k});b.disabled=false;
 if(r.erro==='expirada'){ultSet({expira_em:new Date(0).toISOString()});$('#clib').value='';return vExp()}
 if(!r.ok)return r.erro==='rede'?lErro('Sem conexão com o servidor.','Confira a internet e tente de novo.'):lErro('Chave inválida.','Cole a chave de acesso completa que você recebeu por e-mail.');
 ultSet(null);$('#clib').value='';$('.lib').open=false;vForm();telaCad(false);$('#lu').value=r.login;$('#le').value=r.email;$('#lp').value='';$('#lp').focus();
 lOk('Acesso ativado! Digite sua senha e clique em Entrar.')};
/* tela do administrador */
const pend=()=>DB.get('solicitacoes').filter(x=>x.status==='pendente'&&!vencida(x));
const DONO='wadson.lima',souDono=()=>!!(USER&&USER.l===DONO);
const STX={pendente:'Aguardando chave',aprovado:'Ativado',expirado:'Expirado',recusado:'Recusado'};
function usrV(){const P=pend(),U=DB.get('perfis'),R=DB.get('solicitacoes').filter(x=>!(x.status==='pendente'&&!vencida(x))).slice(0,6);
 return`<h2>Usuários e cadastros</h2>
 <div class="pn"><h3>Solicitações pendentes (${P.length})</h3>${P.length?`<div class="tw"><table><tr><th>Login</th><th>E-mail</th><th>Pedido em</th><th>Vale até</th><th>Ação</th></tr>${P.map(x=>`<tr><td>${esc(x.login)}</td><td>${esc(x.email)}</td><td>${hm(x.solicitado_em)}</td><td>${hm(x.expira_em)}</td><td><div class="ua"><button class="mb ok" data-a="apr" data-u="${x.id}">✓ Aprovar agora</button><button class="mb no" data-a="rec" data-u="${x.id}">✕ Recusar</button></div></td></tr>`).join('')}</table></div>`:'<p class="hint" style="margin:0">Nenhum pedido aguardando aprovação.</p>'}
 <p class="hint" style="margin-top:10px">A chave de acesso chega no seu e-mail. Para aprovar, clique em Aprovar agora (mais simples) ou envie a chave ao e-mail corporativo da pessoa em até 5 minutos.</p></div>
 <div class="pn" style="margin-top:12px"><h3>Usuários com acesso (${U.filter(x=>x.ativo).length})</h3><div class="tw"><table><tr><th>Login</th><th>E-mail</th><th>Perfil</th><th>Último acesso</th><th>Situação</th><th>Ação</th></tr>
 ${U.map(x=>`<tr><td>${esc(x.login)}</td><td>${esc(x.email)}</td><td>${esc(x.perfil)}</td><td>${hm(x.ultimo_acesso)}</td><td>${x.admin?'<span class="sit adm">Administrador</span>':!x.ativo&&!x.aprovado_em?'<span class="sit off">Aguardando chave</span>':`<span class="sit ${x.ativo?'on':'off'}">${x.ativo?'Ativo':'Bloqueado'}</span>`}</td><td>${x.login===DONO||(!x.ativo&&!x.aprovado_em)?'—':(x.admin&&!souDono())?'—':`<div class="ua">${x.admin?'':`<button class="mb ${x.ativo?'no':'ok'}" data-a="blq" data-u="${x.id}">${x.ativo?'Bloquear':'Desbloquear'}</button>`}${souDono()&&x.ativo?`<button class="mb ${x.admin?'no':'ok'}" data-a="adm" data-u="${x.id}">${x.admin?'Tirar administrador':'Tornar administrador'}</button>`:''}</div>`}</td></tr>`).join('')}</table></div></div>
 ${R.length?`<div class="pn" style="margin-top:12px"><h3>Pedidos recentes</h3><div class="tw"><table><tr><th>Login</th><th>E-mail</th><th>Pedido em</th><th>Situação</th></tr>${R.map(x=>`<tr><td>${esc(x.login)}</td><td>${esc(x.email)}</td><td>${hm(x.solicitado_em)}</td><td>${STX[x.status]||x.status}</td></tr>`).join('')}</table></div></div>`:''}`}
async function usrAcao(k,id){if(!(USER&&USER.adm))return;
 if(k==='apr'){const r0=DB.get('solicitacoes').find(x=>x.id===id);if(!r0)return;let tok=null;try{tok=(await SB.auth.getSession()).data.session.access_token}catch(e){}
  const r=await chamarRetry('aprovar',{id},tok);if(!r.ok){await DB.refresh();render();return toast(r.erro==='expirada'?'Esse pedido já expirou: a pessoa precisa refazer o cadastro.':'Não foi possível aprovar agora. Tente de novo.')}
  DB.log('solicitacoes',id,'aprovar',{login:r.login});await DB.refresh();render();return toast(r.login+' aprovado(a). Avise a pessoa: ela já pode entrar com login, e-mail e senha.')}
 if(k==='rec'){const r=DB.get('solicitacoes').find(x=>x.id===id);if(!r)return;if(!confirmT(`Recusar o cadastro de ${r.login}?`))return;
  const {error}=await SB.from('solicitacoes').update({expira_em:DB.now(),analisado_por:USER.id}).eq('id',id);if(error)return falha(error);
  DB.log('solicitacoes',id,'recusar',{login:r.login});await DB.refresh();toast('Cadastro recusado');return render()}
 if(k==='blq'){const u=DB.get('perfis').find(x=>x.id===id);if(!u||u.admin)return;
  const {error}=await SB.from('perfis').update({ativo:!u.ativo}).eq('id',id);if(error)return falha(error);
  DB.log('perfis',id,u.ativo?'bloquear':'desbloquear',{login:u.login});await DB.refresh();toast(u.login+(u.ativo?' bloqueado(a)':' desbloqueado(a)'));render()}
 if(k==='adm'){if(!souDono())return;const u=DB.get('perfis').find(x=>x.id===id);if(!u||u.login===DONO)return;
  if(!confirmT(u.admin?`Tirar o acesso de administrador de ${u.login}?`:`Tornar ${u.login} administrador do sistema? Ele vai ver a aba Usuários e as opções de administrador.`))return;
  const {error}=await SB.from('perfis').update({admin:!u.admin}).eq('id',id);if(error)return falha(error);
  DB.log('perfis',id,u.admin?'tirar_admin':'tornar_admin',{login:u.login});await DB.refresh();toast(u.login+(u.admin?' não é mais administrador(a)':' agora é administrador(a). Vale no próximo login dele(a).'));render()}}

/* LOGIN */
$('#eye').onclick=()=>{const p=$('#lp'),v=p.type==='password';p.type=v?'text':'password';$('#eye').innerHTML=ico(v?'eyo':'eye');$('#eye').setAttribute('aria-label',v?'Ocultar senha':'Mostrar senha');applyI18n($('#lf'))};
$('#lf').onsubmit=async e=>{e.preventDefault();const l=$('#lu').value.trim().replace(/\s+/g,' ').toLowerCase(),s=$('#lp').value,m=$('#le').value.trim().toLowerCase();
 const vazio=[['#lu',!l],['#lp',!s],['#le',!m]].filter(x=>x[1]).map(x=>x[0]);
 if(vazio.length)return loginErro('Preencha todos os campos.','Falta preencher: '+vazio.map(x=>({'#lu':'login','#lp':'senha','#le':'e-mail'})[x]).join(', ')+'.',vazio);
 if(!/^[^\s@]+@[^\s@]+\.[^\s@]+$/.test(m))return loginErro('E-mail inválido.','Digite um e-mail no formato nome@empresa.com.br.',['#le']);
 if(!SB)return loginErro('Sem conexão com o servidor.','Não foi possível iniciar a conexão. Atualize a página.',['#lu']);
 const bt=$('#lf .btn');if(bt)bt.disabled=true;LoginAnim.carregando('Conectando ao servidor…');let entrou=false;
 const bad=()=>{FAL++;$('#lp').value='';loginErro('Erro no login.','Login, senha ou e-mail incorretos. Confira os dados e tente de novo.'+(FAL>1?' Tentativa '+FAL+'.':''),['#lu','#lp','#le'],'#lp')};
 try{const {data,error}=await comPrazo(SB.auth.signInWithPassword({email:m,password:s}),25000);
  if(error){if(/fetch|network|failed/i.test(error.message||''))return loginErro('Sem conexão com o servidor.','Confira a internet e tente de novo.',['#lu']);return bad()}
  LoginAnim.etapa('Conferindo usuário…');const p=await comPrazo(perfilDe(data.user.id),20000);
  if(!p||p.login!==l){await SB.auth.signOut();return bad()}
  if(!p.ativo){await SB.auth.signOut();return p.aprovado_em?loginErro('Acesso bloqueado.','Seu usuário está bloqueado. Fale com o administrador do sistema.',['#lu'],'#lu'):loginErro('Acesso ainda não ativado.','Use a chave de acesso enviada pelo administrador (CADASTRE-SE › Ativar acesso). Se já passaram 5 minutos, refaça o cadastro.',['#lu'],'#lu')}
  FAL=0;limpaErro();
  try{if($('#lr').checked)localStorage.setItem(RK,JSON.stringify({l:$('#lu').value.trim(),s,e:$('#le').value.trim()}));else localStorage.removeItem(RK)}catch(x){}
  LoginAnim.etapa('Carregando o sistema…');entrou=true;await LoginAnim.sucesso();coverIntro();await enter(uObj(p),true)}
 catch(x){console.error(x);const iv0=document.getElementById('intro');if(iv0&&!USER)iv0.remove();entrou=false;if(x&&x.prazo){try{SB.auth.signOut()}catch(y){}return loginErro('O servidor demorou para responder.','A internet está lenta ou o servidor não respondeu a tempo. Clique em ENTRAR de novo.',['#lu'])}loginErro('Sem conexão com o servidor.','Confira a internet e tente de novo.',['#lu'])}
 finally{if(bt)bt.disabled=false;if(entrou)setTimeout(()=>LoginAnim.limpar(),400);else LoginAnim.parar()}};
/* ENTRAR COM GOOGLE — e-mail corporativo: se for a primeira vez, o cadastro é criado/ativado sozinho (V246); o cadastro normal continua com a chave de acesso */
$('#lgg').onclick=async()=>{if(!SB)return loginErro('Sem conexão com o servidor.','Não foi possível iniciar a conexão. Atualize a página.',['#lu']);
 const b=$('#lgg'),t=b.querySelector('span');b.disabled=true;t.textContent=TX('Abrindo o Google…');limpaErro();
 try{const cfg=await comPrazo(fetch(SB_URL+'/auth/v1/settings',{headers:{apikey:SB_KEY}}).then(r=>r.json()),15000);
  if(!(cfg&&cfg.external&&cfg.external.google))throw Object.assign(new Error('off'),{off:true});
  const {error}=await SB.auth.signInWithOAuth({provider:'google',options:{redirectTo:location.origin+location.pathname,queryParams:{prompt:'select_account'}}});if(error)throw error}
 catch(x){console.error(x);b.disabled=false;t.textContent=TX('Entrar com Google');
  if(x&&x.off)return loginErro('Entrar com Google ainda não está ligado.','O administrador precisa ativar o login pelo Google no servidor. Por enquanto, entre com login, senha e e-mail.',['#lu']);
  loginErro('Não foi possível abrir o Google.','Confira a internet e tente de novo.',['#lu'])}};
async function voltaDoGoogle(){const q=new URLSearchParams(location.search),h=new URLSearchParams(location.hash.slice(1)),code=q.get('code'),erro=q.get('error_description')||h.get('error_description');
 if(!code&&!erro)return null;history.replaceState(null,'',location.pathname);
 if(erro){loginErro('O Google não liberou a entrada.',erro.replace(/\+/g,' '),['#lu']);return null}
 coverIntro();const {data,error}=await comPrazo(SB.auth.exchangeCodeForSession(code),25000);if(error)throw error;
 const u=data.user;let p=await comPrazo(perfilDe(u.id),20000);
 /* V246: primeira vez com o Google + e-mail corporativo → o cadastro é feito/ativado sozinho, sem chave de acesso */
 if(!p||(!p.ativo&&!p.aprovado_em)){const tok=data.session&&data.session.access_token;const r=await comPrazo(chamar('google',{},tok),30000);
  if(r&&r.ok)p=await comPrazo(perfilDe(u.id),20000);
  else{await SB.auth.signOut();const e=r&&r.erro;
   if(e==='email_nao_autorizado'){loginErro('Use o seu e-mail corporativo.','A conta Google '+(u.email||'')+' não é do e-mail da empresa (@projeart.ind.br). Entre com a conta Google do seu e-mail corporativo.',['#lu']);return null}
   if(e==='bloqueado'){loginErro('Acesso bloqueado.','Seu usuário está bloqueado. Fale com o administrador do sistema.',['#lu'],'#lu');return null}
   if(e==='email_nao_verificado'){loginErro('E-mail do Google não confirmado.','Confirme o e-mail na sua conta Google e tente de novo.',['#lu']);return null}
   if(e==='rede'){loginErro('Sem conexão com o servidor.','Confira a internet e tente de novo.',['#lu']);return null}
   loginErro('Não foi possível criar o seu cadastro.','Tente entrar com o Google de novo. Se continuar, fale com o administrador do sistema.'+(r&&r.detalhe?' ('+r.detalhe+')':''),['#lu']);return null}}
 if(!p){await SB.auth.signOut();loginErro('Conta Google sem cadastro.','O e-mail '+(u.email||'')+' não tem cadastro aprovado no sistema. Entre com a conta Google do seu e-mail cadastrado, ou peça o cadastro em CADASTRE-SE.',['#lu']);return null}
 if(!p.ativo){await SB.auth.signOut();p.aprovado_em?loginErro('Acesso bloqueado.','Seu usuário está bloqueado. Fale com o administrador do sistema.',['#lu'],'#lu'):loginErro('Acesso ainda não ativado.','Use a chave de acesso enviada pelo administrador (CADASTRE-SE › Ativar acesso). Se já passaram 5 minutos, refaça o cadastro.',['#lu'],'#lu');return null}
 return p}
// espera no máximo 'ms': o botão nunca fica girando para sempre
function comPrazo(p,ms){let t;return Promise.race([p,new Promise((_,r)=>{t=setTimeout(()=>r(Object.assign(new Error('prazo'),{prazo:true})),ms)})]).finally(()=>clearTimeout(t))}
function coverIntro(){if(!document.getElementById('intro')){document.body.insertAdjacentHTML('beforeend',introHTML());applyI18n($('#intro'))}}
async function perfilDe(id){const r=await SB.from('perfis').select('*').eq('id',id).maybeSingle();return r.data}
const RK='projeart_pcp:lembrar';let FAL=0;
function lOk(t){const e=$('#lok');e.textContent=t?TX(t):'';e.classList.toggle('hide',!t)}
function limpaErro(){lOk();$('#er').innerHTML='';document.querySelectorAll('#lf .in').forEach(x=>x.classList.remove('bad'))}
const LoginAnim={btn:()=>$('#lf .btn'),
 carregando(t){const b=this.btn();if(!b)return;b.dataset.txt=b.dataset.txt||b.textContent;b.classList.remove('btn-sucesso');b.classList.add('btn-carregando');if(t)b.textContent=TX(t)},
 etapa(t){const b=this.btn();if(b&&b.classList.contains('btn-carregando'))b.textContent=TX(t)},
 parar(){const b=this.btn();if(!b)return;b.classList.remove('btn-carregando');if(b.dataset.txt&&!b.classList.contains('btn-sucesso')){b.textContent=b.dataset.txt;applyI18n($('#lf'))}},
 async sucesso(){const b=this.btn(),c=$('#lf');if(!b)return;b.classList.remove('btn-carregando');b.classList.add('btn-sucesso');b.textContent='✓ '+TX('BEM-VINDO');
  const calmo=matchMedia('(prefers-reduced-motion: reduce)').matches;await new Promise(r=>setTimeout(r,calmo?150:500));c.classList.add('login-saindo');await new Promise(r=>setTimeout(r,calmo?50:600))},
 limpar(){const b=this.btn(),c=$('#lf');if(c)c.classList.remove('login-saindo');if(b){b.classList.remove('btn-carregando','btn-sucesso');if(b.dataset.txt){b.textContent=b.dataset.txt;applyI18n($('#lf'))}}}};
function loginErro(t,m,campos,foco){LoginAnim.parar();limpaErro();t=TX(t);m=TX(m);$('#er').innerHTML=ico('warn')+'<span><b>'+t+'</b>'+m+'</span>';
 campos.forEach(c=>$(c).closest('.in').classList.add('bad'));const c=$('#lf');c.classList.remove('shk');void c.offsetWidth;c.classList.add('shk');$(foco||campos[0]).focus()}
$('#lf').addEventListener('input',e=>{const i=e.target.closest('.in');if(i)i.classList.remove('bad')});
function fillRemember(){try{const r=JSON.parse(localStorage.getItem(RK));if(r){$('#lu').value=r.l||'';$('#lp').value=r.s||'';$('#le').value=r.e||'';$('#lr').checked=true;return true}}catch(e){}return false}
fillRemember();
$('#lr').onchange=()=>{if(!$('#lr').checked)try{localStorage.removeItem(RK)}catch(e){}};
let POLL=null;
async function enter(u,doLogin){USER=u;const pref=loadPrefs();await DB.refresh();$('nav .n[data-v=usr]').classList.toggle('hide',!u.adm);SB.rpc('registrar_acesso').then(()=>{},()=>{});DB.log('perfis',u.id,'login');
 $('#login').classList.add('hide');$('#app').classList.remove('hide');setUserLabel();const tl=await pref;if(doLogin&&ANIM){INTRO=true;go('home')}else{const c0=document.getElementById('intro');if(c0&&doLogin)c0.remove();go(tl)}
 clearInterval(POLL);POLL=setInterval(async()=>{if(!USER||document.hidden)return;const a=document.activeElement,dl=$('#dg');if(dl&&dl.open)return;const ok=await DB.refresh();if(ok&&!(a&&/INPUT|SELECT|TEXTAREA/.test(a.tagName))&&!INTRO&&!document.getElementById('intro'))render()},20000)}
$('#out').onclick=async()=>{clearInterval(POLL);zerarTodas();DB.log('perfis',USER&&USER.id,'logout');const s=SB&&SB.auth.signOut();$('#app').classList.add('hide');$('#login').classList.remove('hide');USER=null;ops=[];$('#lp').value='';limpaErro();fillRemember();try{await s}catch(e){}};
function setUserLabel(){if(!USER)return;$('#us').innerHTML=esc(USER.n)+'<small class="us-r"> · '+esc(TX(USER.r))+'</small>'}
function clock(){const d=new Date();$('#dt').textContent=d.toLocaleDateString(LOC[LANG]);$('#hr').textContent=d.toLocaleTimeString(LOC[LANG],{hour:'2-digit',minute:'2-digit'})}clock();setInterval(clock,15000);

/* ÍCONES INDUSTRIAIS (traço) */
const IC={"dash": "<rect x=\"3\" y=\"3\" width=\"7\" height=\"9\" rx=\"1\"/><rect x=\"14\" y=\"3\" width=\"7\" height=\"5\" rx=\"1\"/><rect x=\"14\" y=\"12\" width=\"7\" height=\"9\" rx=\"1\"/><rect x=\"3\" y=\"16\" width=\"7\" height=\"5\" rx=\"1\"/>", "fab": "<path d=\"M2 21h20\"/><path d=\"M3 21V10l5 3v-3l5 3v-3l5 3V4h3v17\"/><path d=\"M7 17h2M11.5 17h2M16 17h2\"/>", "op": "<rect x=\"5\" y=\"4\" width=\"14\" height=\"17\" rx=\"2\"/><path d=\"M9 4V2.8h6V4\"/><path d=\"M9 10h6M9 14h6M9 18h3.5\"/>", "pal": "<rect x=\"4\" y=\"11\" width=\"7\" height=\"6\"/><rect x=\"13\" y=\"11\" width=\"7\" height=\"6\"/><rect x=\"8.5\" y=\"5\" width=\"7\" height=\"6\"/><path d=\"M2 17h20M4 17v3M12 17v3M20 17v3\"/>", "gan": "<path d=\"M3 3v18h18\"/><rect x=\"6\" y=\"5.5\" width=\"7\" height=\"3\" rx=\".6\"/><rect x=\"10\" y=\"10.5\" width=\"8\" height=\"3\" rx=\".6\"/><rect x=\"7\" y=\"15.5\" width=\"6\" height=\"3\" rx=\".6\"/>", "gau": "<path d=\"M3.5 18a9 9 0 1 1 17 0\"/><path d=\"M12 14l4.2-5\"/><circle cx=\"12\" cy=\"14\" r=\"1.6\"/><path d=\"M6.2 11.6l1.2.7M12 6.4v1.4M17.8 11.6l-1.2.7\"/>", "nut": "<path d=\"M12 2.5l8.2 4.75v9.5L12 21.5l-8.2-4.75v-9.5z\"/><path d=\"M8.6 12.3l2.4 2.4 4.5-5\"/>", "kpi": "<path d=\"M3 3v18h18\"/><path d=\"M7 15l4-4 3 3 6-7\"/><path d=\"M16 7h4v4\"/>", "rel": "<path d=\"M14 3H6a1 1 0 0 0-1 1v16a1 1 0 0 0 1 1h12a1 1 0 0 0 1-1V8z\"/><path d=\"M14 3v5h5\"/><path d=\"M9 17v-3M12 17v-6M15 17v-4\"/>", "cfg": "<path d=\"M14.7 6.3a1 1 0 0 0 0 1.4l1.6 1.6a1 1 0 0 0 1.4 0l3.77-3.77a6 6 0 0 1-7.94 7.94l-6.91 6.91a2.12 2.12 0 0 1-3-3l6.91-6.91a6 6 0 0 1 7.94-7.94l-3.76 3.76z\"/>", "cal": "<rect x=\"3\" y=\"5\" width=\"18\" height=\"16\" rx=\"2\"/><path d=\"M3 10h18M8 3v4M16 3v4\"/>", "rel2": "<circle cx=\"12\" cy=\"12\" r=\"9\"/><path d=\"M12 7v5l3 2\"/>", "cap": "<path d=\"M2 17.5h20\"/><path d=\"M4 17.5a8 8 0 0 1 16 0\"/><path d=\"M10 9.6V6h4v3.6\"/><path d=\"M7.5 17.5V14M16.5 17.5V14\"/>", "eye": "<path d=\"M2 12s3.5-7 10-7 10 7 10 7-3.5 7-10 7S2 12 2 12z\"/><circle cx=\"12\" cy=\"12\" r=\"3\"/>", "eyo": "<path d=\"M2 12s3.5-7 10-7 10 7 10 7-3.5 7-10 7S2 12 2 12z\"/><circle cx=\"12\" cy=\"12\" r=\"3\"/><path d=\"M3 3l18 18\"/>", "lock": "<rect x=\"5\" y=\"11\" width=\"14\" height=\"10\" rx=\"2\"/><path d=\"M8 11V7a4 4 0 0 1 8 0v4\"/><path d=\"M12 15v2\"/>", "menu": "<path d=\"M4 6h16M4 12h16M4 18h16\"/>", "warn": "<path d=\"M12 3l10 18H2z\"/><path d=\"M12 10v5M12 18h.01\"/>", "cone": "<path d=\"M9.5 4h5l5 15h-15z\"/><path d=\"M7.7 10h8.6M6.1 15h11.8\"/><path d=\"M3 21h18\"/>"};
IC.db='<ellipse cx="12" cy="5.5" rx="7.5" ry="3"/><path d="M4.5 5.5v6.5c0 1.7 3.4 3 7.5 3s7.5-1.3 7.5-3V5.5"/><path d="M4.5 12v6.5c0 1.7 3.4 3 7.5 3s7.5-1.3 7.5-3V12"/>';IC.moon='<path d="M20 14.5A8 8 0 1 1 9.5 4a6.5 6.5 0 0 0 10.5 10.5z"/>';IC.sun='<circle cx="12" cy="12" r="4"/><path d="M12 2v2M12 20v2M4.9 4.9l1.4 1.4M17.7 17.7l1.4 1.4M2 12h2M20 12h2M4.9 19.1l1.4-1.4M17.7 6.3l1.4-1.4"/>';
IC.usr='<circle cx="10.5" cy="8" r="4.2"/><path d="M3.5 20.5a7.5 7.5 0 0 1 12.2-5.8"/><path d="M18.5 15v6M15.5 18h6"/>';
const ico=(n,c='')=>`<svg class="ic ${c}" viewBox="0 0 24 24" aria-hidden="true">${IC[n]}</svg>`;

/* NAV */
const NAV=[['home','Tela inicial','dash'],['prod','Produção','fab'],['val','Processo de validação','op'],['ops','Ordens de Produção','op'],['rot','Gerenciador de Roteiros','pal'],['exp','Área de impressão','fab'],['fab','Preparação fábrica','gan'],['qual','Planejamento RNC','nut'],['usr','Usuários','usr'],['cfg','Configurações','cfg']];
const CHV='<svg class="ic chv" viewBox="0 0 24 24" aria-hidden="true"><path d="M6 9l6 6 6-6"/></svg>';
/* V213 — tema único dos botões (cinza-azulado claro, letra preta) em todas as abas */
const TEMA_BOT='<style id="tema-bot-v213">html body :is(button.b,label.b,#an-add,#an-buscar,#an-cancelar,#an-focco-buscar,#an-focco-sinc,#an-focco-btn,#an-analisar,#an-exportar,#an-limpar,#an-focco-limpar,.ppn-p,.ppn-s,.b3d,.btn-prim,.btn-limpar):not(.gr-abas>*):not(.bulk-tabs>*):not(.rtabs>*):not(.abas>*):not(.pg-ctrl *):not(.ppn-on):not(.on):not(.modal *):not(.pr-modal *):not([role=dialog] *):not(.x){background:linear-gradient(#e3e8ee,#cdd4de)!important;border:1px solid #98a3b3!important;color:#000!important;border-radius:4px!important;box-shadow:0 1px 1px rgba(16,24,40,.08)!important}html body :is(button.b,label.b,#an-add,#an-buscar,#an-cancelar,#an-focco-buscar,#an-focco-sinc,#an-focco-btn,#an-analisar,#an-exportar,#an-limpar,#an-focco-limpar,.ppn-p,.ppn-s,.b3d,.btn-prim,.btn-limpar):not(.gr-abas>*):not(.bulk-tabs>*):not(.rtabs>*):not(.abas>*):not(.pg-ctrl *):not(.ppn-on):not(.on):not(.modal *):not(.pr-modal *):not([role=dialog] *):not(.x) *{color:#000!important}html body :is(button.b,label.b,#an-add,#an-buscar,#an-cancelar,#an-focco-buscar,#an-focco-sinc,#an-focco-btn,#an-analisar,#an-exportar,#an-limpar,#an-focco-limpar,.ppn-p,.ppn-s,.b3d,.btn-prim,.btn-limpar):not(.gr-abas>*):not(.bulk-tabs>*):not(.rtabs>*):not(.abas>*):not(.pg-ctrl *):not(.ppn-on):not(.on):not(.modal *):not(.pr-modal *):not([role=dialog] *):not(.x) svg{stroke:#000!important}html body :is(button.b,label.b,#an-add,#an-buscar,#an-cancelar,#an-focco-buscar,#an-focco-sinc,#an-focco-btn,#an-analisar,#an-exportar,#an-limpar,#an-focco-limpar,.ppn-p,.ppn-s,.b3d,.btn-prim,.btn-limpar):not(.gr-abas>*):not(.bulk-tabs>*):not(.rtabs>*):not(.abas>*):not(.pg-ctrl *):not(.ppn-on):not(.on):not(.modal *):not(.pr-modal *):not([role=dialog] *):not(.x):hover:not(:disabled){background:linear-gradient(#d9dfe7,#c2cad5)!important;border-color:#808c9e!important;color:#000!important}html body :is(button.b,label.b,#an-add,#an-buscar,#an-cancelar,#an-focco-buscar,#an-focco-sinc,#an-focco-btn,#an-analisar,#an-exportar,#an-limpar,#an-focco-limpar,.ppn-p,.ppn-s,.b3d,.btn-prim,.btn-limpar):not(.gr-abas>*):not(.bulk-tabs>*):not(.rtabs>*):not(.abas>*):not(.pg-ctrl *):not(.ppn-on):not(.on):not(.modal *):not(.pr-modal *):not([role=dialog] *):not(.x):active:not(:disabled){background:#c2cad5!important}html body :is(button.b,label.b,#an-add,#an-buscar,#an-cancelar,#an-focco-buscar,#an-focco-sinc,#an-focco-btn,#an-analisar,#an-exportar,#an-limpar,#an-focco-limpar,.ppn-p,.ppn-s,.b3d,.btn-prim,.btn-limpar):not(.gr-abas>*):not(.bulk-tabs>*):not(.rtabs>*):not(.abas>*):not(.pg-ctrl *):not(.ppn-on):not(.on):not(.modal *):not(.pr-modal *):not([role=dialog] *):not(.x):disabled{background:linear-gradient(#e3e8ee,#cdd4de)!important;border-color:#98a3b3!important;color:#000!important;opacity:.55!important}html body select.f4-alvo,html body .etq-filtros select,html body .etq-filtros input[type=text],html body input#filtro{background:linear-gradient(#f3f5f8,#e6eaf0)!important;border:1px solid #98a3b3!important;color:#000!important;font-weight:700!important}html body select.f4-alvo:focus,html body .etq-filtros select:focus,html body .etq-filtros input:focus,html body input#filtro:focus{background:#fff!important;border-color:#5f6b7a!important}</style>';
/* V224 — quadros no modelo do Agrupador nas abas do padrão novo (ppn) e na Análise DBF */
const TEMA_QUADROS='<style id="tema-quadros-v224">html body .step.ppn-q:not(#zz){background:#eef1f5!important;border:1px solid #545659!important;border-top:3px solid #0b3d91!important}html body .bulk-panel:not(#zz){background:#eef1f5!important;border:1px solid #545659!important;border-top:3px solid #0b3d91!important;border-radius:4px!important;box-shadow:0 1px 2px rgba(15,23,42,.12)!important}html body .bulk-panel>.bulk-title:not(#zz){margin:-14px -16px 12px!important;padding:9px 16px!important;background:linear-gradient(#d7dce3,#c2c9d3)!important;border-bottom:1px solid #aab2bd!important;color:#000!important;font-weight:700!important}html body .bulk-panel>.bulk-title *{color:#000!important;stroke:#000}html body .bulk-tabs>.bulk-tab:not(#zz){background:linear-gradient(#e3e8ee,#cdd4de)!important;border:1px solid #98a3b3!important;color:#000!important;font-weight:700!important;border-radius:4px!important;box-shadow:0 1px 1px rgba(16,24,40,.08)!important}html body .bulk-tabs>.bulk-tab:not(#zz):hover{background:linear-gradient(#d9dfe7,#c2cad5)!important;border-color:#808c9e!important}html body .bulk-tabs>.bulk-tab.active:not(#zz){background:linear-gradient(#c2cad5,#aeb8c5)!important;border-color:#5f6b7a!important;box-shadow:inset 0 1px 2px rgba(0,0,0,.18)!important}html body .bulk-panel select:not(#zz),html body .bulk-panel input[type=text]:not(#zz),html body .bulk-panel input[type=search]:not(#zz),html body .bulk-panel input:not([type]):not(#zz){background:linear-gradient(#f3f5f8,#e6eaf0)!important;border:1px solid #98a3b3!important;color:#000!important;font-weight:700!important;border-radius:4px!important}html body .bulk-panel select:focus,html body .bulk-panel input:focus{background:#fff!important;border-color:#5f6b7a!important}html body .bulk-panel input::placeholder{color:#4b5563!important}html body .cx.res th:not(#zz){text-align:center!important}html body table thead th:not(#zz),html body table thead td:not(#zz){background:linear-gradient(#e3e8ee,#cdd4de)!important;color:#000!important;font-weight:700!important;border-right:1px solid #98a3b3!important;border-bottom:1px solid #98a3b3!important}html body table thead th:not(#zz) *,html body table thead td:not(#zz) *{color:#000!important}html body table thead th:not(#zz) svg{stroke:#000!important}html body .ppn-q{background:#eef1f5!important;border:1px solid #545659!important;border-top:3px solid #0b3d91!important;border-radius:4px!important;box-shadow:0 1px 2px rgba(15,23,42,.12)!important}html body .ppn-q[data-tbq="0"]:not(.res){background:linear-gradient(#e3e7ec,#d5dae1)!important}html body .tb-h{background:linear-gradient(#d7dce3,#c2c9d3)!important;border-bottom:1px solid #aab2bd!important;border-radius:0!important}html body .ppn-q2{background:#eef1f5!important;border:1px solid #99a3af!important;border-radius:4px!important}html body .ppn-d{background:#eef1f5!important;border:1px dashed #a3acb8!important;border-radius:4px!important}html body #an-lista:has(li.tb-vz){background:none!important;border:0!important;padding:0!important}html body .cx #an-lista li.tb-vz.tb-vz{margin:0!important;padding:8px 11px!important}html body .tb-vz,html body #an-focco-lbl.tb-vz,html body .cx #an-lista li.tb-vz.tb-vz{background:#c9d0d8!important;border:1px solid #99a3af!important;color:#111827!important;font-weight:700!important;border-radius:4px!important}</style><scr'+'ipt>(function(){\nvar pg1=!!document.getElementById(\'an-drop\');\nfunction marcar(){\n if(pg1){document.querySelectorAll(\'.cx\').forEach(function(e){e.classList.add(\'ppn-q\')});document.querySelectorAll(\'.drop\').forEach(function(e){e.classList.add(\'ppn-d\')});\n  document.querySelectorAll(\'#an-lista li.fraco\').forEach(function(e){e.classList.add(\'tb-vz\')});\n  var l=document.getElementById(\'an-focco-lbl\');if(l)l.classList.toggle(\'tb-vz\',!l.classList.contains(\'ok\'));}\n document.querySelectorAll(\'.ppn-q:not([data-tbq])\').forEach(function(q){\n  var h=q.firstElementChild; if(!q.offsetWidth)return;\n  if(!h||!(h.matches(\'h1,h2,h3,h4\')||h.querySelector(\'h1,h2,h3,h4,.ppn-n\'))){q.dataset.tbq=\'0\';return}\n  var cs=getComputedStyle(q),pl=parseFloat(cs.paddingLeft)||0,pr=parseFloat(cs.paddingRight)||0,pt=parseFloat(cs.paddingTop)||0;\n  if(h.offsetWidth<q.clientWidth-pl-pr-4){q.dataset.tbq=\'0\';return}\n  var mb=Math.max(parseFloat(getComputedStyle(h).marginBottom)||0,12);\n  h.classList.add(\'tb-h\');\n  h.style.setProperty(\'margin\',(-pt)+\'px \'+(-pr)+\'px \'+mb+\'px \'+(-pl)+\'px\',\'important\');\n  h.style.setProperty(\'padding\',\'10px \'+pr+\'px 10px \'+pl+\'px\',\'important\');\n  q.dataset.tbq=\'1\';});\n}\nfunction ini(){marcar();var t;new MutationObserver(function(){clearTimeout(t);t=setTimeout(marcar,120)}).observe(document.body,{childList:true,subtree:true,attributes:true,attributeFilter:[\'class\',\'hidden\',\'style\']});setInterval(marcar,1500)}\nif(document.readyState===\'loading\')document.addEventListener(\'DOMContentLoaded\',ini);else ini();\n})();</scr'+'ipt>';
const TEMA_QUADROS_PG=['pg1','pg10','pg11','pg12','pg13','pg14','pg15'];
const GRP={val:['pg1'],rot:['pg13','pg10','pg15','pg11'],exp:['pg12','pg14'],fab:['pg22','pg19','pg20','pg17','pg18','pg16','pg21']};const grpOf=id=>GRP.val.includes(id)?'val':GRP.rot.includes(id)?'rot':GRP.exp.includes(id)?'exp':GRP.fab.includes(id)?'fab':'prod';
const subHTML=k=>`<div class="sub" id="sub-${k}">${PROG.filter(p=>grpOf(p[0])===k).sort((a,b)=>(GRP[k]||[]).indexOf(a[0])-(GRP[k]||[]).indexOf(b[0])).map(p=>`<button class="n" data-v="${p[0]}">${ico('rel')}<span>${p[1]}</span></button>`).join('')}</div>`;
$('#nv').innerHTML=NAV.map(n=>n[0]==='ops'?'':(n[0]==='prod'||n[0]==='val'||n[0]==='rot'||n[0]==='exp'||n[0]==='fab')?`<button class="n grp" data-tg="${n[0]}" aria-expanded="false">${ico(n[2])}<span>${n[1]}</span>${CHV}</button>${subHTML(n[0])}`:`<button class="n" data-v="${n[0]}">${ico(n[2])}<span>${n[1]}</span></button>`).join('')+'<div class="plant"><img src="'+$('#nv').dataset.plant+'" alt="" decoding="async"><div><b>Grupo Projeart</b><br>Indústria Metalúrgica</div></div>';
$('#nv').onclick=e=>{const t=e.target.closest('[data-tg]');if(t){const k=t.dataset.tg;return subTg(!$('#sub-'+k).classList.contains('open'),k)}const b=e.target.closest('[data-v]');if(b)go(b.dataset.v)};$('#bg').onclick=()=>$('#nv').classList.toggle('open');

/* V72 · estado da conexão: online / congestionamento / buffer */
let NET='ok';const NETTXT={ok:'Sistema online',slow:'Sistema Congestionamento',buf:'Sistema Buffer'};
const NETLOG=[];let netFalhas=0;
function netUI(){document.querySelectorAll('main .onl').forEach(e=>{e.className='onl'+(NET==='ok'?'':' '+NET);e.lastChild.textContent=NETTXT[NET]});
 document.querySelectorAll('.st span').forEach(e=>{const i=e.querySelector('i'),t=e.lastChild;if(!i||!t)return;i.style.background=NET==='ok'?'':NET==='slow'?'#e0a21a':'#ef4444';t.textContent=' '+NETTXT[NET]+(' · dados salvos no servidor · '+VERSAO)})}
function netSet(n){if(n!==NET){NET=n;netUI()}}
async function netMedir(){
 if(navigator.onLine===false){netFalhas=3;return netSet('buf')}
 const t0=performance.now(),ac=new AbortController(),to=setTimeout(()=>ac.abort(),8000);
 try{await fetch(SB_URL+'/auth/v1/health',{mode:'no-cors',cache:'no-store',signal:ac.signal});netFalhas=0;NETLOG.push(performance.now()-t0)}
 catch(e){netFalhas++;NETLOG.push(8000)}
 clearTimeout(to);if(NETLOG.length>3)NETLOG.shift();
 const med=[...NETLOG].sort((a,b)=>a-b)[Math.floor(NETLOG.length/2)];
 netSet(netFalhas>=2||med>=6000?'buf':(netFalhas===1||med>=1200)?'slow':'ok')}
window.addEventListener('offline',()=>{netFalhas=3;netSet('buf')});window.addEventListener('online',()=>netMedir());
setInterval(netMedir,6000);setTimeout(netMedir,1500);
window.__net=n=>{netSet(n)};window.__irEnvioRoteiro=()=>go('pg11');
/* V230 — avisos de ERRO no idioma escolhido pelo usuário (pt / en / es).
   Troca as mensagens técnicas do navegador/Windows/Python (que vêm em inglês) por uma frase clara no idioma do sistema,
   em qualquer aba e em qualquer aviso (status, janelas, listas, alert). */
(function(){
  const E=[
    [/A requested file or directory could not be found[^.]*\.?|NotFoundError:?[^\n]*|\[Errno 2\][^\n]*|No such file or directory[^\n]*|FileNotFoundError:?[^\n]*/i,
     {pt:'Arquivo ou pasta não encontrado. Ele pode ter sido movido, renomeado ou apagado depois de carregado (ou a pasta de rede está desconectada). Carregue de novo.',
      en:'File or folder not found. It may have been moved, renamed or deleted after it was loaded (or the network folder is disconnected). Load it again.',
      es:'Archivo o carpeta no encontrado. Puede haber sido movido, renombrado o eliminado después de cargarlo (o la carpeta de red está desconectada). Cárguelo de nuevo.'}],
    [/The requested file could not be read[^.]*\.?|NotReadableError:?[^\n]*/i,
     {pt:'Não consegui ler o arquivo. Ele pode estar aberto em outro programa (Excel?) ou foi alterado depois de carregado. Feche e carregue de novo.',
      en:'Could not read the file. It may be open in another program (Excel?) or it changed after it was loaded. Close it and load it again.',
      es:'No se pudo leer el archivo. Puede estar abierto en otro programa (¿Excel?) o cambió después de cargarlo. Ciérrelo y cárguelo de nuevo.'}],
    [/\[Errno 13\][^\n]*|Permission denied[^\n]*|PermissionError:?[^\n]*|The request is not allowed by the user agent[^.]*\.?|NotAllowedError:?[^\n]*|An attempt was made to break through the security policy[^.]*\.?/i,
     {pt:'Sem permissão para acessar o arquivo ou a pasta. Se o arquivo estiver aberto (Excel), feche; se for uma pasta, escolha de novo e clique em "Permitir".',
      en:'No permission to access the file or folder. If the file is open (Excel), close it; if it is a folder, choose it again and click "Allow".',
      es:'Sin permiso para acceder al archivo o la carpeta. Si el archivo está abierto (Excel), ciérrelo; si es una carpeta, elíjala de nuevo y haga clic en "Permitir".'}],
    [/The user aborted a request\.?|The operation was aborted\.?|AbortError:?[^\n]*/i,
     {pt:'Operação cancelada.',en:'Operation cancelled.',es:'Operación cancelada.'}],
    [/Failed to fetch|NetworkError when attempting to fetch resource\.?|Network request failed|Load failed|net::ERR_[A-Z_]+|ERR_CONNECTION_[A-Z_]+|ECONNREFUSED|timed? ?out[^\n]*/i,
     {pt:'Sem conexão com o servidor. Verifique a internet/rede e tente de novo.',en:'No connection to the server. Check the internet/network and try again.',es:'Sin conexión con el servidor. Verifique internet/la red e intente de nuevo.'}],
    [/The quota has been exceeded\.?|QuotaExceededError:?[^\n]*|No space left on device[^\n]*|\[Errno 28\][^\n]*/i,
     {pt:'Sem espaço para salvar. Libere espaço no disco e tente de novo.',en:'Not enough space to save. Free up disk space and try again.',es:'Sin espacio para guardar. Libere espacio en el disco e intente de nuevo.'}],
    [/The object is in an invalid state\.?|InvalidStateError:?[^\n]*|NoModificationAllowedError:?[^\n]*|InvalidModificationError:?[^\n]*/i,
     {pt:'O arquivo está em uso ou mudou. Feche-o em outros programas e tente de novo.',en:'The file is in use or has changed. Close it in other programs and try again.',es:'El archivo está en uso o cambió. Ciérrelo en otros programas e intente de nuevo.'}],
    [/Unexpected end of JSON input|Unexpected token [^\n]* in JSON[^\n]*|is not valid JSON[^\n]*|JSON\.parse[^\n]*/i,
     {pt:'O servidor respondeu algo inesperado. Tente de novo em alguns segundos.',en:'The server sent an unexpected response. Try again in a few seconds.',es:'El servidor respondió algo inesperado. Intente de nuevo en unos segundos.'}],
    [/Cannot read propert(?:y|ies) of (?:undefined|null)[^\n]*|undefined is not an object[^\n]*|null is not an object[^\n]*|[\w$.]+ is not a function|[\w$]+ is not defined|Maximum call stack size exceeded/i,
     {pt:'Erro interno do sistema. Clique em "Atualizar" e tente de novo; se continuar, avise o PCP.',en:'Internal system error. Click "Update" and try again; if it keeps happening, tell the PCP team.',es:'Error interno del sistema. Haga clic en "Actualizar" e intente de nuevo; si continúa, avise al PCP.'}],
    [/Out of memory|Array buffer allocation failed|MemoryError[^\n]*/i,
     {pt:'Memória insuficiente para esse arquivo. Feche outras abas/programas e tente de novo.',en:'Not enough memory for this file. Close other tabs/programs and try again.',es:'Memoria insuficiente para ese archivo. Cierre otras pestañas/programas e intente de nuevo.'}],
    [/(?:^|\s)erro desconhecido(?=\s|$)|(?:^|\s)Unknown error(?=\s|$)/i,{pt:' Erro desconhecido.',en:' Unknown error.',es:' Error desconocido.'}],
  ];
  function lang(){try{const u=JSON.parse(localStorage.getItem('projeart_pcp:ui')||'{}');return {pt:1,en:1,es:1}[u.idioma]?u.idioma:'pt'}catch(e){return 'pt'}}
  function traduz(t){if(!t||t.length>4000||!/[a-z]{3}/i.test(t))return t;const L=lang();let r=t;
    for(const [re,m] of E){if(re.test(r)&&!r.includes(m[L]))r=r.replace(re,m[L])}return r}
  window.__traduzErro=traduz;
  function instalar(w){try{const d=w.document;if(!d||d.__errI18n)return;d.__errI18n=1;
      const PROIB=/^(SCRIPT|STYLE|TEXTAREA|CODE|PRE|NOSCRIPT|TEMPLATE)$/;
      const fazer=n=>{if(n.nodeType===3){const pe=n.parentNode;if(!pe||PROIB.test(pe.nodeName)||(pe.closest&&pe.closest('script,style,textarea,[contenteditable],[data-semtrad]')))return;const v=n.nodeValue,t=traduz(v);if(t!==v)n.nodeValue=t;return}
        if(n.nodeType!==1||PROIB.test(n.tagName))return;
        const it=d.createTreeWalker(n,4);let x;const l=[];while((x=it.nextNode()))l.push(x);l.forEach(fazer)};
      const ini=()=>{fazer(d.body);new w.MutationObserver(ms=>{for(const m of ms){if(m.type==='characterData')fazer(m.target);else m.addedNodes.forEach(fazer)}})
        .observe(d.body,{childList:true,subtree:true,characterData:true})};
      if(d.body)ini();else d.addEventListener('DOMContentLoaded',ini);
    }catch(e){}}
  window.__errI18nInstalar=instalar;instalar(window);
})();
/* ===== ATUALIZAÇÃO AUTOMÁTICA (publicado na web) =====
   Compara a versão deste sistema com /versao.json do servidor. Se houver uma nova, avisa o usuário (ou atualiza sozinho na tela de login). */
(function(){
  if(!/^https?:$/.test(location.protocol))return;
  const ATUAL=VERSAO;let avisada='',ocupado=false;
  /* V400 — fim da tela "Não é possível acessar esse site / 127.0.0.1 recusou a conexão".
     Ela aparecia quando a tela recarregava (Atualizar agora, F5) justamente nos segundos em que o PPCPM instalado
     reinicia para pôr a versão nova. Agora: (1) nunca recarrega sem antes confirmar que o servidor do PC respondeu;
     (2) se o servidor sair do ar com a tela aberta, aparece "SISTEMA PPCPM - AGUARDE · Reiniciando o sistema" e some
     sozinho quando ele volta; (3) F5 / Ctrl+R (na tela principal e dentro das abas) passam pelo mesmo cuidado. */
  (function(){
    const local=location.protocol==='http:'&&/^(127\.0\.0\.1|localhost|\d+\.\d+\.\d+\.\d+)$/.test(location.hostname);
    const esp=ms=>new Promise(r=>setTimeout(r,ms));
    async function vivo(){const c=new AbortController();const t=setTimeout(()=>c.abort(),2500);
      try{await fetch('/api/status?t='+Date.now(),{cache:'no-store',signal:c.signal});return true}catch(e){return false}finally{clearTimeout(t)}}
    let card=null,ini=0,rel=null;
    function mostrar(txt){if(!card){cssRein();card=document.createElement('div');card.id='reinAviso';card.className='rein-fundo';
        card.innerHTML='<div class="rein-card" role="alertdialog" aria-live="assertive"><div class="rein-tit"><span class="rein-ic"><svg width="16" height="16" viewBox="0 0 24 24" fill="none" stroke="#fff" stroke-width="2.6" stroke-linecap="round" stroke-linejoin="round"><path d="M20 11A8 8 0 0 0 5.6 6.3L4 8M4 4v4h4M4 13a8 8 0 0 0 14.4 4.7L20 16m0 4v-4h-4"/></svg></span>SISTEMA PPCPM - AGUARDE</div>'
          +'<div class="rein-corpo"><span class="rein-gira"></span><div><b data-t>Reiniciando o sistema…</b><span>a versão nova está sendo instalada. Não feche o sistema — a tela volta sozinha e nada do que você fez é perdido.</span><i data-r>⏱ 00:00</i></div></div></div>';
        document.body.appendChild(card);ini=Date.now();rel=setInterval(()=>{const s=Math.round((Date.now()-ini)/1000);const r=card&&card.querySelector('[data-r]');if(r)r.textContent='⏱ '+String(Math.floor(s/60)).padStart(2,'0')+':'+String(s%60).padStart(2,'0')},1000)}
      if(txt)card.querySelector('[data-t]').textContent=txt}
    function esconder(){if(card){card.remove();card=null;clearInterval(rel)}}
    function cssRein(){if(document.getElementById('reinCss'))return;const st=document.createElement('style');st.id='reinCss';st.textContent=`
.rein-fundo{position:fixed;inset:0;z-index:100000;background:rgba(15,23,42,.45);display:flex;align-items:center;justify-content:center;font-family:'Segoe UI',Roboto,Arial,sans-serif}
.rein-card{width:440px;max-width:calc(100vw - 32px);background:linear-gradient(180deg,#eef1f4,#dfe4ea);border:1px solid #000;border-top:4px solid #0b3d91;border-radius:6px;box-shadow:0 14px 34px rgba(0,0,0,.38);color:#000;overflow:hidden}
.rein-tit{display:flex;align-items:center;gap:10px;padding:11px 14px;font-weight:700;font-size:15px;background:linear-gradient(180deg,#f6f7f9,#e3e7ec);border-bottom:1px solid #b6bec8}
.rein-ic{width:26px;height:26px;border-radius:50%;background:#0b3d91;display:inline-flex;align-items:center;justify-content:center;flex:none}
.rein-corpo{display:flex;gap:14px;align-items:flex-start;padding:16px 16px 18px;font-size:13px;line-height:1.45}
.rein-corpo b{display:block;font-size:14px;margin-bottom:2px}.rein-corpo span{display:block;color:#3b4450}
.rein-corpo i{display:inline-block;margin-top:8px;font:700 12px Consolas,monospace;color:#0b3d91;background:#e8eef8;border:1px solid #b9c7de;border-radius:3px;padding:1px 7px;font-style:normal}
.rein-gira{flex:none;width:22px;height:22px;margin-top:2px;border:3px solid #b7c6df;border-top-color:#0b3d91;border-radius:50%;animation:reinGira .8s linear infinite}
@keyframes reinGira{to{transform:rotate(360deg)}}`;document.head.appendChild(st)}
    /* recarrega só quando o servidor do PC estiver respondendo (2 respostas seguidas) */
    window.__recarregarSeguro=async function(txt){
      if(!local){location.reload();return}
      await esp(1200);                                   /* dá tempo de o reinício começar, se for o caso */
      let ok=0;const t0=Date.now();
      while(Date.now()-t0<300000){
        if(await vivo()){if(++ok>=2){window.__semPerguntaSair=1;location.reload();return}}
        else{ok=0;mostrar(txt||'Reiniciando o sistema…')}
        await esp(1000)}
      mostrar('O sistema está demorando para voltar…');
    };
    if(!local)return;
    /* vigia: servidor caiu com a tela aberta → aviso; voltou → some */
    let caido=0;
    setInterval(async()=>{if(document.hidden&&!card)return;
      if(await vivo()){caido=0;if(card&&!window.__reinRecarregando)esconder()}
      else if(++caido>=1)mostrar()},4000);
    /* F5 / Ctrl+R / Ctrl+F5: passam pelo recarregar seguro (tela principal e abas) */
    function tecla(e){const k=e.key;if(k==='F5'||((e.ctrlKey||e.metaKey)&&(k==='r'||k==='R'))){e.preventDefault();e.stopPropagation();window.__reinRecarregando=1;window.__recarregarSeguro()}}
    window.addEventListener('keydown',tecla,true);
    setInterval(()=>{document.querySelectorAll('iframe').forEach(f=>{try{const d=f.contentDocument;if(d&&!d.__reinTecla){d.__reinTecla=1;d.addEventListener('keydown',tecla,true)}}catch(e){}})},2000);
  })();
  /* V227 — aviso "Atualização obrigatória" (tema Projeart): Agora / 1 / 2 / 3 minutos, padrão = Agora.
     Se ignorar, agenda sozinho (3 min). No fim: salva a tela (aba aberta + campos) e atualiza; depois restaura. */
  const CHAVE_ATU='ppcpm_trabalho_antes_atualizar';
  function cssAtu(){if(document.getElementById('atuCss'))return;const st=document.createElement('style');st.id='atuCss';st.textContent=`
.atu-pj{position:fixed;top:16px;right:16px;z-index:99999;width:520px;max-width:calc(100vw - 32px);padding:12px 14px;background:linear-gradient(180deg,#eef1f4,#d3d9e0);border:1px solid #000;border-top:4px solid #c62828;border-radius:6px;box-shadow:0 10px 26px rgba(0,0,0,.35);font-family:'Segoe UI',Roboto,Arial,sans-serif;color:#000;font-size:13px;animation:atuEntrar .25s ease-out}
@keyframes atuEntrar{from{opacity:0;transform:translateY(-10px)}to{opacity:1;transform:none}}
.atu-pj [hidden]{display:none!important}
.atu-lin{display:flex;align-items:center;gap:12px}.atu-lin>svg{color:#c62828;flex-shrink:0}
.atu-tit{font-weight:700;font-size:15px}.atu-sub{font-size:12px;color:#3b4450;line-height:1.45}
.atu-rod{display:flex;align-items:center;gap:8px;margin-top:12px;padding-top:10px;border-top:1px solid #b6bec8}
.atu-rod label{font-size:12px;font-weight:600;color:#3b4450}
.atu-rod select{font-family:inherit;font-size:13px;font-weight:700;color:#000;padding:6px 8px;border:1px solid #8f9aa7;border-radius:4px;background:#e2e6eb;cursor:pointer;color-scheme:light}
.atu-rod .atu-agora{margin-left:auto}
.atu-btn{display:inline-flex;align-items:center;gap:6px;font-family:inherit;font-size:13px;font-weight:700;color:#000;padding:7px 14px;cursor:pointer;white-space:nowrap;background:linear-gradient(180deg,#f3f5f7,#d9dee5);border:1px solid #8f9aa7;border-radius:4px;box-shadow:inset 0 1px 0 #fff}
.atu-btn:hover{background:linear-gradient(180deg,#e7ebef,#c9d0d8)}
.atu-btn.azul{background:linear-gradient(180deg,#1a52b0,#0b3d91);border-color:#082e6e;color:#fff;box-shadow:inset 0 1px 0 rgba(255,255,255,.25)}
.atu-btn.azul:hover{background:linear-gradient(180deg,#0f469e,#082e6e)}
.atu-tempo{font-family:Consolas,'Courier New',monospace;font-weight:700;font-size:18px;color:#c62828;min-width:56px;text-align:right}
.atu-barra{height:5px;margin-top:10px;background:#c3cad3;border-radius:3px;overflow:hidden}.atu-barra span{display:block;height:100%;width:100%;background:#c62828;transition:width 1s linear}
.atu-etapas{list-style:none;margin:10px 0 0;padding:0;font-size:13px}
.atu-etapas li{display:flex;align-items:center;gap:8px;padding:3px 0;color:#8a94a3;font-weight:600}
.atu-etapas li.feito{color:#1e9e4a}.atu-etapas li.agora{color:#000}
.atu-etapas li .mk{width:16px;height:16px;display:inline-flex;align-items:center;justify-content:center}
.atu-etapas li.agora .mk::before{content:"";width:12px;height:12px;border-radius:50%;border:2px solid #000;border-top-color:transparent;animation:atuGirar .7s linear infinite}
.atu-etapas li.feito .mk::before{content:"✓";font-weight:800}.atu-etapas li.espera .mk::before{content:"•"}
@keyframes atuGirar{to{transform:rotate(360deg)}}
.atu-restaurado{position:fixed;top:16px;right:16px;z-index:99999;display:flex;align-items:center;gap:10px;padding:10px 14px;background:linear-gradient(180deg,#eef1f4,#d3d9e0);border:1px solid #000;border-left:6px solid #1e9e4a;border-radius:6px;box-shadow:0 10px 26px rgba(0,0,0,.3);font-family:'Segoe UI',Roboto,Arial,sans-serif;font-size:13px;color:#000}
.atu-restaurado svg{color:#1e9e4a;flex:none}`;document.head.appendChild(st)}
  /* V287: guarda TODOS os campos de cada aba aberta (com ou sem id) e o que a aba quiser guardar (__ppcpmSalvar).
     Abas que rodam no Python (Produção, Preparação fábrica) o próprio Python guarda e devolve. */
  function camposDe(doc){const c={};let n=0;doc.querySelectorAll('input,select,textarea').forEach(el=>{const k=el.id||('@'+(n++));if(!el.id)el.dataset.ppcpmK=k;
      if(el.type==='file'||el.type==='password'||el.type==='hidden'||el.closest('#updAviso'))return;c[k]=(el.type==='checkbox'||el.type==='radio')?el.checked:el.value});return c}
  function salvarTela(){const d={tela:typeof cur!=='undefined'?cur:'',campos:{},extra:{},quando:Date.now()};
    try{document.querySelectorAll('#pgpool .pgbox').forEach(b=>{const f=b.querySelector('iframe');try{const w=f&&f.contentWindow;if(!w||!f.contentDocument)return;
      if(w.PR&&w.PR.chamar)return;                                   /* Produção: fica no Python */
      d.campos[b.dataset.pg]=camposDe(f.contentDocument);
      if(typeof w.__ppcpmSalvar==='function'){try{d.extra[b.dataset.pg]=w.__ppcpmSalvar()}catch(e){}}}catch(e){}})}catch(e){}
    try{localStorage.setItem(CHAVE_ATU,JSON.stringify(d))}catch(e){try{d.extra={};localStorage.setItem(CHAVE_ATU,JSON.stringify(d))}catch(_){}}return d}
  function banner(nova){
    if(document.getElementById('updAviso'))return;cssAtu();
    const IC_ATU='<svg width="26" height="26" viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2.2" stroke-linecap="round" stroke-linejoin="round"><path d="M20 11A8 8 0 0 0 5.6 6.3L4 8M4 4v4h4M4 13a8 8 0 0 0 14.4 4.7L20 16m0 4v-4h-4"/></svg>';
    const d=document.createElement('div');d.id='updAviso';d.className='atu-pj';d.setAttribute('role','alertdialog');d.setAttribute('aria-live','assertive');
    const v=String(nova).replace(/[^\wÀ-ú .-]/g,'');
    d.innerHTML='<div data-e="escolha"><div class="atu-lin">'+IC_ATU+'<div><div class="atu-tit">Atualização obrigatória</div><div class="atu-sub"><b>'+v+'</b> — salve o que estiver fazendo e atualize. Seu trabalho fica guardado.</div></div></div>'
      +'<div class="atu-rod"><label for="atuQuando">Atualizar em</label><select id="atuQuando"><option value="0" selected>Agora</option><option value="1">1 minuto</option><option value="2">2 minutos</option><option value="3">3 minutos</option></select>'
      +'<button class="atu-btn" data-a="ok">OK</button><button class="atu-btn azul atu-agora" data-a="agora"><svg width="15" height="15" viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2.4" stroke-linecap="round" stroke-linejoin="round"><path d="M12 4v11m0 0-4-4m4 4 4-4M5 20h14"/></svg>Atualizar agora</button></div></div>'
      +'<div data-e="contagem" hidden><div class="atu-lin"><svg width="24" height="24" viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2.2" stroke-linecap="round" stroke-linejoin="round"><circle cx="12" cy="12" r="9"/><path d="M12 7v5l3 2"/></svg><div style="flex:1"><div class="atu-tit">Atualização obrigatória</div><div class="atu-sub" data-msg>O sistema vai salvar seu trabalho e atualizar sozinho.</div></div><span class="atu-tempo" data-tempo>3:00</span></div>'
      +'<div class="atu-barra"><span data-barra></span></div><div class="atu-rod"><span class="atu-sub">Pode continuar trabalhando. Nada será perdido.</span><button class="atu-btn azul atu-agora" data-a="agora">Atualizar agora</button></div></div>'
      +'<div data-e="final" hidden><div class="atu-lin"><svg width="24" height="24" viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2.2" stroke-linecap="round" stroke-linejoin="round"><path d="M12 3l8 3v6c0 5-3.5 8-8 9-4.5-1-8-4-8-9V6z"/><path d="m9 12 2 2 4-4"/></svg><div><div class="atu-tit">Atualizando o sistema</div><div class="atu-sub">Não feche o sistema. Isso leva alguns segundos.</div></div></div>'
      +'<ul class="atu-etapas"><li data-p="1" class="espera"><span class="mk"></span>Salvando o que você estava fazendo</li><li data-p="2" class="espera"><span class="mk"></span>Baixando a versão nova</li><li data-p="3" class="espera"><span class="mk"></span>Reiniciando o sistema</li></ul></div>';
    document.body.appendChild(d);
    const q=x=>d.querySelector(x),etapa=e=>d.querySelectorAll('[data-e]').forEach(x=>x.hidden=x.dataset.e!==e);
    let relogio=null,emAndamento=false;
    let prazo=setTimeout(()=>contar(3),30000);   // ignorou o aviso: agenda sozinho em 3 minutos
    function contar(min){clearTimeout(prazo);if(min<=0)return executar();etapa('contagem');
      const total=min*60;let resta=total;
      const mostrar=()=>{q('[data-tempo]').textContent=Math.floor(resta/60)+':'+String(resta%60).padStart(2,'0');q('[data-barra]').style.width=(resta/total*100)+'%';
        if(resta<=30)q('[data-msg]').innerHTML='<b>Faltam menos de 30 segundos.</b> O sistema vai salvar seu trabalho e atualizar.'};
      mostrar();clearInterval(relogio);relogio=setInterval(()=>{resta--;mostrar();if(resta<=0){clearInterval(relogio);executar()}},1000)}
    async function executar(){if(emAndamento)return;emAndamento=true;clearInterval(relogio);clearTimeout(prazo);etapa('final');
      const passo=(n,e)=>q('[data-p="'+n+'"]').className=e,esp=ms=>new Promise(r=>setTimeout(r,ms));
      try{passo(1,'agora');salvarTela();await esp(500);passo(1,'feito');
        passo(2,'agora');try{await fetch('index.html?t='+Date.now(),{cache:'reload'})}catch(e){}passo(2,'feito');
        passo(3,'agora');await esp(500);window.__semPerguntaSair=1;if(window.__recarregarSeguro)await window.__recarregarSeguro();else location.reload()}
      catch(e){console.error('[PPCPM] falha ao atualizar:',e);emAndamento=false;d.remove()}}
    d.addEventListener('click',e=>{const a=e.target.closest('[data-a]');if(!a)return;if(a.dataset.a==='agora')executar();else contar(Number(q('#atuQuando').value))});
  }
  /* depois de atualizar: volta para a aba que estava aberta e devolve o que estava digitado */
  (function(){let dados=null;try{dados=JSON.parse(localStorage.getItem(CHAVE_ATU)||'null');localStorage.removeItem(CHAVE_ATU)}catch(e){}
    if(!dados||Date.now()-(dados.quando||0)>24*3600000)return;   /* V287: guarda por até 24 h */
    window.__atuRestaurou=true;
    let tent=0;const t=setInterval(()=>{tent++;const app=document.getElementById('app');
      if(tent>60){clearInterval(t);return}
      if(!app||app.classList.contains('hide')||document.getElementById('intro'))return;clearInterval(t);
      try{Object.keys(dados.campos||{}).forEach(pg=>{if(pg!==dados.tela&&typeof telaViva==='function'){const ja=document.querySelector('#pgpool .pgbox[data-pg="'+pg+'"]');const b=telaViva(pg);if(!ja&&b)b.style.display='none'}})}catch(e){}   /* V287: reabre (escondidas) as outras abas que tinham trabalho */
      try{if(dados.tela&&typeof go==='function'&&cur!==dados.tela)go(dados.tela)}catch(e){}
      setTimeout(()=>{Object.entries(dados.campos||{}).forEach(([pg,c])=>{const f=document.querySelector('#pgpool .pgbox[data-pg="'+pg+'"] iframe');if(!f)return;
          try{const doc=f.contentDocument;const semId=[...doc.querySelectorAll('input,select,textarea')];
            try{const ex=(dados.extra||{})[pg];if(ex!=null&&typeof f.contentWindow.__ppcpmRestaurar==='function')f.contentWindow.__ppcpmRestaurar(ex)}catch(e){}
            Object.entries(c).forEach(([id,v])=>{const el=id.startsWith('@')?semId[+id.slice(1)]:doc.getElementById(id);if(!el)return;
            if(el.type==='checkbox'||el.type==='radio'){if(el.checked!==v){el.checked=v;el.dispatchEvent(new Event('change',{bubbles:true}))}}
            else if(v&&el.value!==v){el.value=v;el.dispatchEvent(new Event('input',{bubbles:true}));el.dispatchEvent(new Event('change',{bubbles:true}))}})}catch(e){}});
        cssAtu();const a=document.createElement('div');a.className='atu-restaurado';a.setAttribute('role','status');
        a.innerHTML='<svg width="20" height="20" viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2.4" stroke-linecap="round" stroke-linejoin="round"><circle cx="12" cy="12" r="9"/><path d="m8 12 3 3 5-6"/></svg><span><b>Sistema atualizado.</b> Seu trabalho foi restaurado.</span>';
        document.body.appendChild(a);setTimeout(()=>a.remove(),5000);window.__atuRestaurou=true},2500)},500)})();
  window.__atuObrigatoria=banner;   /* V240: o app instalado (ponte.js) usa este mesmo aviso — só existe um aviso de atualização */
  async function checar(){
    if(ocupado||document.hidden)return;ocupado=true;
    try{
      const r=await fetch('versao.json?t='+Date.now(),{cache:'no-store'});
      if(!r.ok)return;const j=await r.json();
      if(j&&j.versao&&j.versao!==ATUAL&&j.versao!==avisada){
        avisada=j.versao;banner(j.versao);
      }
    }catch(e){}finally{ocupado=false}
  }
  /* depois que a versão nova abre (pelo botão ou F5): avisa que o sistema foi atualizado */
  (function(){let antes='';try{antes=localStorage.getItem('projeart_pcp:versao')||'';localStorage.setItem('projeart_pcp:versao',ATUAL)}catch(e){return}
    if(!antes||antes===ATUAL)return;
    const mostra=()=>{if(document.getElementById('updFeito')||window.__atuRestaurou||document.querySelector('.atu-restaurado'))return;const d=document.createElement('div');d.id='updFeito';d.setAttribute('role','status');
      d.style.cssText='position:fixed;right:18px;top:18px;z-index:99999;display:flex;align-items:center;gap:12px;background:#e8ebef;color:#1f2937;border:1px solid #c9d0d9;border-left:5px solid #16a34a;border-radius:10px;padding:12px 14px;box-shadow:0 8px 28px rgba(0,0,0,.35);font:600 13px Arial,Helvetica,sans-serif;max-width:420px';
      d.innerHTML='<span><b style="font-weight:800">Sistema atualizado</b><br><span style="font-weight:500;color:#4b5563">'+antes+' → '+ATUAL+'. Você já está na versão nova.</span></span><button id="updFeitoOk" style="background:#0b5cad;color:#fff;border:1px solid #0b5cad;border-radius:7px;padding:8px 14px;font:700 13px Arial,Helvetica,sans-serif;cursor:pointer">OK</button>';
      document.body.appendChild(d);d.querySelector('#updFeitoOk').onclick=()=>d.remove();setTimeout(()=>{if(d.isConnected)d.remove()},12000)};
    if(document.body)setTimeout(mostra,1200);else document.addEventListener('DOMContentLoaded',()=>setTimeout(mostra,1200))})();
  setInterval(checar,90000);
  document.addEventListener('visibilitychange',()=>{if(!document.hidden)checar()});
  window.addEventListener('focus',checar);
  setTimeout(checar,5000);
})();

let cur='home';const F={p:'',s:'',q:''};let CM=new Date();CM.setDate(1);
function subTg(o,k){k=k||'prod';$('#sub-'+k).classList.toggle('open',o);const g=$('nav .grp[data-tg='+k+']');g.setAttribute('aria-expanded',o);g.classList.toggle('opn',o)}
function go(v){cur=v;$('#nv').classList.remove('open');document.querySelectorAll('nav .n').forEach(b=>b.classList.toggle('on',b.dataset.v===v));{const gv=/^pg/.test(v)?grpOf(v):'';['prod','val','rot','exp','fab'].forEach(k=>{if(gv===k)subTg(true,k);$('nav .grp[data-tg='+k+']').classList.toggle('in',gv===k)})}render();scrollTo(0,0);savePrefs()}
function prodV(){const p=PROG.find(x=>x[0]===cur);return`<div class="prh"><h2 class="up"${/^pg\d+$/.test(cur)?' style="text-align:center"':''}>${p[2]}</h2><div class="prr"><button type="button" class="pgreset" data-pgreset="${cur}" title="Apaga os dados desta tela para começar outro projeto"><svg viewBox="0 0 24 24" aria-hidden="true"><path d="M20 12a8 8 0 1 1-2.34-5.66"/><path d="M20 4v5h-5"/></svg>Atualizar</button>${/^pg\d+$/.test(cur)?`<span class="onl${NET==='ok'?'':' '+NET}" role="status"><i></i>${NETTXT[NET]}</span>`:''}</div></div>`}
/* V145 — cada tela (pgN) fica VIVA em segundo plano ao trocar de aba: nada do que o usuário carregou/fez se perde.
   Só zera quando ele clica em ATUALIZAR (ou sai do sistema). */
function telaViva(pg){const pool=$('#pgpool');let box=pool.querySelector(`.pgbox[data-pg="${pg}"]`);
 if(!box){const p=PROG.find(x=>x[0]===pg);box=document.createElement('div');box.className='pn pgbox';box.dataset.pg=pg;
  box.style.cssText=`padding:0;overflow:hidden;background:${/^pg(?:[1-9]|1[0-4])$/.test(pg)?'#eef1f6':'#0b0e14'}`;
  box.innerHTML=`<iframe data-pg="${pg}" title="${p?p[2]:''}" style="width:100%;height:calc(100vh - 170px);min-height:520px;border:0;display:block"></iframe>`;
  pool.appendChild(box);box.firstChild.srcdoc=document.getElementById('src-'+pg).textContent.replace(/<\\\/script/g,'</script')+TEMA_BOT+'<scr'+'ipt>try{parent.__errI18nInstalar&&parent.__errI18nInstalar(window)}catch(e){}try{parent.janZoom&&parent.janZoom(document,{chave:"aba:'+pg+'",aba:1})}catch(e){}try{parent.__pjFiltroArquivos&&parent.__pjFiltroArquivos(window)}catch(e){}try{parent.__selTabela&&parent.__selTabela(window)}catch(e){}try{parent.__pjInstalarJanela&&parent.__pjInstalarJanela(window)}catch(e){}</scr'+'ipt>'+(TEMA_QUADROS_PG.includes(pg)?TEMA_QUADROS:'')}
 return box}
function mostrarPool(pg){const pool=$('#pgpool');if(!pool)return;pool.querySelectorAll('.pgbox').forEach(b=>{const on=b.dataset.pg===pg;b.style.display=on?'':'none';const f=b.firstChild;if(on)f.id='ppcp';else if(f.id==='ppcp')f.removeAttribute('id')});pool.style.display=pg?'':'none'}
/* V283: abas que rodam no Python (Produção) guardam os dados lá — o Atualizar também zera do lado do Python */
const ZERAR_PY={pg4:['imp','_imp_zerar_tudo'],pg23:['csc','_csc_zerar_tudo']};
function zerarPy(pg){const z=ZERAR_PY[pg];if(!z||!PY_LOCAL)return Promise.resolve();return fetch('/api/prod/chamar',{method:'POST',headers:{'Content-Type':'application/json','X-PPCPM':'1'},body:JSON.stringify({aba:z[0],metodo:z[1],args:[],valores:{},desde:0,msg:0})}).catch(()=>{})}
/* V307 (app da rede): antes de apagar (Atualizar) ou fechar o sistema, confere se alguma tela ainda está processando */
const OCUP={pg:{},t:0};
function ocupadosPy(){if(!PY_LOCAL)return Promise.resolve({});return fetch('/api/pc/ocupados',{cache:'no-store',headers:{'X-PPCPM':'1'}}).then(r=>r.json()).then(j=>{OCUP.pg=(j&&j.pg)||{};OCUP.t=Date.now();return OCUP.pg}).catch(()=>({}))}
setInterval(()=>{if(PY_LOCAL&&!document.hidden)ocupadosPy()},5000);
window.addEventListener('beforeunload',e=>{if(!window.__semPerguntaSair&&Object.keys(OCUP.pg||{}).length){e.preventDefault();e.returnValue='Ainda tem trabalho sendo processado. Sair mesmo assim?';return e.returnValue}});
function zerarTela(pg){const b=$('#pgpool')&&$('#pgpool').querySelector(`.pgbox[data-pg="${pg}"]`);if(b)b.remove()}
/* V167: VERIFICAÇÃO DA INSTALAÇÃO — no sistema instalado no PC, confere se falta algo (bibliotecas, arquivos, atalho,
   conexões) e oferece para instalar. Abre sozinho quando falta algo; depois fica no rodapé ("Instalação"). */
const INST={r:null,pedido:false,carregando:false,el:null,poll:null,tudo:false};
function instChip(){if(!PY_LOCAL)return'';const r=INST.r;if(!r)return INST.carregando?`<button type="button" class="instb" data-inst="abrir" title="Conferindo a instalação deste PC">Instalação: conferindo…</button>`:'';
 return r.faltam?`<button type="button" class="instb warn" data-inst="abrir" title="Ver o que falta na instalação deste PC">⚠ Instalação: ${r.faltam} ${r.faltam===1?'item faltando':'itens faltando'}</button>`:`<button type="button" class="instb ok" data-inst="abrir" title="Ver a verificação da instalação deste PC">✔ Instalação completa</button>`}
function instAgendar(){if(!PY_LOCAL||INST.pedido||!USER)return;INST.pedido=true;setTimeout(()=>instChecar(true),2500)}
async function instChecar(auto){INST.carregando=true;instRodape();try{const r=await fetch('/api/pc/instalacao',{cache:'no-store',headers:{'X-PPCPM':'1'}});if(!r.ok)throw new Error('HTTP '+r.status);INST.r=await r.json()}catch(e){console.warn('[instalação]',e);INST.carregando=false;instRodape();return}
 INST.carregando=false;instRodape();if(INST.el){instDesenhar();return}
 let adiado=0;try{adiado=+localStorage.getItem('ppcpm:inst:adiar')||0}catch(_){}
 if(auto&&INST.r.faltam&&Date.now()>adiado)instAbrir()}
function instRodape(){const st=document.querySelector('#vst .st');if(!st)return;const v=st.querySelector('.instb');const h=instChip();if(v)v.outerHTML=h||'';else if(h)st.insertAdjacentHTML('beforeend',h)}
const INST_BOTAO={bibliotecas:'Instalar bibliotecas',arquivos:'Baixar arquivos que faltam',atalho:'Criar atalho',instalar_pc:'Instalar no PC'};
function instAbrir(){if(INST.el){return}const f=document.createElement('div');f.className='inst-fundo';f.innerHTML=`<div class="inst" role="dialog" aria-modal="true" aria-labelledby="instT"><div class="inst-t" id="instT"><svg viewBox="0 0 24 24" aria-hidden="true"><path d="M12 3l8 4v5c0 5-3.5 8-8 9-4.5-1-8-4-8-9V7z"/><path d="M9 12l2 2 4-4"/></svg><span>Verificação da instalação</span></div><div class="inst-c"></div></div>`;
 document.body.appendChild(f);INST.el=f;try{window.__arrastavel(f.querySelector('.inst'),f.querySelector('.inst-t'))}catch(_){}
 f.addEventListener('click',instClique);INST.tecla=e=>{if(e.key==='Escape'&&INST.el&&!document.querySelector('[role=alertdialog]')){e.preventDefault();instFechar()}};document.addEventListener('keydown',INST.tecla,true);instDesenhar();if(INST.r&&INST.r.trabalho&&INST.r.trabalho.rodando)instAcompanhar()}
function instFechar(){if(!INST.el)return;document.removeEventListener('keydown',INST.tecla,true);INST.el.remove();INST.el=null;clearInterval(INST.poll);INST.poll=null}
function instDesenhar(){if(!INST.el)return;const c=INST.el.querySelector('.inst-c'),r=INST.r;if(!r){c.innerHTML='<p class="inst-m">Conferindo a instalação deste PC…</p>';return}
 const prob=r.itens.filter(i=>!i.ok&&i.nivel!=='info'),info=r.itens.filter(i=>!i.ok&&i.nivel==='info'),oks=r.itens.filter(i=>i.ok);
 const acoes=[...new Set(r.itens.filter(i=>!i.ok&&i.acao).map(i=>i.acao))];const tr=r.trabalho||{};
 const icon=n=>n==='ok'?'<b class="ic ok">✔</b>':n==='erro'?'<b class="ic er">✖</b>':n==='info'?'<b class="ic in">i</b>':'<b class="ic av">!</b>';
 const linha=i=>`<li class="${i.nivel}">${icon(i.nivel)}<div><b>${esc(i.nome)}</b><small>${esc(i.detalhe||'')}</small></div></li>`;
 const grupos=lista=>{const g={};lista.forEach(i=>{(g[i.grupo]=g[i.grupo]||[]).push(i)});return Object.entries(g).map(([n,it])=>`<h5>${esc(n)}</h5><ul>${it.map(linha).join('')}</ul>`).join('')};
 c.innerHTML=`<p class="inst-m">${r.faltam?`Este PC está com <b>${r.faltam} ${r.faltam===1?'item faltando':'itens faltando'}</b> na instalação do sistema${r.erros?` (${r.erros} ${r.erros===1?'importante':'importantes'})`:''}. Veja abaixo e clique para instalar o que falta.`:'<b>Está tudo instalado neste PC.</b> O sistema está pronto para usar.'}</p>
 <div class="inst-l">${prob.length?grupos(prob):''}${info.length?grupos(info):''}${INST.tudo||!prob.length?`<div class="inst-ok">${grupos(oks)}</div>`:`<button type="button" class="inst-lk" data-inst="tudo">Mostrar também o que está certo (${oks.length})</button>`}</div>
 ${tr.acao&&(tr.rodando||tr.msg)?`<div class="inst-p ${tr.rodando?'':tr.ok?'ok':'er'}"><b>${tr.rodando?'⏳ '+(tr.acao==='arquivos'?'Baixando os arquivos do sistema…':'Instalando as bibliotecas…'):(tr.ok?'✔ ':'✖ ')+esc(tr.msg)}</b><pre>${(tr.log||[]).slice(-12).map(l=>/success|instalad|conclu/i.test(l)?`<span class="ok">${esc(l)}</span>`:/error|erro|falh/i.test(l)?`<span class="er">${esc(l)}</span>`:esc(l)).join('\n')}</pre></div>`:''}
 <div class="inst-q">verificado ${esc(r.quando||'')}</div><div class="inst-b">${acoes.map(a=>`<button type="button" class="inst-ok-b" data-inst="acao" data-a="${a}"${tr.rodando?' disabled':''}>${INST_BOTAO[a]||a}</button>`).join('')}<span class="inst-sp"></span><button type="button" class="inst-no" data-inst="checar"${tr.rodando?' disabled':''}><svg viewBox="0 0 24 24"><path d="M21 12a9 9 0 1 1-2.64-6.36"/><path d="M21 3v6h-6"/></svg>Verificar de novo</button>${r.faltam?'<button type="button" class="inst-no" data-inst="depois">Lembrar depois</button>':''}<button type="button" class="inst-no" data-inst="fechar">Fechar</button></div>`;
 const pre=c.querySelector('pre');if(pre)pre.scrollTop=pre.scrollHeight}
async function instClique(e){const b=e.target.closest('[data-inst]');if(!b||!INST.el.contains(b))return;const a=b.dataset.inst;
 if(a==='fechar')return instFechar();
 if(a==='depois'){try{localStorage.setItem('ppcpm:inst:adiar',String(Date.now()+8*3600e3))}catch(_){}toast('Aviso da instalação adiado por 8 horas — fica no rodapé (Instalação)');return instFechar()}
 if(a==='tudo'){INST.tudo=true;return instDesenhar()}
 if(a==='checar'){INST.r=null;instDesenhar();return instChecar(false)}
 if(a==='acao'){const ac=b.dataset.a;
  if(ac==='arquivos'&&window.__pergunta&&!await __pergunta('Vou baixar de novo os arquivos do sistema (do GitHub) e repor os que faltam. Depois o sistema reinicia sozinho.',{titulo:'Baixar arquivos que faltam',icone:'refresh',sim:'Baixar e reiniciar',nao:'Cancelar'}))return;
  b.disabled=true;let j={};try{j=await (await fetch('/api/pc/instalacao_acao?acao='+encodeURIComponent(ac),{cache:'no-store',headers:{'X-PPCPM':'1'}})).json()}catch(err){j={ok:false,msg:String(err)}}
  if(j.andamento){INST.r.trabalho={rodando:true,acao:ac,log:[],msg:''};instDesenhar();return instAcompanhar()}
  if(j.msg)(window.__avisa?__avisa(j.msg):alert(j.msg));INST.r=null;instDesenhar();instChecar(false)}}
function instAcompanhar(){clearInterval(INST.poll);INST.poll=setInterval(async()=>{let t;try{t=await (await fetch('/api/pc/instalacao_estado',{cache:'no-store',headers:{'X-PPCPM':'1'}})).json()}catch(_){return}
 if(INST.r)INST.r.trabalho=t;instDesenhar();if(!t.rodando){clearInterval(INST.poll);INST.poll=null;if(t.acao!=='arquivos'||!t.ok)instChecar(false)}},1000)}
document.addEventListener('click',e=>{const b=e.target.closest&&e.target.closest('#vst [data-inst=abrir]');if(b){instAbrir();if(!INST.r&&!INST.carregando)instChecar(false)}});
(function(){const st=document.createElement('style');st.textContent=`
#vst .st{display:flex;align-items:center;gap:12px;flex-wrap:wrap}
.instb{border:1px solid #c5cfdd;background:#fff;color:#1c2a38;border-radius:999px;padding:2px 11px;font:600 12px 'Segoe UI',Arial,sans-serif;cursor:pointer}
.instb.warn{background:#fff4e0;border-color:#f59e0b;color:#92400e}.instb.ok{color:#15803d;border-color:#9fd8b2;background:#f0fbf4}.instb:hover{filter:brightness(.96)}
.inst-fundo{position:fixed;inset:0;z-index:2147482500;background:rgba(20,30,50,.45);display:flex;align-items:center;justify-content:center;padding:16px}
.inst{width:min(760px,96vw);max-height:90vh;display:flex;flex-direction:column;background:#fff;color:#000;border:1.5px solid #000;border-top:6px solid #0b3d91;border-radius:10px;box-shadow:0 12px 32px rgba(0,0,0,.18);font-family:'Segoe UI',Roboto,Arial,sans-serif}
.inst-t{display:flex;align-items:center;gap:8px;padding:18px 22px 6px;font-size:18px;font-weight:600;cursor:move;user-select:none}.inst-t svg{width:21px;height:21px;fill:none;stroke:#0b3d91;stroke-width:2;stroke-linecap:round;stroke-linejoin:round}
.inst-c{display:flex;flex-direction:column;min-height:0;padding:0 22px 18px}
.inst-m{margin:4px 0 12px;font-size:14px;line-height:1.55}
.inst-l{overflow:auto;min-height:0;flex:1;border:1px solid #e3e8ef;border-radius:8px;padding:4px 12px 10px;max-height:46vh}
.inst-l h5{margin:12px 0 6px;font-size:12px;text-transform:uppercase;letter-spacing:.5px;color:#5a6b7c}
.inst-l ul{list-style:none;margin:0;padding:0;display:flex;flex-direction:column;gap:6px}
.inst-l li{display:flex;gap:10px;align-items:flex-start;padding:7px 9px;border-radius:7px;background:#f6f8fb}
.inst-l li.erro{background:#fdecec}.inst-l li.aviso{background:#fff6e6}.inst-l li.ok{background:#f3faf5}
.inst-l li b{font-size:13.5px}.inst-l li small{display:block;font-size:12.5px;color:#4b5563;margin-top:2px;line-height:1.4}
.inst-l .ic{flex:none;width:20px;height:20px;border-radius:50%;display:grid;place-items:center;font-size:11px;color:#fff;margin-top:1px}
.ic.ok{background:#16a34a}.ic.er{background:#dc2626}.ic.av{background:#f59e0b}.ic.in{background:#64748b;font-style:italic}
.inst-lk{margin:10px 0 2px;border:0;background:none;color:#0b3d91;font:600 13px 'Segoe UI',Arial,sans-serif;cursor:pointer;text-decoration:underline;padding:0}
.inst-p{margin-top:12px;border:1px solid #c5cfdd;border-radius:8px;padding:10px 12px;background:#f6f8fb;font-size:13.5px}.inst-p.ok{border-color:#16a34a;background:#f0fbf4}.inst-p.er{border-color:#dc2626;background:#fdf2f2}
.inst-p pre{margin:8px 0 0;max-height:150px;overflow:auto;background:#0f172a;color:#d1e4ff;border-radius:6px;padding:8px 10px;font:12px Consolas,monospace;white-space:pre-wrap}
.inst-b{display:flex;align-items:center;gap:10px;flex-wrap:wrap;margin-top:8px}
.inst-b button{font:600 14px 'Segoe UI',Arial,sans-serif;padding:9px 16px;border-radius:6px;cursor:pointer}
.inst-ok-b{background:#0b3d91;border:1px solid #0b3d91;color:#fff}.inst-ok-b:hover{background:#082e6e}.inst-b button:disabled{opacity:.45;cursor:not-allowed}
.inst-no{background:#fff;border:1px solid #c5cfdd;color:#000}.inst-no:hover{background:#f1f4f8}
.inst-q{margin-top:8px;font-size:12px;color:#5a6b7c;text-align:right}.inst-sp{flex:1}
/* V203 — Verificação da instalação no modelo novo (linhas com faixa verde à esquerda, botões cinza) */
.inst{border:1px solid #1f2937!important;border-top:4px solid #0b3d91!important;border-radius:6px!important}
.inst-t{font-size:17px!important;padding:16px 20px 4px!important}
.inst-c{padding:0 20px 16px!important}
.inst-m{font-size:13.5px!important;margin:2px 0 10px!important}
.inst-l{border:1px solid #d6dee7!important;border-radius:4px!important;padding:2px 10px 10px!important;background:#fff;scrollbar-width:thin;scrollbar-color:#c3c9d2 transparent}
.inst-l h5{margin:10px 0 6px!important;font-size:11px!important;font-weight:700;color:#374151!important;letter-spacing:.06em!important}
.inst-l ul{gap:5px!important}
.inst-l li{background:#f6f7f9!important;border:1px solid #e1e5ea;border-left:3px solid #9aa3b5;border-radius:3px!important;padding:7px 10px!important;align-items:center!important}
.inst-l li.ok{border-left-color:#1e8e3e}.inst-l li.erro{border-left-color:#dc2626;background:#fdf6f6!important}.inst-l li.aviso{border-left-color:#f59e0b;background:#fffaf0!important}.inst-l li.info{border-left-color:#64748b}
.inst-l li b{font-size:13px!important;font-weight:700}.inst-l li small{font-size:12px!important;color:#4b5563!important}
.inst-l .ic{margin-top:0!important}.ic.ok{background:#1e8e3e!important}
.inst-lk{color:#374151!important}
.inst-p{border-radius:4px!important;border:1px solid #d6dee7!important;border-left:3px solid #5f6b7a!important;background:#f6f7f9!important;font-size:13px!important}
.inst-p.ok{border-color:#cfe8d6!important;border-left-color:#1e8e3e!important;background:#f3faf5!important}.inst-p.ok>b{color:#1e6b34}
.inst-p.er{border-color:#f3c7c3!important;border-left-color:#dc2626!important;background:#fdf6f6!important}
.inst-p pre{background:#2b2f36!important;color:#e5e7eb!important;border-radius:4px!important;scrollbar-width:thin}
.inst-p pre .ok{color:#4ade80}.inst-p pre .er{color:#f87171}
.inst-q{font-size:11.5px!important;color:#6b7280!important}
.inst-b button{font:700 13px 'Segoe UI',Arial,sans-serif!important;padding:8px 14px!important;border-radius:4px!important;display:inline-flex;align-items:center;gap:7px}
.inst-ok-b,.inst-b button[data-inst=checar]{background:#5f6b7a!important;border:1px solid #5f6b7a!important;color:#fff!important}
.inst-ok-b:hover,.inst-b button[data-inst=checar]:hover:not(:disabled){background:#4c5664!important;border-color:#4c5664!important}
.inst-no{background:#fff!important;border:1px solid #c5cbd6!important;color:#111827!important}.inst-no:hover{background:#f3f5f8!important}
.inst-b svg{width:15px;height:15px;fill:none;stroke:currentColor;stroke-width:2.2;stroke-linecap:round;stroke-linejoin:round}
`;document.head.appendChild(st)})();
function zerarTodas(){const pool=$('#pgpool');if(pool)pool.innerHTML=''}

function render(){if(cur==='cap'||cur==='kpi'||cur==='rel')cur='home';if(cur==='prod')cur='pg3';if(cur==='val'||cur==='pg8')cur='pg1';if(cur==='rot')cur='pg10';if(cur==='exp')cur='pg12';if(cur==='fab'||cur==='plan')cur='pg22';{const f=$('#ppcp');if(/^pg/.test(cur)&&f&&f.dataset.pg===cur&&$('#vtop .prh'))return}if(cur==='usr'&&!(USER&&USER.adm))cur='home';const nb=$('nav .n[data-v=usr]');if(nb){const q=USER&&USER.adm?pend().length:0;nb.innerHTML=ico('usr')+'<span>Usuários</span>'+(q?`<span class="nb" title="Cadastros aguardando aprovação">${q}</span>`:'')}
 const isP=/^pg/.test(cur);const V=isP?prodV:{home,ops:opsV,plan:planV,cfg:cfgV,usr:usrV}[cur];const nm=isP?'':NAV.find(n=>n[0]===cur)[1];
 const _sc={};['pkL','pkO'].forEach(id=>{const e=document.getElementById(id);if(e)_sc[id]=e.scrollTop}); $('#vtop').innerHTML=V?V():`<h2>${nm}</h2><div class="pn empty"><b>${ico('cone')}</b>Este módulo chega em uma versão futura.<br>Diga o que ele precisa fazer e montamos o próximo.</div>`;['pkL','pkO'].forEach(id=>{const e=document.getElementById(id);if(e&&_sc[id])e.scrollTop=_sc[id]});if(cur==='home')pkFiltrar();
 $('#vst').innerHTML=(`<div class="st"><span><i style="${NET==='ok'?'':NET==='slow'?'background:#e0a21a':'background:#ef4444'}"></i>${NETTXT[NET]} · dados salvos no servidor · ${VERSAO}</span>${instChip()}</div>`);instAgendar();{const u=$('#upd');if(u)u.innerHTML=`<span><i class="dt">•</i> Última atualização: <b>${hm(DB.meta().atualizado_em)}</b></span>`}if(/^pg/.test(cur)){telaViva(cur);mostrarPool(cur)}else mostrarPool('');if(cur==='ops')lst();if(cur==='home')initPk();applyI18n($('#app'));markUI();if(cur==='home'&&INTRO){INTRO=false;coverIntro();runIntro()}}
const filt=()=>`<div class="tb"><select id="xp" aria-label="Processo"><option value="">Todos os processos</option>${[['Corte','OF - Obra'],['Solda','N° Lote']].map(p=>`<option value="${p[0]}" ${F.p===p[0]?'selected':''}>${p[1]}</option>`).join('')}</select><select id="xs" aria-label="Status"><option value="">Status</option>${[['Em aberto','PCT - Impresso'],['Em produção','PCT - Não Impresso'],['Concluída','Concluído'],['Dobra','Sub - trecho']].map(p=>`<option value="${p[0]}" ${F.s===p[0]?'selected':''}>${p[1]}</option>`).join('')}</select>`;
$('#view').addEventListener('change',e=>{if(e.target.id==='anim'&&USER&&USER.adm){ANIM=e.target.checked;savePrefs();toast(ANIM?'Animação de abertura ligada':'Animação de abertura desligada')}if(e.target.id==='xp'){F.p=e.target.value;render();savePrefs()}if(e.target.id==='xs'){F.s=e.target.value;render();savePrefs()}});
$('#view').addEventListener('input',e=>{if(e.target.id==='xq'){F.q=e.target.value;lst();clearTimeout(window._pq);window._pq=setTimeout(savePrefs,500)}});
$('#view').addEventListener('click',e=>{const z=e.target.closest('[data-pgreset]');if(z){const pg=z.dataset.pgreset;ocupadosPy().then(oc=>{const p=PROG.find(x=>x[0]===pg),nome=p?p[1]:'Esta tela';return window.__pergunta(oc[pg]?nome+' ainda está processando.\n\nSe apagar agora, o trabalho é interrompido pela metade. Apagar mesmo assim?':'Apagar todos os dados desta tela (arquivos carregados e resultados) para começar outro projeto?',{titulo:oc[pg]?'Ainda processando':'SISTEMA PPCPM - ATUALIZAR',icone:oc[pg]?'alerta':'refresh',sim:oc[pg]?'Apagar mesmo assim':'Sim, atualizar',nao:'Cancelar'})}).then(ok=>{if(!ok)return;zerarPy(pg).finally(()=>{zerarTela(pg);telaViva(pg);mostrarPool(pg);avisoInfo('Tela zerada — pode começar outro projeto.')})});return}const r=e.target.closest('[data-id]');if(r)return openOP(r.dataset.id);const a=e.target.closest('[data-a]');if(!a)return;const k=a.dataset.a;
 if(k==='new')openOP();if(k==='pm'||k==='nm'){CM.setMonth(CM.getMonth()+(k==='nm'?1:-1));render();savePrefs()}if(k==='exp')exportar();if(k==='seedb')semear();if(['rec','blq','apr','adm'].includes(k))usrAcao(k,a.dataset.u);if(k==='intro'){INTRO=true;go('home')}});
const L=()=>ops.filter(o=>(!F.p||o.proc===F.p)&&(!F.s||(F.s==='Dobra'?o.proc==='Dobra':stat(o)===F.s)));
const trs=(a,late)=>a.length?a.sort((x,y)=>x.prazo<y.prazo?-1:1).map(o=>`<tr data-id="${o.id}"><td>${o.id}</td><td>${esc(o.produto)}</td><td>${nf(o.qtde)}</td><td>${o.proc}</td><td>${fd(o.prazo)}</td><td>${late?Math.max(0,Math.round((new Date(today())-new Date(o.prazo))/864e5))+' d':nf(o.feito)}</td><td>${bd(o)}</td></tr>`).join(''):`<tr><td colspan="7" style="text-align:center;color:var(--mu)">Nenhuma OP nesta lista.</td></tr>`;
const tbl=(a,h,late)=>`<div class="tw"><table><tr><th>OP</th><th>Produto</th><th>Qtde</th><th>Processo</th><th>Prazo</th><th>${h}</th><th>Status</th></tr>${trs(a,late)}</table></div>`;


/* PACOTES / OBRAS — cada OP é uma obra; o pacote vem do campo pacote da OP (se existir) ou do pacote atual */
const pkOf=o=>String(o.pacote||PACOTE_ATUAL);
function pkList(){const m={};ops.forEach(o=>{const k=pkOf(o);(m[k]=m[k]||{k,n:0,c:0}).n++;if(o.st==='Concluída')m[k].c++});return Object.values(m).sort((a,b)=>(+b.k||0)-(+a.k||0)).map(x=>({...x,p:Math.round(x.c/x.n*100)}))}
const obSt=o=>{const s=stat(o);return s==='Concluída'?['Impressa','c-imp','#1d8a4a',3]:s==='Em produção'?['Em produção','c-pro','#0b5cad',2]:s==='Atrasada'?['Atrasada','c-atr','#d92d2d',2]:['Pendente','c-pen','#d48a1a',1]};
function pkHTML(){const L=pkList();if(!L.length)return'<div class="pvz">Nenhum pacote ainda.</div>';const mx=Math.max(...L.map(x=>x.n),1);
 return L.map(p=>`<button class="prw ppac" data-pac="${esc(p.k)}"><span><b>Pacote ${esc(p.k)}</b></span><span class="pmini"><span class="ptr"><i style="width:${p.n/mx*100}%;background:#7a8fa6"></i></span>${p.n}</span><span class="ptr"><i style="width:${p.p}%;background:${p.p===100?'#1d8a4a':'#0b5cad'}"></i></span><span class="ppct">${p.p}%</span></button>`).join('')}
function obHTML(){if(!ops.length)return'<div class="pvz">Nenhuma obra nesta lista.</div>';
 return ops.slice().sort((a,b)=>((+pkOf(b)||0)-(+pkOf(a)||0))||(a.id<b.id?-1:1)).map(o=>{const t=obSt(o);return`<button class="prw pobr" data-obra="${esc(o.id)}" data-pac="${esc(pkOf(o))}"><span class="pcode">${esc(o.id)}</span><span class="psub">${esc(o.sub_trecho||o.subtrecho||'—')}</span><span>Pacote ${esc(pkOf(o))}</span><span class="pchip ${t[1]}">${t[0]}</span></button>`}).join('')}
function initPk(){const V=$('#view'),listP=$('#listP',V),listO=$('#listO',V),info=$('#pinfo',V);if(!listP||!listO)return;
 const reduce=matchMedia('(prefers-reduced-motion: reduce)').matches,TXT0='Clique em uma obra: as duas listas rolam até ela e o pacote dela fica marcado.',boxP=$('#boxP',V),boxO=$('#boxO',V),bars=new Map(),anims=new WeakMap();
 function setup(box){const list=box.querySelector('.plist'),track=box.querySelector('.ptrack'),thumb=box.querySelector('.pthumb');
  function sync(){const H=track.clientHeight,ratio=list.scrollHeight?list.clientHeight/list.scrollHeight:1;track.style.display=ratio>=1?'none':'';const th=Math.max(28,H*ratio);thumb.style.height=th+'px';const max=list.scrollHeight-list.clientHeight;thumb.style.top=(max>0?list.scrollTop/max*(H-th):0)+'px'}
  list.addEventListener('scroll',sync);if(window.ResizeObserver)new ResizeObserver(sync).observe(list);
  let drag=null;thumb.addEventListener('pointerdown',e=>{e.preventDefault();drag={y:e.clientY,top:list.scrollTop};thumb.setPointerCapture(e.pointerId);box.classList.add('moving');thumb.style.cursor='grabbing'});
  thumb.addEventListener('pointermove',e=>{if(!drag)return;const H=track.clientHeight-thumb.offsetHeight,max=list.scrollHeight-list.clientHeight;list.scrollTop=drag.top+(e.clientY-drag.y)/H*max});
  thumb.addEventListener('pointerup',()=>{drag=null;box.classList.remove('moving');thumb.style.cursor=''});
  track.addEventListener('click',e=>{if(e.target!==track)return;const r=track.getBoundingClientRect();animateTo(box,(e.clientY-r.top)/r.height*(list.scrollHeight-list.clientHeight))});
  sync();bars.set(box,{list,track,sync})}
 function animateTo(box,target){const {list}=bars.get(box);target=Math.max(0,Math.min(target,list.scrollHeight-list.clientHeight));if(reduce){list.scrollTop=target;return}
  cancelAnimationFrame(anims.get(box));const from=list.scrollTop,d=target-from,dur=Math.min(900,350+Math.abs(d)*.6),t0=performance.now();box.classList.add('moving');const ease=t=>t<.5?4*t*t*t:1-Math.pow(-2*t+2,3)/2;
  (function step(now){const t=Math.min(1,(now-t0)/dur);list.scrollTop=from+d*ease(t);if(t<1)anims.set(box,requestAnimationFrame(step));else setTimeout(()=>box.classList.remove('moving'),350)})(t0)}
 function centerOn(box,el){const {list}=bars.get(box),h=list.querySelector('.pth');const head=h?h.offsetHeight:0;animateTo(box,el.offsetTop-head-(list.clientHeight-head)/2+el.offsetHeight/2)}
 function markOn(box,els){const {list,track}=bars.get(box);track.querySelectorAll('.pmark').forEach(m=>m.remove());els.forEach(el=>{const m=document.createElement('span');m.className='pmark ping';m.style.top=(el.offsetTop/list.scrollHeight*track.clientHeight)+'px';track.appendChild(m)})}
 const flash=el=>{el.classList.remove('flash');void el.offsetWidth;el.classList.add('flash')},clearSel=()=>V.querySelectorAll('.prw.sel,.prw.group').forEach(r=>r.classList.remove('sel','group'));
 [boxP,boxO].forEach(setup);
 const pEls=k=>listP.querySelector(`[data-pac="${CSS.escape(k)}"]`),PL=pkList();
 function pickObra(el){const o=ops.find(x=>x.id===el.dataset.obra);if(!o)return;clearSel();el.classList.add('sel');flash(el);const pe=pEls(el.dataset.pac);if(pe){pe.classList.add('sel');flash(pe);centerOn(boxP,pe);markOn(boxP,[pe])}centerOn(boxO,el);markOn(boxO,[el]);const t=obSt(o);info.innerHTML=`<span>Obra <b>${esc(o.id)}</b> · Pacote <b>${esc(pkOf(o))}</b> · <span class="pchip ${t[1]}">${t[0]}</span></span>`}
 function pickPac(el){const k=el.dataset.pac;clearSel();el.classList.add('sel');flash(el);centerOn(boxP,el);markOn(boxP,[el]);const rows=[...listO.querySelectorAll(`.pobr[data-pac="${CSS.escape(k)}"]`)],p=PL.find(x=>x.k===k)||{n:0,p:0};
  if(rows.length){rows.forEach(r=>r.classList.add('group'));centerOn(boxO,rows[0]);markOn(boxO,rows);rows.forEach(flash)}else markOn(boxO,[]);
  info.innerHTML=`<span>Pacote <b>${esc(k)}</b> · ${p.n} ${p.n===1?'obra':'obras'} · ${p.p}% impresso${rows.length?` · ${rows.length} ${rows.length===1?'obra':'obras'} nesta lista`:' · nenhuma obra dele nesta lista'}</span>`}
 listP.addEventListener('click',e=>{const b=e.target.closest('.ppac');if(b)pickPac(b)});listO.addEventListener('click',e=>{const b=e.target.closest('.pobr');if(b)pickObra(b)});
 info.textContent=TXT0}
/* INÍCIO — V152: ligada à PLANILHA DE CONTROLE DE PACOTES ENTREGUES (aba LIBERAÇÃO DE PCTS, no drive do PPCPM).
   O sistema instalado (Python) lê a planilha a cada minuto e manda para o servidor; todos os usuários veem os mesmos pacotes.
   A marcação "impresso" de cada obra fica no servidor (vale para todos). */
const PY_LOCAL=/^(127\.0\.0\.1|localhost)$/.test(location.hostname);
/* V357: Ponte Focco pelo PC (opção 1 aprovada pelo TI em 07/12/2026) — no PPCPM instalado de um administrador que tem o
   pro-consulta neste PC, a cada 15 s confere os pedidos pendentes do Sincronizar (Análise DBF x Focco), puxa o relatório do
   Focco pelo pro-consulta (acesso da própria pessoa, nada de senha no sistema) e entrega no banco (rpc focco_entregar). */
(function(){const PF={on:null,ocup:false,chk:0};
 const pf=async(acao,q)=>{const r=await fetch('/api/pc/'+acao+(q?'?'+q:''),{cache:'no-store',headers:{'X-PPCPM':'1'}});if(!r.ok)throw new Error('HTTP '+r.status);return r.json()};
 async function tique(){if(!PY_LOCAL||!USER||!USER.adm||PF.ocup||typeof SB==='undefined'||!SB)return;PF.ocup=true;try{
  if(PF.on===null||(PF.on===false&&Date.now()-PF.chk>300000)){PF.chk=Date.now();const e=await pf('focco_ponte');PF.on=!!e.ok;window.__PONTE_FOCCO=e;if(e.ok)console.info('[ponte focco] ligada ·',e.fonte)}
  if(!PF.on)return;
  const r=await SB.from('focco_relatorios').select('id,obra,sub_trecho').eq('status','pendente').order('pedido_em').limit(5);
  if(r.error||!r.data||!r.data.length)return;
  for(const o of r.data){const sit=o.obra==='PCT',lib=o.obra==='LIB';/* V389: obra 'PCT' = Relatório Situação das Ordens (Apontamento) do pacote sub_trecho (Gerenciamento de roteiro - ERP); V399: 'LIB' = Relatório de Ordens Liberadas x Demandas do pacote (Gerar relatórios das ordens) */
   const x=await pf('focco_puxar',sit?'tipo=situacao&pacote='+encodeURIComponent(o.sub_trecho):lib?'tipo=liberadas&pacote='+encodeURIComponent(o.sub_trecho):'obra='+encodeURIComponent(o.obra)+'&sub='+encodeURIComponent(o.sub_trecho));
   if(!x.ok&&/pro-consulta|não achei|não respondeu/i.test(String(x.msg||''))){PF.on=false;PF.chk=Date.now();console.warn('[ponte focco] desligada:',x.msg);return}
   const st=x.ok?(x.n?'pronto':'vazio'):'erro';
   const cf=x.conferencia;/* V398: conferência com o Focco vai junto na mensagem */
   const arg={p_id:o.id,p_status:st,p_linhas:x.ok&&x.n?x.linhas:null,p_msg:x.ok?('Ponte PC · '+x.n+' linhas em '+x.segundos+' s'+(sit&&cf?' · conferido '+cf.operacoes+'/'+cf.operacoes_focco+' operações, '+cf.ordens+'/'+cf.ordens_focco+' ordens':'')+(lib&&cf?' · conferido '+cf.linhas+'/'+cf.linhas_focco+' linhas, '+cf.ordens+'/'+cf.ordens_focco+' ordens':'')):String(x.msg||'erro')};if(x.obra_nome&&!sit&&!lib)arg.p_obra_nome=x.obra_nome;/* V362: guarda o nome da obra (pasta OF <obra> - <nome>) */
   const e=await SB.rpc('focco_entregar',arg);
   if(e.error)console.warn('[ponte focco]',e.error.message)}
 }catch(e){console.warn('[ponte focco]',e)}finally{PF.ocup=false}}
 window.__ponteTique=()=>{setTimeout(tique,300)};/* V389: quem pede o relatório no próprio PC da ponte não espera os 15 s */
 setTimeout(tique,5000);setInterval(tique,15000)})();
/* V185: configurações compartilhadas por todos os usuários e PCs (ex.: pastas raiz do Agrupador) — guardadas no servidor */
window.__ppcpmCfg={async ler(chave){if(!SB)return null;const {data,error}=await SB.from('config_compartilhada').select('valor').eq('chave',chave).maybeSingle();if(error)throw error;return data?data.valor:null},
 async gravar(chave,valor){if(!SB)throw new Error('Sem conexão com o servidor.');const {error}=await SB.from('config_compartilhada').upsert({chave,valor,em:new Date().toISOString()},{onConflict:'chave'});if(error)throw error;DB.log&&DB.log('config_compartilhada',null,'gravar',{chave});return true}};
const PK={base:[],altRaw:[],busca:'',soValidar:false,soValidadas:false,soRevisao:false,rev:{},obs:{},nota:{},linhas:[],marcas:{},meta:null,sincLido:null,lote:null,caminho:'',erro:'',carregando:false,ok:false,timer:null,scroll:{},lidoEm:null};
try{PK.lote=localStorage.getItem('ppcpm:home:lote')}catch(e){}
const pkNum=v=>v==null||v===''?'—':Number(v).toLocaleString('pt-BR',{minimumFractionDigits:3,maximumFractionDigits:3});
const pkKey=(l,o)=>l+'|'+o;
function pkLotes(){const m={};PK.linhas.forEach(r=>{m[r.lote]=1});return Object.keys(m).sort((a,b)=>{const na=/^\d+$/.test(a)?+a:-1,nb=/^\d+$/.test(b)?+b:-1;return nb-na})}
function pkLoteAtual(){const ls=pkLotes();if(PK.lote==='TODOS'&&ls.length)return 'TODOS';if(PK.lote&&ls.includes(PK.lote))return PK.lote;return ls.find(l=>l!=='9999'&&/^\d+$/.test(l))||ls[0]||null}
async function pkTudo(tab,cols,ordem){let out=[],de=0;for(;;){let q=SB.from(tab).select(cols).range(de,de+999);if(ordem)q=q.order(ordem[0],{ascending:true}).order(ordem[1],{ascending:true});const {data,error}=await q;if(error)throw error;out=out.concat(data||[]);if(!data||data.length<1000)break;de+=1000}return out}
async function pkCarregar(){if(!SB)return false;let mudou=false;
 const {data:m}=await SB.from('pacotes_meta').select('*').eq('id',1).maybeSingle();PK.meta=m||null;
 if(!PK.ok||((m&&m.sinc)||null)!==PK.sincLido){PK.base=await pkTudo('pacotes_obras','lote,of_trecho,ano_semana,peso_lic,kg_prep,kg_nprep,data_inicio,status,linha',['linha','of_trecho']);PK.sincLido=(m&&m.sinc)||null;mudou=true}
 let al=PK.altRaw;try{al=await pkTudo('pacotes_alteracoes','lote_de,of_trecho,lote_para')}catch(e){console.warn('[alteração de lote]',e)}
 if(mudou||JSON.stringify(al)!==JSON.stringify(PK.altRaw)){PK.altRaw=al;PK.linhas=pkAplicarAlt();mudou=true}
 const mk=await pkTudo('pacotes_impressao','lote,of_trecho,impresso,revisao,revisao_obs,observacao');const novo={},rv={},ob={},nt={};mk.forEach(x=>{const k=pkKey(x.lote,x.of_trecho);if(x.impresso)novo[k]=1;if(x.revisao){rv[k]=1;if(x.revisao_obs)ob[k]=x.revisao_obs}if(x.observacao)nt[k]=x.observacao});
 if(JSON.stringify(nt)!==JSON.stringify(PK.nota)){PK.nota=nt;pkNotasNaTela()}
 if(JSON.stringify(novo)!==JSON.stringify(PK.marcas)||JSON.stringify(rv)!==JSON.stringify(PK.rev)||JSON.stringify(ob)!==JSON.stringify(PK.obs)){PK.marcas=novo;PK.rev=rv;PK.obs=ob;mudou=true}
 PK.ok=true;PK.lidoEm=new Date();return mudou}
/* sistema instalado: lê a planilha do drive e manda para o servidor quando ela mudou */
async function pkSincPlanilha(){if(!PY_LOCAL||!SB)return false;let j;
 try{const r=await fetch('/api/pc/pacotes?linhas=1&desde='+encodeURIComponent((PK.meta&&PK.meta.modificado)||''),{cache:'no-store',headers:{'X-PPCPM':'1'}});if(!r.ok)return false;j=await r.json()}catch(e){return false}
 PK.caminho=j.caminho||'';PK.erro=j.erro||'';if(!j.linhas)return false;
 const sinc=j.modificado+'@'+Date.now(),m={};j.linhas.forEach(r=>{m[pkKey(r.lote,r.of_trecho)]={...r,sinc,atualizado_em:new Date().toISOString()}});const rows=Object.values(m);
 for(let i=0;i<rows.length;i+=500){const {error}=await SB.from('pacotes_obras').upsert(rows.slice(i,i+500),{onConflict:'lote,of_trecho'});if(error){PK.erro='Não consegui enviar os pacotes ao servidor: '+error.message;return false}}
 await SB.from('pacotes_obras').delete().neq('sinc',sinc);
 await SB.from('pacotes_meta').upsert({id:1,arquivo:j.caminho,modificado:j.modificado,sinc,linhas:rows.length,em:new Date().toISOString()});
 return true}
async function pkTick(forcar){if(PK.carregando)return;PK.carregando=true;let mudou=false;
 try{if(!PK.meta&&PY_LOCAL){try{const {data}=await SB.from('pacotes_meta').select('*').eq('id',1).maybeSingle();PK.meta=data||null}catch(e){}}
  const s=await pkSincPlanilha();mudou=(await pkCarregar())||s||forcar}catch(e){console.warn('[pacotes]',e);PK.erro=PK.erro||('Não consegui ler os pacotes: '+(e.message||e))}
 PK.carregando=false;const digitando=document.activeElement&&document.activeElement.classList&&document.activeElement.classList.contains('pknota');if(mudou&&cur==='home'){if(digitando)PK.renderDepois=true;else render()}else if(PK.renderDepois&&!digitando&&cur==='home'){PK.renderDepois=false;render()}if(mudou&&ALT.el){try{pkAltLotes(ALT.el.querySelector('#altLoteBusca')?.value||'');pkAltTabela()}catch(_){}}}
function pkIniciar(){if(PK.timer)return;PK.timer=setInterval(()=>pkTick(),60000);pkTick(true)}
async function pkMarcar(lote,obra,on){const k=pkKey(lote,obra);if(on)PK.marcas[k]=1;else delete PK.marcas[k];pkAtualizarNumeros();
 const {error}=await SB.from('pacotes_impressao').upsert({lote,of_trecho:obra,impresso:!!on,em:new Date().toISOString()},{onConflict:'lote,of_trecho'});
 if(error){if(on)delete PK.marcas[k];else PK.marcas[k]=1;pkAtualizarNumeros();window.__avisa?__avisa('Não consegui salvar a marcação: '+error.message):alert(error.message)}else DB.log&&DB.log('pacotes_impressao',null,on?'marcar_impresso':'desmarcar_impresso',{lote,obra})}
/* V162: Alteração de LOTE — a obra revisada pode ir para outro pacote. Fica guardado no servidor (pacotes_alteracoes) por cima da planilha. */
function pkAplicarAlt(){const alt={};(PK.altRaw||[]).forEach(a=>{alt[pkKey(a.lote_de,a.of_trecho)]=a.lote_para});const ex=new Set(PK.base.map(r=>pkKey(r.lote,r.of_trecho)));
 return PK.base.map(r=>{const p=alt[pkKey(r.lote,r.of_trecho)];return p&&p!==r.lote&&!ex.has(pkKey(p,r.of_trecho))?{...r,lote:p,lote_orig:r.lote}:r})}
const ALT={lote:null,busca:'',soRev:false,sel:new Set(),el:null};
/* V163: a Alteração de LOTE abre numa janela própria (dá para arrastar para a segunda tela). Se o navegador bloquear, abre dentro do sistema. */
function pkAltHtml(janela){return`<div class="pkalt-t"><svg viewBox="0 0 24 24" aria-hidden="true"><path d="M7 7h13l-4-4M17 17H4l4 4"/></svg><b>Alteração de LOTE</b><span>escolha o pacote, marque as obras e mande para o novo lote</span>${janela?'':'<button type="button" class="pkalt-x" data-alt="fechar" title="Fechar (Esc)">✕</button>'}</div><div class="pkalt-c"><aside class="pkalt-l"></aside><section class="pkalt-r"></section></div><div class="pkalt-p"></div>`}
function pkAltLigar(raiz,doc){raiz.addEventListener('click',pkAltClique);raiz.addEventListener('change',pkAltMuda);raiz.addEventListener('input',e=>{if(e.target.id==='altBusca'){ALT.busca=e.target.value;pkAltTabela()}else if(e.target.id==='altLoteBusca'){pkAltLotes(e.target.value)}else if(e.target.id==='altPara')pkAltPe()});
 ALT.tecla=e=>{if(e.key==='Escape'&&ALT.el&&!doc.querySelector('[role=alertdialog]')){e.preventDefault();pkFecharAlt()}};doc.addEventListener('keydown',ALT.tecla,true)}
function pkAbrirAlt(){if(ALT.win&&!ALT.win.closed){ALT.win.focus();return}if(ALT.el){ALT.el.querySelector('#altBusca')?.focus();return}
 const ls=pkLotes();if(!ls.length){window.__avisa?__avisa('Nenhum pacote lido ainda.'):alert('Nenhum pacote lido ainda.');return}
 const l=pkLoteAtual();ALT.lote=l&&l!=='TODOS'?l:ls[0];ALT.busca='';ALT.sel=new Set();ALT.soRev=false;
 const W=Math.min(1500,(screen.availWidth||1500)-40),H=Math.min(900,(screen.availHeight||900)-60);let w=null;
 const feat=`popup=yes,width=${W},height=${H},left=${Math.max(0,((screen.availWidth||W)-W)/2)},top=30`;
 /* no sistema instalado a janela abre em /pc/janela (tem o ícone da Projeart); no site abre em branco com o ícone embutido */
 try{w=window.open(PY_LOCAL?'/pc/janela':'','ppcpm_alteracao_lote',feat)}catch(_){w=null}
 if(w){const montar=()=>{const d=w.document,css=[...document.querySelectorAll('style')].filter(x=>x.textContent.includes('.pkalt{')).map(x=>x.textContent).join('\n');
   if(!PY_LOCAL){d.open();d.write('<!doctype html><html lang="pt-BR"><head><meta charset="utf-8"></head><body></body></html>');d.close();const ic=document.querySelector('link[rel~=icon]');if(ic){const li=d.createElement('link');li.rel='icon';li.href=ic.href;d.head.appendChild(li)}}
   d.title='Alteração de LOTE — SISTEMA PPCPM';const st=d.createElement('style');st.textContent=css+'\nhtml,body{margin:0;height:100%;background:#fff;color-scheme:light}body{overflow:hidden}.pkalt.pkalt-win{width:100vw;height:100vh;border:0;border-top:6px solid #0b3d91;border-radius:0;box-shadow:none}.pkalt-win .pkalt-t{cursor:default}';d.head.appendChild(st);
   janTema(d);d.body.innerHTML='<div class="pkalt pkalt-win"></div>';const raiz=d.querySelector('.pkalt');raiz.innerHTML=pkAltHtml(true);ALT.win=w;ALT.doc=d;ALT.el=raiz;pkAltLigar(raiz,d);
   w.addEventListener('pagehide',()=>{if(ALT.win===w){ALT.win=null;ALT.el=null;ALT.doc=null}});
   clearInterval(ALT.vigia);ALT.vigia=setInterval(()=>{if(!ALT.win||ALT.win.closed){clearInterval(ALT.vigia);if(ALT.win===w||!ALT.win){ALT.win=null;ALT.el=null;ALT.doc=null}}},1000);
   pkAltDesenhar();w.focus()};
  if(!PY_LOCAL){try{montar();return}catch(e){console.warn('[alteração de lote]',e)}}
  else{ALT.win=w;let n=0;const esp=setInterval(()=>{n++;let ok=false;try{ok=w.closed||(w.location.pathname==='/pc/janela'&&w.document.readyState==='complete'&&w.document.body)}catch(_){}
   if(ok){clearInterval(esp);if(!w.closed){try{montar()}catch(e){console.warn('[alteração de lote]',e)}}else ALT.win=null}else if(n>100){clearInterval(esp);ALT.win=null}},50);return}}
 const f=document.createElement('div');f.className='pkalt-fundo';f.setAttribute('role','dialog');f.setAttribute('aria-modal','true');f.setAttribute('aria-label','Alteração de LOTE');
 f.innerHTML=`<div class="pkalt">${pkAltHtml(false)}</div>`;document.body.appendChild(f);ALT.el=f;ALT.doc=document;try{window.__arrastavel(f.querySelector('.pkalt'),f.querySelector('.pkalt-t'))}catch(_){}
 pkAltLigar(f,document);pkAltDesenhar()}
function pkFecharAlt(){if(ALT.win){const w=ALT.win;ALT.win=null;ALT.el=null;ALT.doc=null;try{w.close()}catch(_){}return}if(!ALT.el)return;document.removeEventListener('keydown',ALT.tecla,true);ALT.el.remove();ALT.el=null;ALT.doc=null}
function pkAltDesenhar(){if(!ALT.el)return;const ls=pkLotes();if(!ls.includes(ALT.lote))ALT.lote=ls[0]||null;
 ALT.el.querySelector('.pkalt-l').innerHTML=`<label class="pkalt-lb">Pacote atual</label><input type="search" id="altLoteBusca" placeholder="Filtrar pacote" autocomplete="off"><div class="pkalt-ll"></div>`;pkAltLotes('');
 ALT.el.querySelector('.pkalt-r').innerHTML=`<div class="pkalt-rh"><h4>Obras do pacote <span id="altLoteT"></span></h4><span class="pcnt" id="altCnt"></span><label class="pkbusca"><svg viewBox="0 0 24 24" aria-hidden="true"><circle cx="11" cy="11" r="7"/><path d="M20 20l-4-4"/></svg><input type="search" id="altBusca" placeholder="Pesquisar obra" autocomplete="off" value="${esc(ALT.busca)}"></label><label class="pkalt-so"><input type="checkbox" id="altSoRev"${ALT.soRev?' checked':''}> só obras em revisão</label></div><div class="pkalt-tb" id="altTb"></div>`;
 ALT.el.querySelector('.pkalt-p').innerHTML=`<span id="altSel">0 obras selecionadas</span><label>Mover para o lote <input id="altPara" list="altLotesDl" inputmode="numeric" autocomplete="off" placeholder="nº do lote"><datalist id="altLotesDl">${ls.map(l=>`<option value="${esc(l)}">`).join('')}</datalist></label><button type="button" class="pkalt-ok" data-alt="mover" disabled>Alterar lote</button><button type="button" class="pkalt-no" data-alt="fechar">Fechar</button>`;
 pkAltTabela()}
function pkAltLotes(filtro){const box=ALT.el&&ALT.el.querySelector('.pkalt-ll');if(!box)return;const cont={};PK.linhas.forEach(r=>{cont[r.lote]=(cont[r.lote]||0)+1});const fl=String(filtro||'').trim();
 box.innerHTML=pkLotes().filter(l=>!fl||l.includes(fl)).map(l=>`<button type="button" class="pkalt-li${l===ALT.lote?' on':''}" data-alt="lote" data-l="${esc(l)}"><b>${esc(l)}</b><small>${cont[l]} ${cont[l]===1?'obra':'obras'}</small></button>`).join('')||'<div class="pkalt-v">Nenhum pacote.</div>'}
function pkAltLinhas(){const t=String(ALT.busca||'').toUpperCase().split(/[\s,;]+/).filter(Boolean);return PK.linhas.filter(r=>r.lote===ALT.lote&&(!t.length||t.some(x=>r.of_trecho.toUpperCase().includes(x)))&&(!ALT.soRev||PK.rev[pkKey(r.lote,r.of_trecho)]))}
function pkAltTabela(){if(!ALT.el)return;const rows=pkAltLinhas(),tot=PK.linhas.filter(r=>r.lote===ALT.lote).length;
 ALT.el.querySelector('#altLoteT').textContent=ALT.lote||'—';ALT.el.querySelector('#altCnt').textContent=rows.length===tot?`${tot} ${tot===1?'obra':'obras'}`:`${rows.length} de ${tot} obras`;
 const vis=new Set(rows.map(r=>r.of_trecho));[...ALT.sel].forEach(o=>{if(!vis.has(o))ALT.sel.delete(o)});
 const todos=rows.length&&rows.every(r=>ALT.sel.has(r.of_trecho));
 ALT.el.querySelector('#altTb').innerHTML=`<div class="pkalt-row pth"><label class="pkall"><input type="checkbox" data-alt="todos"${todos?' checked':''}${rows.length?'':' disabled'}>Selecionar todos</label><span>OF-trecho</span><span>Ano - semana</span><span>Peso LIC / lote</span><span>Observação</span><span class="num">Qtd kg prep</span><span class="num">Qtd kg ñprep</span><span>Início Artia</span><span>Status</span><span>Impressão</span><span>Revisão</span></div>`+
 (rows.map(r=>{const k=pkKey(r.lote,r.of_trecho),on=!!PK.marcas[k],rv=!!PK.rev[k],sl=ALT.sel.has(r.of_trecho);return`<label class="pkalt-row${sl?' sel':''}${rv?' rv':''}"><span><input type="checkbox" data-alt="sel" data-o="${esc(r.of_trecho)}"${sl?' checked':''}></span><span class="pcode">${esc(r.of_trecho)}${r.lote_orig?`<span class="pkde" title="Lote original na planilha: ${esc(r.lote_orig)}">veio do ${esc(r.lote_orig)}</span>`:''}</span><span>${esc(r.ano_semana||'—')}</span><span class="pkpeso">${pkValida(r)?esc(r.peso_lic):`<span class="pkchip c-val">${esc(r.peso_lic||'Validar')}</span>`}</span><span class="pkobst" title="${esc(rv?PK.obs[k]||'':'')}">${rv&&PK.obs[k]?esc(PK.obs[k]):'—'}</span><span class="num">${pkNum(r.kg_prep)}</span><span class="num">${pkNum(r.kg_nprep)}</span><span>${esc(r.data_inicio||'—')}</span><span>${esc(r.status||'—')}</span><span><span class="pkchip ${on?'c-imp':'c-pen'}">${on?'Impressa':'Pendente'}</span></span><span>${rv?'<span class="pkchip c-rev">Em revisão</span>':'—'}</span></label>`}).join('')||`<div class="pkalt-v">${ALT.soRev?'Nenhuma obra em revisão neste pacote.':'Nenhuma obra.'}</div>`);
 pkAltPe()}
function pkAltPe(){if(!ALT.el)return;const n=ALT.sel.size,dest=String(ALT.el.querySelector('#altPara').value||'').trim(),se=ALT.el.querySelector('#altSel');se.textContent=ALT.ok?'✔ '+ALT.ok:`${n} ${n===1?'obra selecionada':'obras selecionadas'}`;se.classList.toggle('pkalt-msg',!!ALT.ok);if(ALT.ok){clearTimeout(ALT.okT);ALT.okT=setTimeout(()=>{ALT.ok='';pkAltPe()},4000)}ALT.el.querySelector('[data-alt=mover]').disabled=!n||!dest||dest===ALT.lote}
function pkAltMuda(e){const t=e.target;ALT.ok='';if(t.dataset.alt==='sel'){if(t.checked)ALT.sel.add(t.dataset.o);else ALT.sel.delete(t.dataset.o);t.closest('.pkalt-row').classList.toggle('sel',t.checked);const tt=ALT.el.querySelector('[data-alt=todos]'),rows=pkAltLinhas();if(tt)tt.checked=rows.length&&rows.every(r=>ALT.sel.has(r.of_trecho));pkAltPe()}
 else if(t.dataset.alt==='todos'){pkAltLinhas().forEach(r=>{if(t.checked)ALT.sel.add(r.of_trecho);else ALT.sel.delete(r.of_trecho)});pkAltTabela()}
 else if(t.id==='altSoRev'){ALT.soRev=t.checked;pkAltTabela()}
 else if(t.id==='altPara')pkAltPe()}
async function pkAltClique(e){const b=e.target.closest('[data-alt]');if(e.target===ALT.el){return}if(!b)return;const a=b.dataset.alt;
 if(a==='fechar')return pkFecharAlt();
 if(a==='lote'){ALT.lote=b.dataset.l;ALT.sel=new Set();ALT.busca='';const bi=ALT.el.querySelector('#altBusca');if(bi)bi.value='';ALT.el.querySelectorAll('.pkalt-li').forEach(x=>x.classList.toggle('on',x===b));return pkAltTabela()}
 if(a==='mover')return pkAltMover()}
async function pkAltMover(){const dest=String(ALT.el.querySelector('#altPara').value||'').trim().replace(/\s+/g,'');if(!dest||!ALT.sel.size)return;
 const dd={doc:ALT.doc||document};if(!/^[0-9A-Za-z._-]{1,20}$/.test(dest)){window.__avisa&&__avisa('Lote inválido: use só números (ex.: 707).',dd);return}
 const rows=PK.linhas.filter(r=>r.lote===ALT.lote&&ALT.sel.has(r.of_trecho)),ja=new Set(PK.linhas.filter(r=>r.lote===dest).map(r=>r.of_trecho));
 const mover=rows.filter(r=>!ja.has(r.of_trecho)),pular=rows.filter(r=>ja.has(r.of_trecho));
 if(!mover.length){window.__avisa&&__avisa(`Essas obras já estão no lote ${dest}.`,dd);return}
 const novo=!pkLotes().includes(dest);
 const ok=!window.__pergunta||await __pergunta(`Mover ${mover.length} ${mover.length===1?'obra':'obras'} do lote ${ALT.lote} para o lote ${dest}${novo?' (lote novo)':''}?\n\n${mover.slice(0,12).map(r=>'• '+r.of_trecho).join('\n')}${mover.length>12?'\n…':''}${pular.length?`\n\n${pular.length} já ${pular.length===1?'está':'estão'} no lote ${dest} e não ${pular.length===1?'vai':'vão'} ser movida(s).`:''}\n\nNo lote novo a obra começa como Pendente de impressão. A planilha não é alterada.`,{titulo:'Alteração de LOTE',icone:'refresh',sim:'Alterar lote',nao:'Cancelar',doc:dd.doc});
 if(!ok)return;
 const volta=mover.filter(r=>(r.lote_orig||r.lote)===dest),vai=mover.filter(r=>(r.lote_orig||r.lote)!==dest);let erro=null;
 if(vai.length){const {error}=await SB.from('pacotes_alteracoes').upsert(vai.map(r=>({lote_de:r.lote_orig||r.lote,of_trecho:r.of_trecho,lote_para:dest,em:new Date().toISOString()})),{onConflict:'lote_de,of_trecho'});if(error)erro=error}
 for(const r of volta){if(erro)break;const {error}=await SB.from('pacotes_alteracoes').delete().eq('lote_de',r.lote_orig).eq('of_trecho',r.of_trecho);if(error)erro=error}
 if(erro){window.__avisa?__avisa('Não consegui alterar o lote: '+erro.message,dd):alert(erro.message);return}
 DB.log&&DB.log('pacotes_alteracoes',null,'alterar_lote',{de:ALT.lote,para:dest,obras:mover.map(r=>r.of_trecho)});
 PK.altRaw=await pkTudo('pacotes_alteracoes','lote_de,of_trecho,lote_para');PK.linhas=pkAplicarAlt();ALT.sel=new Set();
 const msg=`${mover.length} ${mover.length===1?'obra movida':'obras movidas'} para o lote ${dest}`;if(ALT.win)ALT.ok=msg;else toast(msg);if(cur==='home')render();pkAltDesenhar()}
/* V183: BLOCO DE NOTAS do próprio sistema — abre numa janela própria (dá para levar para a segunda tela),
   com abas, salvar/abrir .txt, localizar e substituir, zoom e quebra de linha. O texto fica guardado neste PC sozinho. */
function janTema(d){try{d.documentElement.setAttribute('data-theme',document.documentElement.getAttribute('data-theme')||'dark')}catch(_){}try{janZoom(d)}catch(_){}try{window.__pjFiltroArquivos&&window.__pjFiltroArquivos(d.defaultView)}catch(_){}}
/* V368: A.D.C LOTE — as obras do lote são digitadas/coladas no sistema e o sistema grava na PLANILHA DE CONTROLE DE PACOTES
   (aba LIBERAÇÃO DE PCTS) no lugar de preencher a planilha na mão. KG PREP / KG ÑPREP saem sozinhos da validação de peso
   da obra (aba Análise DBF × FOCCO, coluna C, somando os Grupos LIC pelo SETOR PREP / N PREP). Ano-semana e Data início
   em branco = continua a fórmula da planilha. Só no PPCPM instalado (python/ppcpm/adc_lote.py). */
function pkAbrirAdc(){
 const UI=window.__pjUI||{},d=document,CAB={'X-PPCPM':'1'};
 if(!PY_LOCAL){window.__avisa?__avisa('O A.D.C LOTE grava direto na planilha de controle de pacotes, por isso só funciona no SISTEMA PPCPM instalado no computador.',{titulo:'SISTEMA PPCPM - A.D.C LOTE',icone:'alerta'}):alert('Só no sistema instalado.');return}
 const F="font-family:'Segoe UI',Roboto,Arial,sans-serif;";
 const fundo=d.createElement('div');fundo.setAttribute('role','dialog');fundo.setAttribute('aria-modal','true');fundo.setAttribute('aria-label','A.D.C LOTE');
 fundo.style.cssText='position:fixed;inset:0;z-index:2147483000;background:rgba(20,30,50,.45);display:flex;align-items:center;justify-content:center;padding:16px;'+F;
 const c=d.createElement('div');c.style.cssText=(UI.caixa||'')+';max-width:min(1500px,97vw);width:97vw;display:flex;flex-direction:column;max-height:90vh';try{UI.entrar(c)}catch(e){}
 const t=UI.titulo(d,'SISTEMA PPCPM - A.D.C LOTE','refresh');
 const cnt=d.createElement('span');cnt.style.cssText='margin-left:auto;flex:none;padding:4px 10px;border-radius:6px;background:#fff;border:1px solid #98a3b3;color:#000;font:700 12.5px/1 Segoe UI,Arial,sans-serif;cursor:default';t.appendChild(cnt);
 const info=d.createElement('div');info.style.cssText='padding:10px 16px;border-bottom:1px solid #c5cdd8;background:#eef1f4;color:#111827;font:13.5px/1.45 Segoe UI,Arial,sans-serif;display:flex;gap:12px;align-items:center;flex-wrap:wrap';
 info.innerHTML='<span style="flex:1;min-width:320px">Digite ou <b>cole do Excel</b> (Ctrl+V) as obras do lote. <b>KG PREP</b> e <b>KG ÑPREP</b> vêm sozinhos da <b>validação de peso</b> da obra. Ano-semana e Data início em branco ficam com a fórmula da planilha.</span>';
 const bt=(txt,tipo)=>{const b=d.createElement('button');b.type='button';b.innerHTML=txt;b.style.cssText='display:inline-flex;align-items:center;gap:8px;font:700 13.5px Segoe UI,Roboto,Arial,sans-serif;color:'+(tipo==='p'?'#fff':'#000')+';padding:7px 14px;cursor:pointer;border-radius:4px;'+(tipo==='p'?'background:linear-gradient(#2f6fd0,#0b3d91);border:1px solid #082e6e;':'background:linear-gradient(#f3f5f7,#d9dee5);border:1px solid #8f9aa7;box-shadow:inset 0 1px 0 #fff;');return b};
 const bMais=bt('<span style="font-size:17px;line-height:1">+</span> Adicionar linha'),bLimpa=bt('Limpar tudo');info.appendChild(bMais);info.appendChild(bLimpa);
 const COLS=[['lote','LOTE','82px'],['of_trecho','OF-TRECHO','120px'],['ano_semana','ANO - SEMANA','104px'],['peso_lic','PESO LIC / LOTE','minmax(150px,1fr)'],['kg_prep','QTD TT KG PREP','118px'],['kg_nprep','QTD TT KG ÑPREP','118px'],['data_inicio','DATA INICIO ARTIA','118px'],['status','STATUS','minmax(150px,1fr)'],['_p','PUXAR VALIDAÇÃO','150px'],['_v','VALIDAÇÃO','minmax(170px,1.2fr)'],['_x','','34px']];
 const GRID='display:grid;grid-template-columns:'+COLS.map(x=>x[2]).join(' ')+';gap:0;align-items:stretch;min-width:100%;width:max-content';
 const corpo=d.createElement('div');corpo.style.cssText='overflow:auto;flex:1;min-height:200px;background:#fff';
 const cab=d.createElement('div');cab.style.cssText=GRID+';position:sticky;top:0;z-index:1;background:linear-gradient(#f3f5f7,#d9dee5);border-bottom:1px solid #aab2bd';
 cab.innerHTML=COLS.map(x=>'<div style="padding:9px 8px;font:700 12.5px Segoe UI,Arial,sans-serif;color:#000;text-align:center;white-space:nowrap;border-right:1px solid #c5cdd8">'+x[1]+'</div>').join('');
 /* V371: colunas ajustáveis sozinhas — cada coluna fica do tamanho do maior texto (título ou o que foi digitado) */
 const cv=d.createElement('canvas').getContext('2d');const mede=(t,f)=>{cv.font=f;return Math.ceil(cv.measureText(String(t||'')).width)};
 function ajusta(){const lg=COLS.map(([k,tit,w])=>{if(k==='_x')return '34px';if(k==='_v')return 'minmax(170px,1fr)';let m=mede(tit,'700 12.5px Segoe UI,Arial,sans-serif')+18;
   if(k==='_p')m=Math.max(m,150);else linhas.forEach(l=>{const i=l.i[k];if(i)m=Math.max(m,mede(i.value||i.placeholder,'13.5px Segoe UI,Arial,sans-serif')*1.06+(i.style.paddingRight==='22px'?44:26))});return Math.max(Math.ceil(m),64)+'px'}).join(' ');
  [cab].concat(linhas.map(l=>l.row)).forEach(r=>{r.style.gridTemplateColumns=lg})}
 const lista=d.createElement('div');corpo.appendChild(cab);corpo.appendChild(lista);
 const dl=d.createElement('div');dl.innerHTML='<datalist id="adcPeso"><option value="OK / LOTE ATRIBUIDO"><option value="OK"></datalist><datalist id="adcSt"><option value="REVISADO-PLANILHA OK"><option value="ENTREGUE"><option value="FINALIZADO PREP"><option value="ATRASADO"></datalist>';corpo.appendChild(dl);
 const r=d.createElement('div');r.style.cssText=UI.rodape;
 const nota=d.createElement('span');nota.style.cssText='margin-right:auto;align-self:center;font:12.5px Segoe UI,Arial,sans-serif;color:#4b5563';nota.textContent='Antes de gravar o sistema guarda um backup da planilha. Feche a planilha no Excel antes de salvar.';
 const bCanc=bt('Cancelar <span style="padding:0 6px;background:#fff;border:1px solid #98a3b3;border-bottom-width:2px;border-radius:3px;font:600 10.5px Segoe UI,Arial,sans-serif;color:#374151">Esc</span>'),bSalvar=bt('Salvar na planilha','p');
 r.appendChild(nota);r.appendChild(bCanc);r.appendChild(bSalvar);
 c.appendChild(t);c.appendChild(info);c.appendChild(corpo);c.appendChild(r);fundo.appendChild(c);d.body.appendChild(fundo);
 try{UI.arrastavel(c,t)}catch(e){}
 const fecha=()=>{d.removeEventListener('keydown',tecla,true);try{fechaMenu()}catch(e){}fundo.remove()};
 const tecla=e=>{if(e.key!=='Escape')return;if(menuAb){e.preventDefault();e.stopPropagation();fechaMenu();return}if(d.body.lastElementChild===fundo){e.preventDefault();e.stopPropagation();fecha()}};
 bCanc.onclick=fecha;d.addEventListener('keydown',tecla,true);
 const IN='width:100%;box-sizing:border-box;height:32px;padding:4px 6px;border:1px solid transparent;border-radius:0;background:transparent;color:#000;font:13.5px Segoe UI,Arial,sans-serif;outline:none;text-align:center';
 /* V370: lista clara no estilo dos filtros do sistema (STATUS e PESO LIC) — no lugar da lista escura do navegador */
 let menuAb=null;const fechaMenu=()=>{if(menuAb){menuAb.remove();menuAb=null}};
 function menu(i,ops){i.style.cursor='pointer';i.style.paddingRight='22px';i.style.background='transparent url("data:image/svg+xml,%3Csvg xmlns=%27http://www.w3.org/2000/svg%27 viewBox=%270 0 24 24%27%3E%3Cpath d=%27M6 9l6 6 6-6%27 fill=%27none%27 stroke=%27%23374151%27 stroke-width=%272.5%27/%3E%3C/svg%3E") no-repeat right 6px center/12px';
  const abre=()=>{fechaMenu();const r=i.getBoundingClientRect(),m=d.createElement('div');menuAb=m;
   m.style.cssText='position:fixed;z-index:2147483600;left:'+r.left+'px;top:'+(r.bottom+2)+'px;min-width:'+Math.max(r.width,170)+'px;background:#fff;border:1px solid #c5cdd8;border-radius:4px;box-shadow:0 8px 22px rgba(16,24,40,.18);padding:3px 0;'+F;
   ['—'].concat(ops).forEach((o,k)=>{const it=d.createElement('div');it.textContent=k?o:'— (em branco)';const sel=(k?o:'')===i.value;
    it.style.cssText='padding:7px 12px;font:13.5px Segoe UI,Arial,sans-serif;color:#000;cursor:pointer;white-space:nowrap;'+(sel?'background:#dfe6ee;font-weight:700':'');
    it.onmouseenter=()=>{it.style.background='#e8eef6'};it.onmouseleave=()=>{it.style.background=sel?'#dfe6ee':''};
    it.onmousedown=e=>{e.preventDefault();i.value=k?o:'';fechaMenu();i.dispatchEvent(new Event('change'))};m.appendChild(it)});
   d.body.appendChild(m);const b=m.getBoundingClientRect();if(b.bottom>innerHeight-8)m.style.top=Math.max(8,r.top-b.height-2)+'px'};
  i.addEventListener('mousedown',e=>{if(menuAb){fechaMenu();return}setTimeout(abre,0)});i.addEventListener('keydown',e=>{if(e.key==='ArrowDown'||e.key==='F4'){e.preventDefault();abre()}else if(e.key==='Escape'&&menuAb){e.preventDefault();e.stopPropagation();fechaMenu()}});i.addEventListener('blur',()=>setTimeout(fechaMenu,120))}
 const linhas=[];
 const kgFmt=v=>v==null||v===''?'':Number(v).toLocaleString('pt-BR',{minimumFractionDigits:3,maximumFractionDigits:3});
 function chip(l,tipo,txt,dica){l.v.innerHTML='<span title="'+String(dica||'').replace(/"/g,'&quot;')+'" style="display:inline-block;max-width:100%;overflow:hidden;text-overflow:ellipsis;white-space:nowrap;padding:3px 8px;border-radius:5px;font:700 12px Segoe UI,Arial,sans-serif;'+(tipo==='ok'?'background:#ecfdf5;border:1px solid #a7e3c4;color:#15803d':tipo==='av'?'background:#fff7ed;border:1px solid #fcd9a8;color:#b45309':'background:#f1f5f9;border:1px solid #cbd5e1;color:#475569')+'">'+txt+'</span>'}
 async function lerValidacao(l,aviso){const of=l.i.of_trecho.value.trim();l.auto=null;
  if(!/^\d{3,6}-\d+-\d+$/.test(of)){if(of)chip(l,'av','⚠ OF-trecho inválido','Exemplo: 2064-5-01');else l.v.innerHTML='';if(aviso)__avisa(of?'O OF-TRECHO "'+of+'" está fora do formato. Exemplo: 2064-5-01.':'Digite o OF-TRECHO da obra antes de puxar a validação.',{titulo:'SISTEMA PPCPM - A.D.C LOTE',icone:'alerta'});return}
  chip(l,'','⏳ lendo a validação…');const meu=l.tok=(l.tok||0)+1;
  let j;try{const x=await fetch('/api/pc/adc_pesos?of='+encodeURIComponent(of),{cache:'no-store',headers:CAB});j=await x.json()}catch(e){j={ok:false,msg:String(e)}}
  if(meu!==l.tok)return;
  if(!j.ok){chip(l,'av','⚠ sem validação',j.msg||'');if(aviso)__avisa('A obra '+of+' não tem validação de peso para prosseguir.\n\n'+(j.msg||'')+'\n\nFaça a validação em Processo de validação → Análise DBF x Focco → Exportar Excel e depois clique em Puxar validação de novo.',{titulo:'SISTEMA PPCPM - A.D.C LOTE',icone:'alerta'});return}
  const det=(j.grupos||[]).map(g=>g.grupo+': '+kgFmt(g.peso)+' kg ('+(g.setor||'SEM SETOR')+')').join('\n');
  if(!l.i.kg_prep.dataset.mao)l.i.kg_prep.value=kgFmt(j.prep);if(!l.i.kg_nprep.dataset.mao)l.i.kg_nprep.value=kgFmt(j.nprep);ajusta();
  l.auto=j;const dica=j.pasta+'\\'+j.arquivo+'\n\n'+det;
  if(j.desconhecidos&&j.desconhecidos.length)chip(l,'av','⚠ grupo sem setor: '+j.desconhecidos.join(', '),dica+'\n\nEsse Grupo LIC não está na tabela PREP / N PREP — não entrou na soma.');
  else chip(l,'ok','✓ da validação',dica)}
 function addLinha(v){v=v||{};const row=d.createElement('div');row.style.cssText=GRID+';border-bottom:1px solid #e3e7ec';const l={row,i:{}};
  COLS.forEach(([k])=>{const cel=d.createElement('div');cel.style.cssText='border-right:1px solid #eef1f4;display:flex;align-items:center;justify-content:center;min-width:0;padding:2px 4px';
   if(k==='_v'){l.v=cel;cel.style.justifyContent='flex-start'}
   else if(k==='_p'){const b=d.createElement('button');b.type='button';b.innerHTML='<svg viewBox="0 0 24 24" width="15" height="15" fill="none" stroke="currentColor" stroke-width="2.2" stroke-linecap="round" stroke-linejoin="round" aria-hidden="true"><path d="M12 3v12M7 10l5 5 5-5"/><path d="M5 21h14"/></svg>Puxar validação';b.title='Puxa a validação de peso da obra (KG PREP / KG ÑPREP)';b.style.cssText='display:inline-flex;align-items:center;gap:6px;height:28px;padding:0 10px;font:700 12.5px Segoe UI,Arial,sans-serif;color:#000;cursor:pointer;border-radius:4px;background:linear-gradient(#f3f5f7,#d9dee5);border:1px solid #8f9aa7;box-shadow:inset 0 1px 0 #fff;white-space:nowrap';b.onclick=()=>lerValidacao(l,true);cel.appendChild(b)}
   else if(k==='_x'){const x=d.createElement('button');x.type='button';x.textContent='×';x.title='Tirar esta linha';x.style.cssText='width:26px;height:26px;border:1px solid #cbd5e1;border-radius:4px;background:#fff;color:#b91c1c;font:700 16px/1 Segoe UI,Arial,sans-serif;cursor:pointer';x.onclick=()=>{row.remove();linhas.splice(linhas.indexOf(l),1);conta()};cel.appendChild(x)}
   else{const i=d.createElement('input');i.style.cssText=IN;i.dataset.k=k;i.autocomplete='off';i.spellcheck=false;
    if(k==='peso_lic')menu(i,['OK / LOTE ATRIBUIDO','OK']);if(k==='status')menu(i,['REVISADO-PLANILHA OK','ENTREGUE','FINALIZADO PREP','ATRASADO']);
    i.placeholder={ano_semana:'automático',data_inicio:'automático',kg_prep:'da validação',kg_nprep:'da validação',lote:'lote',of_trecho:'ex.: 2064-5-01',peso_lic:'—',status:'—'}[k]||'';
    if(v[k]!=null)i.value=v[k];
    i.onfocus=()=>{i.style.borderColor='#2563eb';i.style.background='#eff6ff'};i.onblur=()=>{i.style.borderColor='transparent';i.style.background='transparent'};
    if(k==='kg_prep'||k==='kg_nprep')i.oninput=()=>{i.dataset.mao=i.value.trim()?'1':''};
    if(k==='of_trecho')i.onchange=()=>{l.auto=null;l.v.innerHTML='';conta()};
    i.addEventListener('paste',e=>colar(e,l,k));i.addEventListener('input',ajusta);i.addEventListener('change',ajusta);
    i.addEventListener('keydown',e=>{if(e.key==='Enter'){e.preventDefault();const p=linhas[linhas.indexOf(l)+1]||addLinha({lote:l.i.lote.value,peso_lic:PESO});p.i[k].focus()}});
    l.i[k]=i;cel.appendChild(i)}
   row.appendChild(cel)});
  lista.appendChild(row);linhas.push(l);vazio();conta();ajusta();return l}
 /* colar do Excel: várias linhas / colunas (tab) a partir da célula onde colou */
 function colar(e,l,k){const txt=(e.clipboardData||window.clipboardData).getData('text');if(!/[\t\n]/.test(txt.trim()))return;e.preventDefault();
  const ks=COLS.map(x=>x[0]).filter(x=>x[0]!=='_'),c0=ks.indexOf(k);let idx=linhas.indexOf(l);
  txt.replace(/\r/g,'').replace(/\n+$/,'').split('\n').forEach((ln,n)=>{const alvo=linhas[idx+n]||addLinha({lote:l.i.lote.value,peso_lic:PESO});ln.split('\t').forEach((val,j)=>{const kk=ks[c0+j];if(!kk)return;alvo.i[kk].value=val.trim();if(kk==='kg_prep'||kk==='kg_nprep')alvo.i[kk].dataset.mao=val.trim()?'1':''})});conta()}
 function conta(){const n=linhas.filter(l=>l.i.of_trecho.value.trim()).length;cnt.textContent=n+(n===1?' obra':' obras');try{ajusta()}catch(e){}}
 const PESO='OK / LOTE ATRIBUIDO';
 bMais.onclick=()=>{const u=linhas[linhas.length-1];const l=addLinha({lote:u?u.i.lote.value:'',peso_lic:PESO});(u&&u.i.lote.value?l.i.of_trecho:l.i.lote).focus()};
 bLimpa.onclick=()=>{lista.innerHTML='';linhas.length=0;vazio();conta()};
 /* V370: abre sem linha — o usuário clica em + Adicionar linha (ou cola do Excel) e digita o lote que quer */
 const vz=d.createElement('div');vz.style.cssText='padding:26px 16px;text-align:center;font:14px Segoe UI,Arial,sans-serif;color:#4b5563';vz.innerHTML='Nenhuma obra ainda. Clique em <b>+ Adicionar linha</b> ou <b>cole do Excel</b> (Ctrl+V) as linhas do lote.';
 function vazio(){if(linhas.length){if(vz.parentNode)vz.remove()}else lista.appendChild(vz)}
 vazio();setTimeout(()=>bMais.focus(),50);
 fundo.addEventListener('paste',e=>{if(e.target&&e.target.tagName==='INPUT')return;const l=addLinha({lote:'',peso_lic:PESO});colar(e,l,'lote');if(!l.i.of_trecho.value&&!l.i.lote.value){l.row.remove();linhas.splice(linhas.indexOf(l),1);vazio();conta()}});
 const val=l=>{const o={};Object.keys(l.i).forEach(k=>o[k]=l.i[k].value.trim());return o};
 bSalvar.onclick=async()=>{const t0=Date.now();const L=linhas.map(val).filter(o=>o.of_trecho);
  const tit={titulo:'SISTEMA PPCPM - A.D.C LOTE'};
  if(!L.length)return __avisa('Digite pelo menos uma obra (OF-TRECHO).',{...tit,icone:'alerta'});
  const ruim=L.find(o=>!/^\d{1,6}$/.test(o.lote)||!/^\d{3,6}-\d+-\d+$/.test(o.of_trecho));
  if(ruim)return __avisa('Confira a obra '+ruim.of_trecho+': o LOTE precisa ser número e o OF-TRECHO no formato 2064-5-01.',{...tit,icone:'alerta'});
  const rep=L.map(o=>o.lote+'|'+o.of_trecho).filter((x,i,a)=>a.indexOf(x)!==i);if(rep.length)return __avisa('A obra '+rep[0].split('|')[1]+' está repetida no mesmo lote.',{...tit,icone:'alerta'});
  bSalvar.disabled=true;let p;try{const x=await fetch('/api/pc/adc_previa',{method:'POST',headers:{...CAB,'Content-Type':'application/json'},body:JSON.stringify({linhas:L})});p=await x.json()}catch(e){p={ok:false,msg:String(e)}}
  if(!p.ok){bSalvar.disabled=false;return __avisa(p.msg||'Não consegui ler a planilha.',{...tit,icone:'alerta'})}
  const nov=p.itens.filter(x=>!x.linha&&!x.sai_9999),atu=p.itens.filter(x=>x.linha),s9=p.itens.filter(x=>x.sai_9999),out=p.itens.filter(x=>x.outros_lotes.length);
  const msg='Gravar na planilha "'+p.arquivo+'":\n\n'+(nov.length?'• '+nov.length+(nov.length===1?' obra nova':' obras novas')+' (depois do último lote, antes do 9999)\n':'')+(atu.length?'• '+atu.length+(atu.length===1?' obra atualizada':' obras atualizadas')+': '+atu.map(x=>x.of_trecho+' (linha '+x.linha+')').join(', ')+'\n':'')+(s9.length?'• Sai do pacote 9999 e vai para o lote novo: '+s9.map(x=>x.of_trecho+' → lote '+x.lote).join(', ')+'\n':'')+(L.filter(o=>!o.kg_prep&&!o.kg_nprep).length?'\n⚠ Sem KG PREP / ÑPREP (validação não puxada): '+L.filter(o=>!o.kg_prep&&!o.kg_nprep).map(o=>o.of_trecho).join(', ')+'\n':'')+(out.length?'\nℹ Já lançada em outro lote (revisão — normal): '+out.map(x=>x.of_trecho+' → lote '+x.outros_lotes.join('/')).join(', ')+'\n':'')+'\nContinuar?';
  const ok=await __pergunta(msg,{...tit,icone:'alerta',sim:'Salvar',nao:'Cancelar'});if(!ok){bSalvar.disabled=false;return}
  let g;try{const x=await fetch('/api/pc/adc_gravar',{method:'POST',headers:{...CAB,'Content-Type':'application/json'},body:JSON.stringify({linhas:L})});g=await x.json()}catch(e){g={ok:false,msg:String(e)}}
  bSalvar.disabled=false;
  if(!g.ok)return __avisa(g.msg||'Não consegui gravar na planilha.',{...tit,icone:'alerta'});
  fecha();const mm=ms=>{const s=Math.max(0,Math.round(ms/1000));return String(Math.floor(s/60)).padStart(2,'0')+':'+String(s%60).padStart(2,'0')};
  __avisa('✅ Lote salvo na planilha com sucesso.\n\n'+(g.novas.length?'Obras novas: '+g.novas.map(x=>x.of_trecho+' (lote '+x.lote+')').join(', ')+'\n':'')+(g.atualizadas.length?'Obras atualizadas: '+g.atualizadas.map(x=>x.of_trecho+' (lote '+x.lote+')').join(', ')+'\n':'')+((g.movidas||[]).length?'Saíram do 9999: '+g.movidas.map(x=>x.of_trecho+' → lote '+x.lote).join(', ')+'\n':'')+'\nA Tela inicial já vai mostrar as mudanças.',{...tit,icone:'ok',selo:'⏱ '+mm(Date.now()-t0),seloDica:'Tempo para gravar na planilha'});
  try{DB.log&&DB.log('pacotes_planilha',null,'adc_lote',{novas:g.novas,atualizadas:g.atualizadas})}catch(e){}
  try{pkTick(true)}catch(e){}};
}
/* V243 — cada janela separada (Blocos de notas, Alteração de LOTE, Arquivos, 3D…) tem o SEU zoom (Ctrl + rodinha / Ctrl + / Ctrl − / Ctrl 0),
   guardado neste PC, sem mexer no zoom da tela principal (e sem herdar o zoom dela). */
/* V245 — com zoom próprio, tudo que usa a altura/largura da tela (vh/vw) se reajusta junto: lê os estilos da janela/aba e cria a versão "dividida pelo zoom" */
function janVh(d){const w=d.defaultView;if(!w||w.__ppVh)return;w.__ppVh=1;
 const RE=/(-?\d*\.?\d+)(d|s|l)?(vh|vw)\b/g,tem=v=>/\d(d|s|l)?(vh|vw)\b/.test(v)&&!/--jz/.test(v),conv=v=>v.replace(RE,(m,n,x,u)=>'calc('+n+(x||'')+u+' / var(--jz,1))');
 const vistos=new WeakSet();let out=d.createElement('style');out.id='ppVh';
 function regras(rs,pre){let t='';for(const r of rs){try{if(r.cssRules&&r.media){const i=regras(r.cssRules);if(i)t+='@media '+r.media.mediaText+'{'+i+'}';continue}
   if(r.cssRules&&!r.style){const i=regras(r.cssRules);if(i&&r.conditionText)t+='@supports '+r.conditionText+'{'+i+'}';continue}
   if(!r.style||!r.selectorText)continue;let p='';for(let k=0;k<r.style.length;k++){const n=r.style[k],v=r.style.getPropertyValue(n);if(tem(v))p+=n+':'+conv(v)+(r.style.getPropertyPriority(n)?'!important':'')+';'}
   if(p)t+=r.selectorText+'{'+p+'}'}catch(_){}}return t}
 function folhas(){let t='';for(const sh of [...d.styleSheets]){if(vistos.has(sh)||sh.ownerNode===out)continue;vistos.add(sh);try{t+=regras(sh.cssRules)}catch(_){}}
   if(t){out.textContent+=t}if(!out.isConnected)(d.head||d.documentElement).appendChild(out);else (out.parentNode).appendChild(out)}
 function inline(raiz){(raiz.querySelectorAll?[raiz,...raiz.querySelectorAll('[style]')]:[]).forEach(el=>{const st=el.style;if(!st||!st.length)return;for(let k=0;k<st.length;k++){const n=st[k],v=st.getPropertyValue(n);if(tem(v))st.setProperty(n,conv(v),st.getPropertyPriority(n))}})}
 folhas();inline(d.documentElement);let t=null;
 new w.MutationObserver(ms=>{let novaFolha=false;for(const m of ms){if(m.type==='attributes')inline(m.target);else m.addedNodes.forEach(n=>{if(n.nodeType!==1)return;if(n.tagName==='STYLE'||n.tagName==='LINK')novaFolha=true;else inline(n)})}
   if(novaFolha){clearTimeout(t);t=setTimeout(folhas,60)}}).observe(d.documentElement,{childList:true,subtree:true,attributes:true,attributeFilter:['style']})}
function janZoom(d,op){op=op||{};const w=d.defaultView;if(!w||w.__ppZoom)return;w.__ppZoom=1;
 const K='ppcpm_zoom:'+(op.chave||w.name||'janela'),NIV=[.25,.33,.5,.67,.75,.8,.9,1,1.1,1.25,1.5,1.75,2,2.5,3];
 let z=1;try{z=+localStorage.getItem(K)||1}catch(_){}
 const nav=()=>{if(op.aba)return 1;const r=w.outerWidth/Math.max(1,w.innerWidth);let m=1,dm=9;NIV.forEach(n=>{const x=Math.abs(n-r);if(x<dm){dm=x;m=n}});return dm<=.04?m:1};
 const ap=()=>{try{const f=+(z/nav()).toFixed(4),h=d.documentElement,st=h.style;if(Math.abs(f-1)>=.001)janVh(d);st.zoom=String(f);st.setProperty('--jz',String(f));if(!d.getElementById('ppJz')){const e=d.createElement('style');e.id='ppJz';e.textContent='.pkalt.pkalt-win{width:calc(100vw / var(--jz,1))!important;height:calc(100vh / var(--jz,1))!important}.nt.nt-win{width:calc(100vw / var(--jz,1))!important;height:calc(100vh / var(--jz,1))!important;max-height:none}';(d.head||h).appendChild(e)}st.height=st.width=st.minHeight='';}catch(_){}};
 let bx=null,tt=null;const mostra=()=>{try{if(!bx){bx=d.createElement('div');bx.style.cssText='position:fixed;right:14px;bottom:14px;z-index:2147483646;padding:6px 12px;border-radius:4px;background:linear-gradient(#e3e8ee,#cdd4de);border:1px solid #98a3b3;color:#000;font:700 13px "Segoe UI",Arial,sans-serif;box-shadow:0 4px 14px rgba(0,0,0,.25);pointer-events:none;transition:opacity .3s';d.body.appendChild(bx)}
   bx.textContent=(op.aba?'Zoom desta aba: ':'Zoom desta janela: ')+Math.round(z*100)+'%  ·  Ctrl 0 volta a 100%';bx.style.opacity='1';clearTimeout(tt);tt=setTimeout(()=>{bx.style.opacity='0'},1600)}catch(_){}};
 const set=v=>{z=Math.min(3,Math.max(.5,Math.round(v*10)/10));try{localStorage.setItem(K,z)}catch(_){}ap();mostra()};
 w.addEventListener('wheel',e=>{if(!(e.ctrlKey||e.metaKey))return;e.preventDefault();e.stopPropagation();set(z+(e.deltaY<0?.1:-.1))},{passive:false,capture:true});
 const notas=/bloco_notas/.test(w.name||'');
 w.addEventListener('keydown',e=>{if(!(e.ctrlKey||e.metaKey)||e.altKey)return;const k=e.key;
   if(notas&&k!=='0')return;   /* no Bloco de notas, Ctrl + / Ctrl − continuam aumentando só o texto */
   if(k==='+'||k==='='||k==='Add')set(z+.1);else if(k==='-'||k==='_'||k==='Subtract')set(z-.1);else if(k==='0')set(1);else return;e.preventDefault();e.stopPropagation()},true);
 w.addEventListener('resize',ap);ap();setTimeout(ap,300)}
try{new MutationObserver(()=>{[NT&&NT.win&&NT.doc,ALT&&ALT.win&&ALT.doc].forEach(d=>{if(d)janTema(d)})}).observe(document.documentElement,{attributes:true,attributeFilter:['data-theme']})}catch(_){}
const NT={win:null,el:null,doc:null,abas:[],at:0,zoom:100,quebra:true,salvoT:null,vigia:null};
const NT_CHAVE='ppcpm:notas';
function ntCarregar(){try{const j=JSON.parse(localStorage.getItem(NT_CHAVE)||'null');if(j&&Array.isArray(j.abas)&&j.abas.length){NT.abas=j.abas;NT.at=Math.min(j.at||0,j.abas.length-1);NT.zoom=j.zoom||100;NT.quebra=j.quebra!==false;return}}catch(_){}
 NT.abas=[{id:Date.now(),nome:'Sem título',texto:''}];NT.at=0}
function ntGuardar(){try{localStorage.setItem(NT_CHAVE,JSON.stringify({abas:NT.abas,at:NT.at,zoom:NT.zoom,quebra:NT.quebra}))}catch(_){}
 const s=NT.el&&NT.el.querySelector('#ntSalvo');if(s){s.textContent='✔ salvo neste PC';clearTimeout(NT.salvoT);NT.salvoT=setTimeout(()=>{if(s)s.textContent=''},1800)}}
const NT_IC={novo:'<path d="M14 3H7a2 2 0 0 0-2 2v14a2 2 0 0 0 2 2h10a2 2 0 0 0 2-2V8z"/><path d="M14 3v5h5M12 11v6M9 14h6"/>',abrir:'<path d="M3 7a2 2 0 0 1 2-2h4l2 2h8a2 2 0 0 1 2 2v1"/><path d="M3 7v10a2 2 0 0 0 2 2h13l3-8H7l-3 8"/>',salvar:'<path d="M5 3h11l3 3v13a2 2 0 0 1-2 2H5a2 2 0 0 1-2-2V5a2 2 0 0 1 2-2z"/><path d="M7 3v5h8V3M7 21v-7h10v7"/>',
 desfazer:'<path d="M9 14 4 9l5-5"/><path d="M4 9h11a5 5 0 0 1 0 10h-3"/>',refazer:'<path d="m15 14 5-5-5-5"/><path d="M20 9H9a5 5 0 0 0 0 10h3"/>',achar:'<circle cx="11" cy="11" r="7"/><path d="m20 20-4-4"/>',quebra:'<path d="M4 6h16M4 12h13a3 3 0 0 1 0 6h-4m2-2-2 2 2 2M4 18h5"/>',menos:'<circle cx="11" cy="11" r="7"/><path d="m20 20-4-4M8 11h6"/>',mais:'<circle cx="11" cy="11" r="7"/><path d="m20 20-4-4M8 11h6M11 8v6"/>',imprimir:'<path d="M6 9V3h12v6M6 18H4a2 2 0 0 1-2-2v-5a2 2 0 0 1 2-2h16a2 2 0 0 1 2 2v5a2 2 0 0 1-2 2h-2"/><path d="M6 14h12v7H6z"/>',hora:'<circle cx="12" cy="12" r="9"/><path d="M12 7v5l3 2"/>',pct:'<rect x="3" y="5" width="18" height="14" rx="2"/><circle cx="8.5" cy="10" r="1.6"/><path d="m21 15-4.5-4.5L7 19"/><path d="M14 3h4M16 1v4" />'};
const ntIc=n=>`<svg viewBox="0 0 24 24" aria-hidden="true">${NT_IC[n]}</svg>`;
const NT_CSS=`
.nt{display:flex;flex-direction:column;background:#fff;color:#111827;font-family:'Segoe UI',Roboto,Arial,sans-serif;border:1.5px solid #000;border-top:6px solid #0b3d91;border-radius:10px;box-shadow:0 12px 32px rgba(0,0,0,.25);width:min(1100px,94vw);height:min(760px,88vh);overflow:hidden}
.nt.nt-win{width:100vw;height:100vh;border:0;border-top:6px solid #0b3d91;border-radius:0;box-shadow:none}
.nt svg{width:16px;height:16px;fill:none;stroke:currentColor;stroke-width:2;stroke-linecap:round;stroke-linejoin:round;flex:none}
.nt-t{display:flex;align-items:center;gap:10px;padding:10px 14px;border-bottom:1px solid #e3e8ef;user-select:none}
.nt:not(.nt-win) .nt-t{cursor:move}.nt-t .tic{width:20px;height:20px;color:#0b3d91}.nt-t b{font-size:17px;font-weight:600}.nt-t span{color:#5a6b7c;font-size:12.5px}
.nt-x{margin-left:auto;border:1px solid #c5cfdd;background:#fff;border-radius:6px;width:30px;height:30px;cursor:pointer;font-size:14px}
.nt-abas{display:flex;align-items:flex-end;gap:2px;padding:6px 10px 0;background:#eef1f5;border-bottom:1px solid #d6dee7;overflow-x:auto}
.nt-aba{display:flex;align-items:center;gap:8px;max-width:220px;padding:7px 8px 7px 12px;border:1px solid #d6dee7;border-bottom:0;border-radius:6px 6px 0 0;background:#e2e7ee;color:#4b5563;font:600 12.5px 'Segoe UI',Arial,sans-serif;cursor:pointer;white-space:nowrap}
.nt-aba.on{background:#fff;color:#111827;margin-bottom:-1px;padding-bottom:8px;box-shadow:inset 0 3px 0 #5f6b7a}
.nt-aba i{font-style:normal;overflow:hidden;text-overflow:ellipsis}
.nt-aba u{text-decoration:none;width:18px;height:18px;display:grid;place-items:center;border-radius:4px;color:#6b7280;font-size:12px}.nt-aba u:hover{background:#d6dee7;color:#111}
.nt-nova{border:0;background:none;color:#4b5563;font:700 18px Arial;cursor:pointer;padding:4px 10px;border-radius:6px}.nt-nova:hover{background:#dbe2ea}
.nt-bar{display:flex;align-items:center;gap:6px;padding:7px 10px;border-bottom:1px solid #e3e8ef;flex-wrap:wrap}
.nt-b{display:inline-flex;align-items:center;gap:6px;height:30px;padding:0 10px;border:1px solid #d3dbe5;border-radius:4px;background:#fff;color:#111827;font:600 12.5px 'Segoe UI',Arial,sans-serif;cursor:pointer}
.nt-b:hover{background:#f1f4f8;border-color:#aab4c2}.nt-b.p{background:#5f6b7a;border-color:#5f6b7a;color:#fff}.nt-b.p:hover{background:#4c5664}
.nt-b.on{background:#e6ecf5;border-color:#5f6b7a}.nt-sep{width:1px;height:22px;background:#d6dee7;margin:0 4px}
.nt-ach{display:none;align-items:center;gap:6px;padding:7px 10px;border-bottom:1px solid #e3e8ef;background:#f6f8fb;flex-wrap:wrap}.nt-ach.on{display:flex}
.nt-ach input{height:30px;width:220px;border:1px solid #d6dee7;border-radius:4px;padding:0 9px;font:13px 'Segoe UI',Arial,sans-serif;background:#fff;color:#111;color-scheme:light}
.nt-ach input:focus,.nt-tx:focus{outline:none;border-color:#5f6b7a;box-shadow:0 0 0 3px rgba(95,107,122,.18)}
.nt-ach small{color:#5a6b7c;font-size:12px;min-width:90px}
.nt-tx{flex:1;resize:none;border:0;padding:14px 18px;font:14px/1.6 Consolas,'Cascadia Mono','Courier New',monospace;color:#111827;background:#fff;color-scheme:light;tab-size:4}
.nt-tx.sem{white-space:pre;overflow-wrap:normal;overflow-x:auto}
.nt-st{display:flex;align-items:center;gap:18px;padding:5px 14px;border-top:1px solid #e3e8ef;background:#f6f8fb;font-size:12px;color:#4b5563}
.nt-st b{font-weight:600;color:#111827}.nt-st #ntSalvo{margin-left:auto;color:#15803d;font-weight:600}
.nt-fundo{position:fixed;inset:0;z-index:2147482000;background:rgba(20,30,50,.45);display:flex;align-items:center;justify-content:center;padding:18px}
/* V238 Listar PCT */
.pct-c{background:#eef1f5;color:#000;border:1px solid #545659;border-top:3px solid #0b3d91;border-radius:6px;box-shadow:0 12px 32px rgba(0,0,0,.3);width:min(560px,100%);font:13px 'Segoe UI',Roboto,Arial,sans-serif;overflow:hidden}.pct-h{display:flex;align-items:center;gap:8px;padding:10px 14px;background:linear-gradient(#d7dce3,#c2c9d3);border-bottom:1px solid #aab2bd}.pct-h svg{width:18px;height:18px;fill:none;stroke:#0b3d91;stroke-width:2;stroke-linecap:round;stroke-linejoin:round}.pct-h b{font-size:15px}.pct-h span{color:#374151;font-size:12px}.pct-x{margin-left:auto;background:none;border:0;font-size:16px;cursor:pointer;color:#000}.pct-drop{margin:14px;display:flex;flex-direction:column;align-items:center;gap:6px;padding:26px 16px;background:#eef1f5;border:1px dashed #a3acb8;border-radius:4px;cursor:pointer;text-align:center;outline:none}.pct-drop:hover,.pct-drop.on,.pct-drop:focus{background:#d9dee5;border-color:#5f6b7a}.pct-drop svg{width:34px;height:34px;fill:none;stroke:#0b3d91;stroke-width:1.8;stroke-linecap:round;stroke-linejoin:round}.pct-drop b{font-size:14px}.pct-drop span{color:#374151}.pct-drop small{color:#4b5563;font-size:11.5px}.pct-drop kbd{border:1px solid #98a3b3;border-bottom-width:2px;border-radius:3px;padding:0 4px;background:#fff;font:600 11px 'Segoe UI',Arial}.pct-prev{display:flex;gap:12px;align-items:center;margin:14px;padding:10px;background:#fff;border:1px solid #c5cbd6;border-radius:4px}.pct-prev[hidden],.pct-drop[hidden],.pct-err[hidden]{display:none}.pct-prev img{width:150px;max-height:110px;object-fit:contain;border:1px solid #d6dee7;flex:none}.pct-prev>div{flex:1;min-width:0}.pct-st{font-weight:700}.pct-bar{height:6px;margin-top:8px;background:#c9d0d8;border-radius:3px;overflow:hidden}.pct-bar i{display:block;height:100%;width:0;background:#0b3d91;transition:width .3s}.pct-err{margin-top:8px;color:#b91c1c;font-weight:600}.pct-r{display:flex;justify-content:flex-end;padding:0 14px 14px}
/* V239: Blocos de notas — botões no tema dos botões do sistema (claro, letra preta), Salvar .txt em azul, ícone do título branco */
html .nt .nt-b:not(#zz){background:linear-gradient(#f3f5f8,#d9dee5)!important;border:1px solid #98a3b3!important;color:#000!important;font-weight:700!important;border-radius:4px!important;box-shadow:inset 0 1px 0 #fff!important}html .nt .nt-b:not(#zz):hover{background:linear-gradient(#e7ebef,#c9d0d8)!important;border-color:#808c9e!important}html .nt .nt-b:not(#zz) svg{stroke:#000!important;color:#000!important}html .nt .nt-b.on:not(#zz){background:linear-gradient(#f3f5f8,#d9dee5)!important;border-color:#98a3b3!important}html .nt .nt-b.p:not(#zz){background:linear-gradient(#1a52b0,#0b3d91)!important;border-color:#082e6e!important;color:#fff!important;box-shadow:inset 0 1px 0 rgba(255,255,255,.25)!important}html .nt .nt-b.p:not(#zz):hover{background:linear-gradient(#0f469e,#082e6e)!important}html .nt .nt-b.p:not(#zz) svg{stroke:#fff!important;color:#fff!important}html[data-theme=dark] .nt .nt-t .tic,html:not([data-theme=light]) .nt.nt-win .nt-t .tic{color:#fff!important}

html[data-theme=dark],html[data-theme=dark] body{background:#0f1626!important;color-scheme:dark}
html[data-theme=dark] .nt{background:#0f1626;color:#e5e9f0;border-color:#000;border-top-color:#0b3d91}
html[data-theme=dark] .nt-t{border-color:#26314a}html[data-theme=dark] .nt-t span{color:#9aa6b8}html[data-theme=dark] .nt-t .tic{color:#7aa7ff}
html[data-theme=dark] .nt-x{background:#162033;border-color:#33405c;color:#e5e9f0}
html[data-theme=dark] .nt-abas{background:#0b1120;border-color:#26314a}
html[data-theme=dark] .nt-aba{background:#162033;border-color:#26314a;color:#9aa6b8}html[data-theme=dark] .nt-aba.on{background:#0f1626;color:#fff;box-shadow:inset 0 3px 0 #7aa7ff}
html[data-theme=dark] .nt-aba u{color:#9aa6b8}html[data-theme=dark] .nt-aba u:hover{background:#26314a;color:#fff}html[data-theme=dark] .nt-nova{color:#9aa6b8}html[data-theme=dark] .nt-nova:hover{background:#1c2740}
html[data-theme=dark] .nt-bar,html[data-theme=dark] .nt-ach{border-color:#26314a}html[data-theme=dark] .nt-ach{background:#121b2d}
html[data-theme=dark] .nt-b{background:#162033;border-color:#33405c;color:#e5e9f0}html[data-theme=dark] .nt-b:hover{background:#1c2740;border-color:#4a5878}
html[data-theme=dark] .nt-b.p{background:#5f6b7a;border-color:#5f6b7a;color:#fff}html[data-theme=dark] .nt-b.on{background:#24324f;border-color:#7aa7ff}html[data-theme=dark] .nt-sep{background:#26314a}
html[data-theme=dark] .nt-ach input{background:#0b1120;border-color:#33405c;color:#e5e9f0;color-scheme:dark}html[data-theme=dark] .nt-ach small{color:#9aa6b8}
html[data-theme=dark] .nt-tx{background:#0f1626;color:#e5e9f0;color-scheme:dark}html[data-theme=dark] .nt-tx::placeholder{color:#5d6a82}
html[data-theme=dark] .nt-st{background:#0b1120;border-color:#26314a;color:#9aa6b8}html[data-theme=dark] .nt-st b{color:#e5e9f0}html[data-theme=dark] .nt-st #ntSalvo{color:#4ade80}
@media print{.nt-t,.nt-abas,.nt-bar,.nt-ach,.nt-st{display:none!important}.nt,.nt.nt-win{border:0;height:auto}.nt-tx{overflow:visible;height:auto}}`;
function ntHtml(janela){return`<div class="nt-t"><svg class="tic" viewBox="0 0 24 24" aria-hidden="true"><rect x="5" y="3" width="14" height="18" rx="2"/><path d="M9 3v2M12 3v2M15 3v2M8.5 10h7M8.5 13.5h7M8.5 17h4.5"/></svg><b>Blocos de notas</b><span>SISTEMA PPCPM · o texto fica guardado neste PC</span>${janela?'':'<button type="button" class="nt-x" data-nt="fechar" title="Fechar (Esc)">✕</button>'}</div>
<div class="nt-abas" id="ntAbas"></div>
<div class="nt-bar"><button type="button" class="nt-b" data-nt="novo" title="Nova aba (Ctrl+N)">${ntIc('novo')}Novo</button><button type="button" class="nt-b" data-nt="abrir" title="Abrir arquivo .txt (Ctrl+O)">${ntIc('abrir')}Abrir</button><button type="button" class="nt-b p" data-nt="salvar" title="Salvar como arquivo .txt (Ctrl+S)">${ntIc('salvar')}Salvar .txt</button><span class="nt-sep"></span>
<button type="button" class="nt-b" data-nt="desfazer" title="Desfazer (Ctrl+Z)">${ntIc('desfazer')}</button><button type="button" class="nt-b" data-nt="refazer" title="Refazer (Ctrl+Y)">${ntIc('refazer')}</button><button type="button" class="nt-b" data-nt="achar" title="Localizar e substituir (Ctrl+F)">${ntIc('achar')}Localizar</button><button type="button" class="nt-b" data-nt="pct" title="Ler a imagem (print) do pacote e listar as obras (OF-TRECHO)">${ntIc('pct')}Listar PCT</button><span class="nt-sep"></span>
<button type="button" class="nt-b" data-nt="quebra" id="ntQuebra" title="Quebra automática de linha">${ntIc('quebra')}Quebra de linha</button><button type="button" class="nt-b" data-nt="menos" title="Diminuir (Ctrl -)">${ntIc('menos')}</button><button type="button" class="nt-b" data-nt="mais" title="Aumentar (Ctrl +)">${ntIc('mais')}</button><button type="button" class="nt-b" data-nt="imprimir" title="Imprimir (Ctrl+P)">${ntIc('imprimir')}Imprimir</button></div>
<div class="nt-ach" id="ntAch"><input id="ntBusca" placeholder="Localizar" autocomplete="off"><input id="ntTroca" placeholder="Substituir por" autocomplete="off"><button type="button" class="nt-b" data-nt="prox">Próximo</button><button type="button" class="nt-b" data-nt="trocar">Substituir</button><button type="button" class="nt-b" data-nt="trocartudo">Substituir tudo</button><small id="ntAchInfo"></small><button type="button" class="nt-b" data-nt="fecharach" title="Fechar (Esc)">✕</button></div>
<textarea class="nt-tx" id="ntTx" spellcheck="false" placeholder="Digite aqui..."></textarea>
<div class="nt-st"><span>Ln <b id="ntLn">1</b>, Col <b id="ntCol">1</b></span><span><b id="ntCar">0</b> caracteres</span><span>Zoom <b id="ntZoom">100%</b></span><span>UTF-8</span><span id="ntSalvo"></span></div>`}
function ntAbrir(){if(NT.win&&!NT.win.closed){NT.win.focus();return}if(NT.el){NT.el.querySelector('#ntTx')?.focus();return}
 ntCarregar();const W=Math.min(1100,(screen.availWidth||1100)-40),H=Math.min(760,(screen.availHeight||760)-60);let w=null;
 try{w=window.open(PY_LOCAL?'/pc/janela':'','ppcpm_bloco_notas',`popup=yes,width=${W},height=${H},left=${Math.max(0,((screen.availWidth||W)-W)/2)},top=40`)}catch(_){w=null}
 if(w){const montar=()=>{const d=w.document;
   if(!PY_LOCAL){d.open();d.write('<!doctype html><html lang="pt-BR"><head><meta charset="utf-8"></head><body></body></html>');d.close();const ic=document.querySelector('link[rel~=icon]');if(ic){const li=d.createElement('link');li.rel='icon';li.href=ic.href;d.head.appendChild(li)}}
   d.title='Blocos de notas — SISTEMA PPCPM';const st=d.createElement('style');st.textContent=NT_CSS+'\nhtml,body{margin:0;height:100%;background:#fff;color-scheme:light}body{overflow:hidden}';d.head.appendChild(st);
   janTema(d);d.body.innerHTML='<div class="nt nt-win"></div>';const raiz=d.querySelector('.nt');raiz.innerHTML=ntHtml(true);NT.win=w;NT.doc=d;NT.el=raiz;ntLigar(raiz,d);
   w.addEventListener('beforeunload',()=>ntGuardar());w.addEventListener('pagehide',()=>{if(NT.win===w){NT.win=null;NT.el=null;NT.doc=null}});
   clearInterval(NT.vigia);NT.vigia=setInterval(()=>{if(!NT.win||NT.win.closed){clearInterval(NT.vigia);if(NT.win===w||!NT.win){NT.win=null;NT.el=null;NT.doc=null}}},1000);
   ntDesenhar();w.focus();NT.el.querySelector('#ntTx').focus()};
  if(!PY_LOCAL){try{montar();return}catch(e){console.warn('[bloco de notas]',e)}}
  else{NT.win=w;let n=0;const esp=setInterval(()=>{n++;let ok=false;try{ok=w.closed||(w.location.pathname==='/pc/janela'&&w.document.readyState==='complete'&&w.document.body)}catch(_){}
   if(ok){clearInterval(esp);if(!w.closed){try{montar()}catch(e){console.warn('[bloco de notas]',e)}}else NT.win=null}else if(n>100){clearInterval(esp);NT.win=null}},50);return}}
 if(!document.getElementById('ntCss')){const st=document.createElement('style');st.id='ntCss';st.textContent=NT_CSS;document.head.appendChild(st)}
 const f=document.createElement('div');f.className='nt-fundo';f.setAttribute('role','dialog');f.setAttribute('aria-label','Blocos de notas');f.innerHTML=`<div class="nt">${ntHtml(false)}</div>`;document.body.appendChild(f);
 NT.el=f.querySelector('.nt');NT.doc=document;NT.fundo=f;try{window.__arrastavel(NT.el,NT.el.querySelector('.nt-t'))}catch(_){}ntLigar(NT.el,document);ntDesenhar();NT.el.querySelector('#ntTx').focus()}
function ntFechar(){ntGuardar();if(NT.win){const w=NT.win;NT.win=null;NT.el=null;NT.doc=null;try{w.close()}catch(_){}return}if(NT.fundo){document.removeEventListener('keydown',NT.tecla,true);NT.fundo.remove();NT.fundo=null;NT.el=null;NT.doc=null}}
function ntTx(){return NT.el&&NT.el.querySelector('#ntTx')}
function ntDesenhar(){if(!NT.el)return;const ab=NT.el.querySelector('#ntAbas');
 ab.innerHTML=NT.abas.map((a,i)=>`<div class="nt-aba${i===NT.at?' on':''}" data-nt="aba" data-i="${i}" title="${esc(a.nome)}"><i>${esc(a.nome)}</i><u data-nt="fecharaba" data-i="${i}" title="Fechar aba (Ctrl+W)">✕</u></div>`).join('')+'<button type="button" class="nt-nova" data-nt="novo" title="Nova aba (Ctrl+N)">+</button>';
 const t=ntTx(),a=NT.abas[NT.at];t.value=a.texto;t.style.fontSize=(14*NT.zoom/100)+'px';t.classList.toggle('sem',!NT.quebra);t.wrap=NT.quebra?'soft':'off';
 NT.el.querySelector('#ntQuebra').classList.toggle('on',NT.quebra);NT.el.querySelector('#ntZoom').textContent=NT.zoom+'%';
 if(NT.win)NT.doc.title=a.nome+' — Blocos de notas';ntStatus()}
function ntStatus(){const t=ntTx();if(!t)return;const v=t.value.slice(0,t.selectionStart),ls=v.split('\n');
 NT.el.querySelector('#ntLn').textContent=ls.length;NT.el.querySelector('#ntCol').textContent=ls[ls.length-1].length+1;NT.el.querySelector('#ntCar').textContent=t.value.length.toLocaleString('pt-BR')}
function ntNomeDe(txt){const l=(txt.split('\n').find(x=>x.trim())||'').trim().slice(0,30);return l||'Sem título'}
function ntNova(nome,texto){NT.abas.push({id:Date.now()+Math.random(),nome:nome||'Sem título',texto:texto||'',auto:!nome});NT.at=NT.abas.length-1;ntDesenhar();ntGuardar();ntTx().focus()}
async function ntFecharAba(i){const a=NT.abas[i];if(a.texto.trim()){const ok=!window.__pergunta||await __pergunta(`Fechar a aba "${a.nome}"? O texto dela vai ser apagado.\n\nSe quiser guardar, clique em Cancelar e use "Salvar .txt".`,{titulo:'Blocos de notas',sim:'Fechar aba',nao:'Cancelar',doc:NT.doc});if(!ok)return}
 NT.abas.splice(i,1);if(!NT.abas.length)NT.abas.push({id:Date.now(),nome:'Sem título',texto:'',auto:true});NT.at=Math.min(NT.at>=i&&NT.at>0?NT.at-1:NT.at,NT.abas.length-1);ntDesenhar();ntGuardar()}
function ntSalvarArq(){const a=NT.abas[NT.at],d=NT.doc,nome=(/\.txt$/i.test(a.nome)?a.nome:a.nome.replace(/[\\/:*?"<>|]+/g,'_')+'.txt');
 const url=URL.createObjectURL(new Blob(['﻿'+a.texto.replace(/\n/g,'\r\n')],{type:'text/plain;charset=utf-8'})),l=d.createElement('a');l.href=url;l.download=nome;d.body.appendChild(l);l.click();l.remove();setTimeout(()=>URL.revokeObjectURL(url),4000);
 const s=NT.el.querySelector('#ntSalvo');s.textContent='✔ '+nome+' salvo em Downloads'}
function ntAbrirArq(){const d=NT.doc,inp=d.createElement('input');inp.type='file';inp.accept='.txt,.csv,.log,.json,.xml,.ini,.md,text/*';
 inp.onchange=()=>{const f=inp.files&&inp.files[0];if(!f)return;if(f.size>20*1024*1024){window.__avisa&&__avisa('Arquivo grande demais para o Bloco de notas (máximo 20 MB).',{doc:d});return}
  const r=new FileReader();r.onload=()=>{let tx=String(r.result||'').replace(/\r\n?/g,'\n');const cur=NT.abas[NT.at];if(!cur.texto.trim()){cur.nome=f.name;cur.texto=tx;cur.auto=false;ntDesenhar();ntGuardar()}else ntNova(f.name,tx)};
  r.onerror=()=>window.__avisa&&__avisa('Não consegui abrir o arquivo: '+(r.error&&r.error.message||''),{doc:d});r.readAsText(f,'utf-8')};inp.click()}
/* V238 — LISTAR PCT: o usuário manda um print/imagem da planilha do pacote; o sistema lê (OCR) a coluna OF-TRECHO
   e preenche o Bloco de notas com um bloco por obra (01, 02, 03…). A leitura é feita neste computador (Tesseract.js). */
const OCR_CDN={js:'https://cdn.jsdelivr.net/npm/tesseract.js@5.1.1/dist/tesseract.min.js',worker:'https://cdn.jsdelivr.net/npm/tesseract.js@5.1.1/dist/worker.min.js',
  core:'https://cdn.jsdelivr.net/npm/tesseract.js-core@5.1.1',lang:'https://cdn.jsdelivr.net/npm/@tesseract.js-data/eng@1.0.0/4.0.0_best_int'};
let OCR_W=null;
function ocrScript(){return new Promise((ok,er)=>{if(window.Tesseract)return ok();const sc=document.createElement('script');sc.src=OCR_CDN.js;sc.onload=()=>ok();sc.onerror=()=>er(new Error('Não consegui baixar o leitor de imagens (sem internet?).'));document.head.appendChild(sc)})}
async function ocrWorker(prog){await ocrScript();if(OCR_W)return OCR_W;
  OCR_W=await Tesseract.createWorker('eng',1,{workerPath:OCR_CDN.worker,corePath:OCR_CDN.core,langPath:OCR_CDN.lang,gzip:true,logger:m=>prog&&prog(m)});
  await OCR_W.setParameters({tessedit_pageseg_mode:'11',user_defined_dpi:'300'});return OCR_W}
function ocrImagem(file){return new Promise((ok,er)=>{const u=URL.createObjectURL(file),im=new Image();
  im.onload=()=>{try{const k=Math.max(1,Math.min(3,1800/Math.max(im.width,1)));const W=Math.min(5000,Math.round(im.width*k)),H=Math.round(im.height*W/im.width);
    const c=document.createElement('canvas');c.width=W;c.height=H;const g=c.getContext('2d');g.fillStyle='#fff';g.fillRect(0,0,W,H);g.imageSmoothingQuality='high';g.drawImage(im,0,0,W,H);
    const d=g.getImageData(0,0,W,H),p=d.data;for(let i=0;i<p.length;i+=4){const y=.299*p[i]+.587*p[i+1]+.114*p[i+2];p[i]=p[i+1]=p[i+2]=y}g.putImageData(d,0,0);URL.revokeObjectURL(u);ok(c)}catch(e){er(e)}};
  im.onerror=()=>{URL.revokeObjectURL(u);er(new Error('Não consegui abrir essa imagem. Use PNG, JPG, BMP, GIF ou WEBP (um print da tela serve).'))};im.src=u})}
/* acha OF-TRECHO: 4 dígitos - 1 a 3 dígitos - 2 dígitos (ex.: 2057-100-03). Se o traço some na leitura (2151-321), separa pelos 2 últimos dígitos. */
function pctObras(txt){const t=String(txt).replace(/[ \t]*[-–—~_][ \t]*/g,'-');const ach=[];
  for(const re of [/(?<![\d.,\/-])(\d{4})-(\d{1,3})-(\d{2})(?![\d.,\/])/g,/(?<![\d.,\/-])(\d{4})-(\d{1,3})(\d{2})(?![\d.,\/-])/g]){let m;while((m=re.exec(t)))ach.push([m.index,m[1]+' - '+m[2]+' - '+m[3]])}
  ach.sort((a,b)=>a[0]-b[0]);const out=[];for(const [,o] of ach)if(!out.includes(o))out.push(o);return out}
async function pctLer(file,prog){const c=await ocrImagem(file);const w=await ocrWorker(prog);
  const r=await w.recognize(c,{},{text:true,blocks:true});const ws=[];(r.data.blocks||[]).forEach(b=>b.paragraphs.forEach(p=>p.lines.forEach(l=>l.words.forEach(x=>ws.push(x)))));
  const h=ws.find(x=>/TRECHO/i.test(x.text));let lista=[];
  if(h){const W=h.bbox.x1-h.bbox.x0,a=h.bbox.x0-W*.6,b=h.bbox.x1+W*.6;lista=pctObras(ws.filter(x=>{const m=(x.bbox.x0+x.bbox.x1)/2;return m>=a&&m<=b&&x.bbox.y0>=h.bbox.y0}).map(x=>x.text).join('\n'))}
  if(!lista.length)lista=pctObras(r.data.text);return pctCorrigir(lista)}
/* V279: o leitor às vezes "inventa" um dígito (ex.: 2170-2-01 lido como 2170-22-01, o traço vira "2").
   Confere cada obra lida com as OF-TRECHO conhecidas (planilha de pacotes da Tela inicial): se não existir e houver
   UMA conhecida com a mesma obra e o mesmo final e o trecho a 1 dígito de diferença, troca pela conhecida. */
function pctConhecidas(){const m=new Map();try{(PK.linhas||[]).concat(PK.base||[]).forEach(r=>{const v=String(r&&r.of_trecho||'').replace(/\s+/g,'');const x=/^(\d{4})-(\d{1,3})-(\d{2})$/.exec(v);if(x)m.set(v,x)})}catch(_){}return m}
function pctDist1(a,b){if(a===b)return 0;if(Math.abs(a.length-b.length)>1)return 2;let i=0,j=0,d=0;while(i<a.length&&j<b.length){if(a[i]===b[j]){i++;j++;continue}if(++d>1)return 2;if(a.length>b.length)i++;else if(a.length<b.length)j++;else{i++;j++}}return d+(a.length-i)+(b.length-j)}
function pctCorrigir(lista){const kn=pctConhecidas();if(!kn.size)return lista;const out=[];
  for(const o of lista){const v=String(o).replace(/\s+/g,''),x=/^(\d{4})-(\d{1,3})-(\d{2})$/.exec(v);let fim=o;
    if(x&&!kn.has(v)){const c=[...kn.values()].filter(k=>k[1]===x[1]&&k[3]===x[3]&&pctDist1(k[2],x[2])===1);if(c.length===1)fim=c[0][1]+' - '+c[0][2]+' - '+c[0][3]}
    if(!out.includes(fim))out.push(fim)}
  return out}
/* coloca as obras no texto: primeiro preenche os "OBRA:" que estão vazios, depois cria os blocos que faltam (numeração continua) */
function pctPreencher(texto,obras){const chave=o=>String(o).replace(/\s+/g,'');const ja=new Set();String(texto).replace(/OBRA\s*:\s*([0-9][0-9 \-]+[0-9])/gi,(m,o)=>{ja.add(chave(o));return m});
  const novas=obras.filter(o=>!ja.has(chave(o)));const rep=obras.length-novas.length;let fila=novas.slice(),usados=0;
  let t=String(texto).replace(/^([ \t]*OBRA[ \t]*:)[ \t]*$/gim,(m,p)=>{if(!fila.length)return m;usados++;return p+' '+fila.shift()});
  let n=0;t.replace(/^[ \t]*(\d{1,3})[ \t]*$/gm,(m,d)=>{n=Math.max(n,+d);return m});
  if(fila.length){const blocos=fila.map(o=>String(++n).padStart(2,'0')+'\nOBRA: '+o+'\nDBF: \nN° PEDIDO: \nLIBERAÇÃO FOCCO | OTM: ');
    t=t.replace(/\s*$/,'');t=(t?t+'\n\n':'')+blocos.join('\n\n')+'\n'}
  return{texto:t,novas:novas.length,rep}}
/* V274: op={aoListar(obras)->msg} usa o mesmo leitor em outras telas (ex.: Agrupador | Base → Obra(s)) */
function ntListarPct(op){const d=op?document:NT.doc;if(!d||d.getElementById('pctFundo'))return;
  if(op&&!d.getElementById('ntCss')){const st=d.createElement('style');st.id='ntCss';st.textContent=NT_CSS;d.head.appendChild(st)}
  const f=d.createElement('div');f.id='pctFundo';f.className='nt-fundo';f.style.zIndex='2147483001';f.setAttribute('role','dialog');f.setAttribute('aria-label','Listar PCT');
  f.innerHTML=`<div class="pct-c"><div class="pct-h">${ntIc('pct')}<b>Listar PCT</b><span>ler as obras (OF-TRECHO) de um print do pacote</span><button type="button" class="pct-x" data-p="fechar" title="Fechar (Esc)">✕</button></div>
  <label class="pct-drop" id="pctDrop" tabindex="0"><input type="file" accept="image/*" id="pctArq" hidden>${ntIc('pct')}<b>Arraste a imagem aqui</b><span>ou clique para escolher · ou cole um print com <kbd>Ctrl</kbd>+<kbd>V</kbd></span><small>PNG, JPG, BMP, GIF, WEBP · qualquer tamanho · a imagem precisa mostrar a coluna <b>OF-TRECHO</b></small></label>
  <div class="pct-prev" id="pctPrev" hidden><img id="pctImg" alt=""><div><div class="pct-st" id="pctSt">Lendo a imagem…</div><div class="pct-bar"><i id="pctBar"></i></div><div class="pct-err" id="pctErr" hidden></div></div></div>
  <div class="pct-r"><button type="button" class="nt-b" data-p="fechar">Cancelar</button></div></div>`;
  d.body.appendChild(f);const q=x=>f.querySelector(x);let ocupado=false;
  if(op)f.querySelectorAll('.pct-r .nt-b').forEach(b=>{b.style.cssText='background:linear-gradient(#f3f5f8,#d9dee5);border:1px solid #98a3b3;color:#000;font:700 13px Segoe UI,Arial,sans-serif;border-radius:4px;box-shadow:inset 0 1px 0 #fff;padding:6px 14px;cursor:pointer'});
  const fechar=()=>{d.removeEventListener('paste',colar,true);d.removeEventListener('keydown',tecla,true);f.remove();if(op){try{op.aoFechar&&op.aoFechar()}catch(e){}return}const t=ntTx();t&&t.focus()};
  const tecla=e=>{if(e.key==='Escape'){e.preventDefault();e.stopPropagation();if(!ocupado)fechar()}};
  async function ler(file){if(!file||ocupado)return;if(!/^image\//.test(file.type)&&!/\.(png|jpe?g|bmp|gif|webp|tiff?|jfif)$/i.test(file.name||'')){q('#pctErr').hidden=false;q('#pctPrev').hidden=false;q('#pctErr').textContent='Esse arquivo não é uma imagem. Mande um print ou foto da planilha.';return}
    ocupado=true;q('#pctDrop').hidden=true;q('#pctPrev').hidden=false;q('#pctErr').hidden=true;q('#pctImg').src=URL.createObjectURL(file);
    const st=q('#pctSt'),bar=q('#pctBar');st.textContent='Preparando o leitor de imagens…';bar.style.width='5%';
    try{const obras=await pctLer(file,m=>{if(m.status==='recognizing text'){st.textContent='Lendo a imagem… '+Math.round(m.progress*100)+'%';bar.style.width=(20+m.progress*80)+'%'}else if(/load|init/i.test(m.status||'')){st.textContent='Preparando o leitor de imagens…';bar.style.width=(5+(m.progress||0)*15)+'%'}});
      if(!obras.length){ocupado=false;st.textContent='Nenhuma obra encontrada.';bar.style.width='0';q('#pctErr').hidden=false;
        q('#pctErr').textContent='Não achei nenhuma OF-TRECHO (ex.: 2057-100-03) nessa imagem. Mande um print mais nítido, mostrando a coluna OF-TRECHO.';q('#pctDrop').hidden=false;return}
      if(op){bar.style.width='100%';ocupado=false;let m='';try{m=op.aoListar(obras)||''}catch(e){console.error('[Listar PCT]',e)}fechar();if(m&&window.__pjToast)__pjToast(m);return}
      const t=ntTx(),r=pctPreencher(t.value,obras);bar.style.width='100%';
      if(r.novas){t.focus();t.select();ntInserir(r.texto);t.setSelectionRange(t.value.length,t.value.length);t.scrollTop=t.scrollHeight}
      ocupado=false;fechar();
      const msg=r.novas?(r.novas===1?'1 obra listada':r.novas+' obras listadas')+(r.rep?' · '+r.rep+' já estava'+(r.rep>1?'m':'')+' no bloco':''):'Todas as '+obras.length+' obras da imagem já estavam no bloco de notas.';
      const s=NT.el&&NT.el.querySelector('#ntSalvo');if(s){s.textContent='✓ Listar PCT: '+msg;clearTimeout(NT.pctT);NT.pctT=setTimeout(()=>{s.textContent=''},8000)}
    }catch(e){ocupado=false;console.error('[Listar PCT]',e);st.textContent='Não consegui ler a imagem.';bar.style.width='0';q('#pctErr').hidden=false;q('#pctErr').textContent=(window.__traduzErro?__traduzErro(e.message||String(e)):(e.message||String(e)));q('#pctDrop').hidden=false}}
  const colar=e=>{const it=[...(e.clipboardData&&e.clipboardData.items||[])].find(x=>x.type.startsWith('image/'));if(it){e.preventDefault();e.stopPropagation();ler(it.getAsFile())}};
  d.addEventListener('paste',colar,true);d.addEventListener('keydown',tecla,true);
  f.addEventListener('click',e=>{const b=e.target.closest('[data-p]');if(b&&b.dataset.p==='fechar'&&!ocupado)fechar();if(e.target===f&&!ocupado)fechar()});
  q('#pctArq').onchange=e=>ler(e.target.files[0]);const dz=q('#pctDrop');
  dz.addEventListener('dragover',e=>{e.preventDefault();dz.classList.add('on')});dz.addEventListener('dragleave',()=>dz.classList.remove('on'));
  dz.addEventListener('drop',e=>{e.preventDefault();dz.classList.remove('on');ler(e.dataTransfer.files[0])});dz.focus();
  ocrScript().catch(()=>{})}
window.__pctObras=pctObras;window.__pctCorrigir=pctCorrigir;window.__pctPreencher=pctPreencher;window.__listarPct=op=>ntListarPct(op||{});
function ntInserir(txt){const t=ntTx();t.focus();if(!NT.doc.execCommand('insertText',false,txt)){t.setRangeText(txt,t.selectionStart,t.selectionEnd,'end');t.dispatchEvent(new Event('input'))}}
function ntAchar(dir){const t=ntTx(),q=NT.el.querySelector('#ntBusca').value,info=NT.el.querySelector('#ntAchInfo');if(!q){info.textContent='';return false}
 const txt=t.value.toLowerCase(),ql=q.toLowerCase(),tot=txt.split(ql).length-1;let i=txt.indexOf(ql,t.selectionEnd);if(i<0)i=txt.indexOf(ql);
 if(i<0){info.textContent='não encontrado';return false}t.focus();t.setSelectionRange(i,i+q.length);
 const lin=t.value.slice(0,i).split('\n').length,lh=parseFloat(getComputedStyle(t).lineHeight)||22;t.scrollTop=Math.max(0,(lin-4)*lh);info.textContent=tot+(tot===1?' ocorrência':' ocorrências');ntStatus();return true}
function ntLigar(raiz,doc){
 raiz.addEventListener('click',async e=>{const b=e.target.closest('[data-nt]');if(!b)return;const a=b.dataset.nt,t=ntTx();
  if(a==='fechar')return ntFechar();if(a==='aba'){NT.at=+b.dataset.i;ntDesenhar();ntGuardar();return t.focus()}
  if(a==='fecharaba'){e.stopPropagation();return ntFecharAba(+b.dataset.i)}
  if(a==='novo')return ntNova();if(a==='abrir')return ntAbrirArq();if(a==='salvar')return ntSalvarArq();
  if(a==='desfazer'||a==='refazer'){t.focus();doc.execCommand(a==='desfazer'?'undo':'redo');return}
  if(a==='hora')return ntInserir(new Date().toLocaleString('pt-BR',{dateStyle:'short',timeStyle:'short'}));
  if(a==='pct')return ntListarPct();
  if(a==='achar'){const ac=raiz.querySelector('#ntAch');ac.classList.add('on');const bq=raiz.querySelector('#ntBusca');const sel=t.value.slice(t.selectionStart,t.selectionEnd);if(sel&&!sel.includes('\n'))bq.value=sel;bq.focus();bq.select();return}
  if(a==='fecharach'){raiz.querySelector('#ntAch').classList.remove('on');return t.focus()}
  if(a==='prox')return ntAchar();
  if(a==='trocar'){const q=raiz.querySelector('#ntBusca').value;if(q&&t.value.slice(t.selectionStart,t.selectionEnd).toLowerCase()===q.toLowerCase())ntInserir(raiz.querySelector('#ntTroca').value);return ntAchar()}
  if(a==='trocartudo'){const q=raiz.querySelector('#ntBusca').value;if(!q)return;const re=new RegExp(q.replace(/[.*+?^${}()|[\]\\]/g,'\\$&'),'gi'),n=(t.value.match(re)||[]).length;if(!n){raiz.querySelector('#ntAchInfo').textContent='não encontrado';return}
   t.focus();t.select();ntInserir(t.value.replace(re,raiz.querySelector('#ntTroca').value));raiz.querySelector('#ntAchInfo').textContent=n+(n===1?' substituída':' substituídas');return}
  if(a==='quebra'){NT.quebra=!NT.quebra;ntDesenhar();ntGuardar();return t.focus()}
  if(a==='menos'||a==='mais'){NT.zoom=Math.max(50,Math.min(300,NT.zoom+(a==='mais'?10:-10)));ntDesenhar();ntGuardar();return}
  if(a==='imprimir'){t.style.height=t.scrollHeight+'px';(NT.win||window).print();t.style.height='';return}});
 raiz.addEventListener('dblclick',e=>{const ab=e.target.closest('.nt-aba');if(!ab||e.target.closest('u'))return;const i=+ab.dataset.i,a=NT.abas[i];
  (window.__pergunta?__pergunta('Novo nome da aba:',{titulo:'Renomear aba',sim:'Salvar',nao:'Cancelar',doc:NT.doc,campo:{rotulo:'Nome',valor:a.nome,obrigatorio:true,max:60}}):Promise.resolve(prompt('Novo nome',a.nome))).then(v=>{if(v&&String(v).trim()){a.nome=String(v).trim();a.auto=false;ntDesenhar();ntGuardar()}})});
 raiz.addEventListener('input',e=>{if(e.target.id==='ntTx'){const a=NT.abas[NT.at];a.texto=e.target.value;if(a.auto!==false&&(a.auto||a.nome==='Sem título')){a.auto=true;const n=ntNomeDe(a.texto);if(n!==a.nome){a.nome=n;const i=raiz.querySelector('.nt-aba.on i');if(i)i.textContent=n;if(NT.win)NT.doc.title=n+' — Blocos de notas'}}
  clearTimeout(NT.gT);NT.gT=setTimeout(ntGuardar,600);ntStatus()}});
 ['keyup','click','select'].forEach(ev=>raiz.addEventListener(ev,e=>{if(e.target.id==='ntTx')ntStatus()}));
 raiz.addEventListener('keydown',e=>{if(e.target.id==='ntTx'&&e.key==='Tab'&&!e.ctrlKey){e.preventDefault();ntInserir('\t')}
  if((e.target.id==='ntBusca'||e.target.id==='ntTroca')&&e.key==='Enter'){e.preventDefault();ntAchar()}});
 NT.tecla=e=>{if(doc.querySelector('[role=alertdialog]'))return;const k=e.key.toLowerCase(),c=e.ctrlKey||e.metaKey;
  if(c&&k==='s'){e.preventDefault();ntSalvarArq()}else if(c&&k==='o'){e.preventDefault();ntAbrirArq()}else if(c&&(k==='n'||k==='t')){e.preventDefault();ntNova()}
  else if(c&&k==='w'){e.preventDefault();ntFecharAba(NT.at)}else if(c&&(k==='f'||k==='h')){e.preventDefault();raiz.querySelector('[data-nt=achar]').click()}
  else if(c&&(k==='+'||k==='=')){e.preventDefault();raiz.querySelector('[data-nt=mais]').click()}else if(c&&k==='-'){e.preventDefault();raiz.querySelector('[data-nt=menos]').click()}
  else if(c&&k==='0'){e.preventDefault();NT.zoom=100;ntDesenhar();ntGuardar()}else if(c&&k==='p'){e.preventDefault();raiz.querySelector('[data-nt=imprimir]').click()}
  else if(e.key==='F5'){e.preventDefault();ntInserir(new Date().toLocaleString('pt-BR',{dateStyle:'short',timeStyle:'short'}))}else if(e.key==='F3'){e.preventDefault();ntAchar()}
  else if(e.key==='Escape'){const ac=raiz.querySelector('#ntAch');if(ac.classList.contains('on')){e.preventDefault();ac.classList.remove('on');ntTx().focus()}else if(!NT.win){e.preventDefault();ntFechar()}}};
 doc.addEventListener('keydown',NT.tecla,true)}
/* V160: Revisão — marcação manual de cada usuário quando tem erro (independente do Impresso) */
/* V263: observação própria do sistema (coluna Observação) — fica no servidor (pacotes_impressao.observacao), não mexe na planilha */
function pkNotasNaTela(){document.querySelectorAll('#pkL input.pknota').forEach(i=>{if(i===document.activeElement)return;const v=PK.nota[pkKey(i.dataset.lote,i.dataset.obra)]||'';if(i.value!==v)i.value=v;i.title=v||'Observação do sistema (não altera a planilha). Enter ou clicar fora salva.'})}
async function pkSalvarNota(inp){const lote=inp.dataset.lote,obra=inp.dataset.obra,k=pkKey(lote,obra),v=inp.value.trim().slice(0,200),ant=PK.nota[k]||'';if(v===ant){inp.value=ant;return}
 if(v)PK.nota[k]=v;else delete PK.nota[k];inp.classList.add('salvando');
 const {error}=await SB.from('pacotes_impressao').upsert({lote,of_trecho:obra,observacao:v||null},{onConflict:'lote,of_trecho'});inp.classList.remove('salvando');
 if(error){if(ant)PK.nota[k]=ant;else delete PK.nota[k];inp.value=ant;window.__avisa?__avisa('Não consegui salvar a observação: '+error.message):alert(error.message);return}
 inp.title=v||'Observação do sistema (não altera a planilha). Enter ou clicar fora salva.';inp.classList.add('salvo');setTimeout(()=>inp.classList.remove('salvo'),1200);DB.log&&DB.log('pacotes_impressao',null,'editar_observacao',{lote,obra,obs:v})}
document.addEventListener('change',e=>{const t=e.target;if(t&&t.classList&&t.classList.contains('pknota'))pkSalvarNota(t)});
document.addEventListener('keydown',e=>{const t=e.target;if(!t||!t.classList||!t.classList.contains('pknota'))return;if(e.key==='Enter'){e.preventDefault();t.blur()}else if(e.key==='Escape'){t.value=PK.nota[pkKey(t.dataset.lote,t.dataset.obra)]||'';t.blur()}});
async function pkMotivo(obra,valor){return window.__pergunta?__pergunta(`Obra ${obra}: escreva o motivo da revisão. Todos os usuários vão ver esta observação.`,{titulo:valor?'Editar observação da revisão':'Colocar obra em revisão',icone:'alerta',sim:'Salvar',nao:'Cancelar',campo:{rotulo:'Observação (obrigatório)',valor:valor||'',placeholder:'Ex.: peso divergente, faltou posição, desenho errado…',obrigatorio:true,erro:'O motivo é obrigatório para colocar a obra em revisão.'}}):(window.prompt('Motivo da revisão da obra '+obra,valor||'')||'').trim()||false}
async function pkRevisar(lote,obra,on,cb){const k=pkKey(lote,obra);let obs=null;
 if(on){obs=await pkMotivo(obra,PK.obs[k]);if(!obs){if(cb)cb.checked=false;return}}
 const ant={rv:!!PK.rev[k],obs:PK.obs[k]};if(on){PK.rev[k]=1;PK.obs[k]=obs}else{delete PK.rev[k];delete PK.obs[k]}pkAtualizarNumeros();if(PK.soRevisao)pkFiltrar();
 const {error}=await SB.from('pacotes_impressao').upsert({lote,of_trecho:obra,revisao:!!on,revisao_obs:on?obs:null,revisao_em:on?new Date().toISOString():null},{onConflict:'lote,of_trecho'});
 if(error){if(ant.rv)PK.rev[k]=1;else delete PK.rev[k];if(ant.obs)PK.obs[k]=ant.obs;else delete PK.obs[k];pkAtualizarNumeros();window.__avisa?__avisa('Não consegui salvar a revisão: '+error.message):alert(error.message)}else DB.log&&DB.log('pacotes_impressao',null,on?'marcar_revisao':'tirar_revisao',{lote,obra,obs})}
async function pkEditarObs(lote,obra){const k=pkKey(lote,obra);if(!PK.rev[k])return;const obs=await pkMotivo(obra,PK.obs[k]);if(!obs||obs===PK.obs[k])return;const ant=PK.obs[k];PK.obs[k]=obs;pkAtualizarNumeros();
 const {error}=await SB.from('pacotes_impressao').upsert({lote,of_trecho:obra,revisao:true,revisao_obs:obs},{onConflict:'lote,of_trecho'});
 if(error){PK.obs[k]=ant;pkAtualizarNumeros();window.__avisa?__avisa('Não consegui salvar a observação: '+error.message):alert(error.message)}else DB.log&&DB.log('pacotes_impressao',null,'editar_obs_revisao',{lote,obra,obs})}
/* V154: coluna D (PESO LIC / LOTE) — só está validada com "OK" ou "OK / LOTE ATRIBUIDO"; vazia ou outra coisa = falta validar */
/* V337: quadro "Obras Validadas" — obras do pacote 9999 que o usuário confirmou como validadas (quadrado marcado + confirmação) */
function pkTxtValidadas(c){return`pacote ${PK_VALIDAR} · ${c.vok} de ${c.vn} ${c.vn===1?'obra validada':'obras validadas'}`}
const PK_VALIDAR='9999';  /* V159: o quadro "Obras para validar" é ligado direto no pacote 9999 (coluna A) */
function pkValida(r){const v=String(r.peso_lic||'').normalize('NFD').replace(/[\u0300-\u036f]/g,'').toUpperCase().replace(/\\/g,'/').replace(/\s+/g,'');return v==='OK'||v==='OK/LOTEATRIBUIDO'}
function pkContas(lote){const ob=lote==='TODOS'?PK.linhas.slice():PK.linhas.filter(r=>r.lote===lote),imp=ob.filter(r=>PK.marcas[pkKey(r.lote,r.of_trecho)]).length,v9=PK.linhas.filter(r=>r.lote===PK_VALIDAR),vok=v9.filter(r=>PK.marcas[pkKey(r.lote,r.of_trecho)]).length,val=v9.filter(r=>!pkValida(r)&&!PK.marcas[pkKey(r.lote,r.of_trecho)]).length;/* V337: validada pelo usuário sai de "para validar" e conta em "Obras Validadas" */
 const geral=PK.linhas.filter(r=>r.lote!=='9999'),gimp=geral.filter(r=>PK.marcas[pkKey(r.lote,r.of_trecho)]).length;
 const rvs=ob.filter(r=>PK.rev[pkKey(r.lote,r.of_trecho)]),rvimp=rvs.filter(r=>PK.marcas[pkKey(r.lote,r.of_trecho)]).length;
 return{ob,val,vok,vn:v9.length,vpct:v9.length?Math.round(vok/v9.length*100):0,rev:rvs.length,rvimp,rvpct:rvs.length?Math.round(rvimp/rvs.length*100):0,n:ob.length,imp,pend:ob.length-imp,pct:ob.length?Math.round(imp/ob.length*100):0,gn:geral.length,gimp,gpct:geral.length?Math.round(gimp/geral.length*100):0}}
/* V153: pesquisa de obra — uma ou várias (espaço, vírgula, ;) — filtra as duas listas sem perder o que foi marcado */
function pkFiltrar(){const V=$('#view');if(!V)return;const termos=String(PK.busca||'').toUpperCase().split(/[\s,;]+/).filter(Boolean),filtro=termos.length||PK.soValidar||PK.soValidadas||PK.soRevisao;let vis=0,tot=0;
 V.querySelectorAll('#pkL [data-pkobra]').forEach(el=>{const o=el.dataset.pkobra.toUpperCase(),ok=(!termos.length||termos.some(t=>o.includes(t)))&&(!PK.soValidar||(el.dataset.val==='0'&&!PK.marcas[pkKey(el.dataset.pklote,el.dataset.pkobra)]))&&(!PK.soValidadas||!!PK.marcas[pkKey(el.dataset.pklote,el.dataset.pkobra)])&&(!PK.soRevisao||!!PK.rev[pkKey(el.dataset.pklote,el.dataset.pkobra)]);el.style.display=ok?'':'none';if(el.closest('#pkL')){tot++;if(ok)vis++}});
 const txt=filtro?`${vis} de ${tot} ${tot===1?'obra':'obras'}`:`${tot} ${tot===1?'obra':'obras'}`;['pkCntL','pkCntO'].forEach(id=>{const e=document.getElementById(id);if(e)e.textContent=txt});
 let vz=V.querySelector('#pkL .pkvz');if(filtro&&!vis&&tot){if(!vz){vz=document.createElement('div');vz.className='pvz pkvz';$('#pkL',V).appendChild(vz)}vz.textContent=!termos.length?(PK.soRevisao?'Nenhuma obra para revisão.':PK.soValidadas?'Nenhuma obra validada ainda.':'Nenhuma obra para validar.'):'Nenhuma obra com "'+PK.busca+'"'+(PK.soValidar?' para validar.':PK.soRevisao?' para revisão.':'.')}else if(vz)vz.remove();
 const kv=V.querySelector('#pkValK');if(kv)kv.classList.toggle('pkon',!!PK.soValidar);const kd=V.querySelector('#pkValdK');if(kd)kd.classList.toggle('pkon',!!PK.soValidadas);const kr=V.querySelector('#pkRevK');if(kr)kr.classList.toggle('pkon',!!PK.soRevisao);pkTodosEstado()}
function pkVisiveis(){return[...document.querySelectorAll('#pkL .pkrow[data-pkobra]')].filter(el=>el.style.display!=='none')}
function pkTodosEstado(){const t=document.getElementById('pkTodos');if(!t)return;const v=pkVisiveis(),m=v.filter(el=>el.querySelector('input.pkchk').checked).length;t.checked=!!v.length&&m===v.length;t.indeterminate=m>0&&m<v.length;t.disabled=!v.length}
async function pkMarcarVarios(itens,on){if(!itens.length)return;const ant={};itens.forEach(x=>{const k=pkKey(x.lote,x.obra);ant[k]=!!PK.marcas[k];if(on)PK.marcas[k]=1;else delete PK.marcas[k]});pkAtualizarNumeros();
 const em=new Date().toISOString();let erro=null;for(let i=0;i<itens.length;i+=500){const {error}=await SB.from('pacotes_impressao').upsert(itens.slice(i,i+500).map(x=>({lote:x.lote,of_trecho:x.obra,impresso:!!on,em})),{onConflict:'lote,of_trecho'});if(error){erro=error;break}}
 if(erro){Object.entries(ant).forEach(([k,v])=>{if(v)PK.marcas[k]=1;else delete PK.marcas[k]});pkAtualizarNumeros();window.__avisa?__avisa('Não consegui salvar a marcação: '+erro.message):alert(erro.message)}
 else DB.log&&DB.log('pacotes_impressao',null,on?'marcar_todos_impresso':'desmarcar_todos_impresso',{qtd:itens.length})}
document.addEventListener('input',e=>{if(e.target&&e.target.id==='pkBusca'){PK.busca=e.target.value;pkFiltrar()}});
function pkAtualizarNumeros(){const V=$('#view'),l=pkLoteAtual();if(!V||!l||!$('#pkPct',V))return;if(PK.soValidar||PK.soValidadas)setTimeout(pkFiltrar,0);/* V338: validou/desvalidou com filtro aberto → a lista se ajusta */const c=pkContas(l);
 $('#pkPct',V).textContent=c.pct+'%';$('#pkPctS',V).textContent=`${c.imp} de ${c.n} ${c.n===1?'obra impressa':'obras impressas'}`;$('#pkPctB',V).style.width=c.pct+'%';
 $('#pkTot',V).textContent=nf(c.gimp);$('#pkTotS',V).textContent=`${c.gpct}% de ${nf(c.gn)} obras (todos os pacotes)`;$('#pkTotB',V).style.width=c.gpct+'%';
 const pr=$('#pkRev',V);if(pr)pr.textContent=c.rev;const rp=$('#pkRvPct',V);if(rp){rp.textContent=nf(c.vok);$('#pkRvPctS',V).textContent=pkTxtValidadas(c);$('#pkRvB',V).style.width=c.vpct+'%'}const pv=$('#pkVal',V);if(pv)pv.textContent=c.val;
 V.querySelectorAll('[data-pkobra]').forEach(el=>{const on=!!PK.marcas[pkKey(el.dataset.pklote||l,el.dataset.pkobra)];el.classList.toggle('on',on);const ch=el.querySelector('.pkimp');if(ch){ch.textContent=on?((el.dataset.pklote||l)===PK_VALIDAR?'Validada':'Impressa'):'Pendente';/* V355: Validada só no pacote 9999 (Obras para validar / Validadas); pacotes normais = Impressa */ch.className='pkchip pkimp '+(on?'c-imp':'c-pen')}/* V358: Status mostra Entregue quando marcada como impressa (pacotes normais) */const sc=el.querySelector('.pkstc');if(sc){if(on&&(el.dataset.pklote||l)!==PK_VALIDAR)sc.innerHTML='<span class="pkchip pkent c-imp" title="Marcada como impressa pelo usuário — registro de entrega">Entregue</span>';else sc.textContent=sc.dataset.st||'—'}/* V335: Peso LIC sem OK → "Validada" ao marcar o quadrado */const vc=el.querySelector('.pkvchip');if(vc){vc.textContent=on?'Validada':(vc.dataset.v||'Validar');vc.className='pkchip pkvchip '+(on?'c-imp':'c-val');vc.title=on?'Validada pelo usuário (quadrado marcado)':'Coluna D sem OK — falta validar'}const cb=el.querySelector('input.pkchk');if(cb)cb.checked=on;const rv=!!PK.rev[pkKey(el.dataset.pklote||l,el.dataset.pkobra)];el.classList.toggle('rv',rv);const rb=el.querySelector('input.pkrev');if(rb)rb.checked=rv;const rt=el.querySelector('.pkrevt');if(rt)rt.textContent=rv?'Em revisão':'Revisão';const oc=el.querySelector('.pkobsrv');if(oc){const tx=rv?(PK.obs[pkKey(el.dataset.pklote||l,el.dataset.pkobra)]||''):'';oc.innerHTML=tx?`<button type="button" class="pkobsb" data-pk="obs" title="Motivo da revisão: ${esc(tx)} — clique para editar">⚠</button>`:''}});pkTodosEstado()}
function home(){pkIniciar();const lote=pkLoteAtual(),c=lote?pkContas(lote):{ob:[],val:0,rev:0,rvimp:0,rvpct:0,n:0,imp:0,pend:0,pct:0,gn:0,gimp:0,gpct:0},ls=pkLotes();
 const kp=(t,v,s,cor,x='',ids={})=>`<div class="k" style="--c:${cor}"><small>${t}</small><div class="v"${ids.v?` id="${ids.v}"`:''}>${v}</div>${x}<small${ids.s?` id="${ids.s}"`:''}>${s}</small></div>`;
 const bar=(id,p,cor)=>`<div class="bar" style="--c:${cor}"><i id="${id}" style="width:${p}%"></i></div>`;
 const sel=`<select id="pkLote" class="pksel" aria-label="Filtrar pacote (coluna LOTE)"><option value="TODOS"${lote==='TODOS'?' selected':''}>TODOS</option>${ls.map(l=>`<option value="${esc(l)}"${l===lote?' selected':''}>${esc(l)}</option>`).join('')}</select>`;
 const cardPac=`<div class="k" style="--c:#2b8cff"><small>Pacote atual</small><div class="pkpac"><div class="v">${lote?esc(lote==='TODOS'?'Todos':lote):'—'}</div>${ls.length?sel:''}</div><small>${!ls.length?'nenhum pacote lido ainda':lote==='TODOS'?'mostrando as obras de todos os pacotes':'filtre o pacote para ver as obras dele'}</small></div>`;
 const L=kp('% Porcentagem impresso',c.pct+'%',`${c.imp} de ${c.n} ${c.n===1?'obra impressa':'obras impressas'}`,'#22c55e',bar('pkPctB',c.pct,'#22c55e'),{v:'pkPct',s:'pkPctS'})+kp('Total já realizados',nf(c.gimp),`${c.gpct}% de ${nf(c.gn)} obras (todos os pacotes)`,'#8b5cf6',bar('pkTotB',c.gpct,'#8b5cf6'),{v:'pkTot',s:'pkTotS'});
 const R=`<button type="button" class="k pkvalk${PK.soValidadas?' pkon':''}" id="pkValdK" data-pk="validadas" style="--c:#38bdf8" title="Clique para abrir o pacote 9999 só com as obras já validadas"><small>Obras Validadas</small><div class="v" id="pkRvPct">${nf(c.vok)}</div>${bar('pkRvB',c.vpct,'#38bdf8')}<small id="pkRvPctS">${pkTxtValidadas(c)}</small></button>`+`<button type="button" class="k pkvalk pkrevk${PK.soRevisao?' pkon':''}" id="pkRevK" data-pk="revisao" style="--c:#ef4444" title="Clique para ver só as obras marcadas para revisão"><small>Obras para revisão</small><div class="v" id="pkRev">${c.rev}</div><small>marcadas pelo usuário na coluna Revisão</small></button>`+`<button type="button" class="k pkvalk${PK.soValidar?' pkon':''}" id="pkValK" data-pk="validar" style="--c:#f59e0b" title="Clique para abrir o pacote 9999 só com as obras que faltam validar (coluna D da planilha)"><small>Obras para validar</small><div class="v" id="pkVal">${c.val}</div><small>pacote 9999 · falta OK na coluna D (Peso LIC / lote)</small></button>`;
 const marc=c.ob.map(r=>{const k=pkKey(r.lote,r.of_trecho),on=!!PK.marcas[k],rv=!!PK.rev[k];return`<div class="pkrow${on?' on':''}${rv?' rv':''}" data-pkobra="${esc(r.of_trecho)}" data-pklote="${esc(r.lote)}" data-val="${pkValida(r)?1:0}"><label class="pkck" title="Marcar como impressa"><input type="checkbox" class="pkchk" data-lote="${esc(r.lote)}" data-obra="${esc(r.of_trecho)}"${on?' checked':''} aria-label="Impressa ${esc(r.of_trecho)}"></label><span class="pcode">${esc(r.of_trecho)}${lote==='TODOS'?`<span class="pklt">${esc(r.lote)}</span>`:''}${r.lote_orig?`<span class="pkde" title="Lote original na planilha: ${esc(r.lote_orig)}">veio do ${esc(r.lote_orig)}</span>`:''}</span><span>${esc(r.ano_semana||'—')}</span><span class="pkpeso">${pkValida(r)?esc(r.peso_lic):`<span class="pkchip pkvchip ${on?'c-imp':'c-val'}" data-v="${esc(r.peso_lic||'Validar')}" title="${on?'Validada pelo usuário (quadrado marcado)':'Coluna D sem OK — falta validar'}">${on?'Validada':esc(r.peso_lic||'Validar')}</span>`}</span><span class="pkobs"><input type="text" class="pknota" maxlength="200" data-lote="${esc(r.lote)}" data-obra="${esc(r.of_trecho)}" value="${esc(PK.nota[k]||'')}" placeholder="Escrever observação…" title="${esc(PK.nota[k]||'Observação do sistema (não altera a planilha). Enter ou clicar fora salva.')}" spellcheck="false" autocomplete="off" aria-label="Observação ${esc(r.of_trecho)}"><span class="pkobsrv">${rv&&PK.obs[k]?`<button type="button" class="pkobsb" data-pk="obs" title="Motivo da revisão: ${esc(PK.obs[k])} — clique para editar">⚠</button>`:''}</span></span><span class="num">${pkNum(r.kg_prep)}</span><span class="num">${pkNum(r.kg_nprep)}</span><span>${esc(r.data_inicio||'—')}</span><span class="pkstc" data-st="${esc(r.status||'')}">${on&&r.lote!==PK_VALIDAR?'<span class="pkchip pkent c-imp" title="Marcada como impressa pelo usuário — registro de entrega">Entregue</span>':esc(r.status||'—')}</span><span><span class="pkchip pkimp ${on?'c-imp':'c-pen'}">${on?(r.lote===PK_VALIDAR?'Validada':'Impressa'):'Pendente'}</span></span><label class="pkrv" title="Marcar esta obra para revisão (quando tiver algum erro)"><input type="checkbox" class="pkrev" data-lote="${esc(r.lote)}" data-obra="${esc(r.of_trecho)}"${rv?' checked':''}><span class="pkrevt">${rv?'Em revisão':'Revisão'}</span></label></div>`}).join('')||`<div class="pvz">${ls.length?'Nenhuma obra neste pacote.':'Os pacotes aparecem aqui quando a planilha de controle for ligada.'}</div>`;
 const nomeArq=(PK.caminho||(PK.meta&&PK.meta.arquivo)||'').split(/[\\/]/).pop();
 const faixa=PY_LOCAL&&!PK.caminho&&PK.ok?`<div class="pkcfg"><b>Ligar a planilha de pacotes:</b> escolha a <i>PLANILHA DE CONTROLE DE PACOTES ENTREGUES</i> no drive do PPCPM. O sistema lê ela sozinho a cada minuto. <button type="button" class="btn" data-pk="plan">Escolher planilha…</button></div>`
  :`<div class="pkinfo">${PK.erro?`<span class="pkerr">⚠ ${esc(PK.erro)}</span>`:''}${nomeArq?`<span>Planilha: <b>${esc(nomeArq)}</b> · aba LIBERAÇÃO DE PCTS${PK.meta&&PK.meta.em?' · lida '+hm(PK.meta.em):''}</span>`:'<span>Carregando pacotes…</span>'}${PY_LOCAL?'<button type="button" class="pklink" data-pk="plan">trocar planilha</button><button type="button" class="pklink" data-pk="ler">ler agora</button>':''}</div>`;
 return`<div class="prh"><h2 class="up" style="text-align:center">Visão geral do dia</h2><div class="prr"><button type="button" class="pgreset" data-pk="${PY_LOCAL?'zerar':'ler'}" title="${PY_LOCAL?'Zerar a tela inicial para colocar uma planilha nova (novos lotes)':'Ler os pacotes de novo agora'}"><svg viewBox="0 0 24 24" aria-hidden="true"><path d="M20 12a8 8 0 1 1-2.34-5.66"/><path d="M20 4v5h-5"/></svg>Atualizar</button><span class="onl${NET==='ok'?'':' '+NET}" role="status"><i></i>${NETTXT[NET]}</span></div></div><div class="hw">${faixa}<div class="kg pk6">${cardPac}${L}${R}</div>
 <section class="pcc pkpcc"><div class="pch"><h3>Pacote para revisão</h3><span class="pcnt" id="pkCntL">${c.n} ${c.n===1?'obra':'obras'}</span><label class="pkbusca" title="Digite uma ou várias obras (separe por espaço, vírgula ou ;)"><svg viewBox="0 0 24 24" aria-hidden="true"><circle cx="11" cy="11" r="7"/><path d="M20 20l-4-4"/></svg><input type="search" id="pkBusca" placeholder="Pesquisar obra" autocomplete="off" spellcheck="false" value="${esc(PK.busca||'')}" aria-label="Pesquisar obra"></label><button type="button" class="pkaltb" data-pk="alt" title="Abre numa janela própria (dá para levar para a segunda tela): mudar obras de um pacote para outro lote"><svg viewBox="0 0 24 24" aria-hidden="true"><path d="M7 7h13l-4-4M17 17H4l4 4"/></svg>Alteração de LOTE</button><button type="button" class="pkaltb" data-pk="adc" title="A.D.C LOTE: adicionar as obras do lote direto pelo sistema (grava na planilha de controle de pacotes; KG PREP / ÑPREP vêm da validação de peso)"><svg viewBox="0 0 24 24" aria-hidden="true"><path d="M12 5v14M5 12h14"/><rect x="3" y="3" width="18" height="18" rx="2"/></svg>A.D.C LOTE</button>${PK.soValidar?`<button type="button" class="pkaltb pknotas" data-pk="notas" title="Abrir o Bloco de notas do sistema (janela própria — dá para levar para a segunda tela)"><svg viewBox="0 0 24 24" aria-hidden="true"><rect x="5" y="3" width="14" height="18" rx="2"/><path d="M9 3v2M12 3v2M15 3v2M8.5 10h7M8.5 13.5h7M8.5 17h4.5"/></svg>Blocos de notas</button>`:''}<span class="phint">${lote==='TODOS'?'obras de todos os pacotes':'obras listadas no pacote '+(lote?esc(lote):'')} · marque as impressas e as que precisam de revisão</span></div>
 <div class="pklist" id="pkL"><div class="pkrow pth"><label class="pkall" title="Marcar ou desmarcar todas as obras da lista como impressas"><input type="checkbox" id="pkTodos" aria-label="Selecionar todos">Selecionar todos</label><span>OF-trecho</span><span>Ano - semana</span><span>Peso LIC / lote</span><span>Observação</span><span class="num">Qtd kg prep</span><span class="num">Qtd kg ñprep</span><span>Início Artia</span><span>Status</span><span>Impressão</span><span>Revisão</span></div>${marc}</div></section>
 </div>`}
(function(){const st=document.createElement('style');st.textContent=`
.hw .pkaltb{display:inline-flex;align-items:center;gap:7px;height:34px;padding:0 14px;border:1px solid #0b3d91;border-radius:8px;background:#0b3d91;color:#fff;font:600 13px 'Segoe UI',Arial,Helvetica,sans-serif;cursor:pointer;box-shadow:0 1px 3px rgba(11,61,145,.3)}
.hw .pkaltb:hover{background:#082e6e}
.hw .pknotas{background:#5f6b7a;border-color:#5f6b7a}.hw .pknotas:hover{background:#4c5664}.hw .pkaltb svg,.pkalt-t svg{width:16px;height:16px;fill:none;stroke:currentColor;stroke-width:2.2;stroke-linecap:round;stroke-linejoin:round}
.pkde{display:inline-flex;align-items:center;gap:6px;margin-left:8px;padding:1px 8px 1px 6px;border:1px solid #d5dbe4;border-radius:3px;background:#fff;color:#1c2a38;font:600 11.5px 'Segoe UI',Arial,Helvetica,sans-serif;vertical-align:1px;white-space:nowrap}
.pkde::before{content:'';width:9px;height:9px;border-radius:50%;flex:none;background:#2563eb;box-shadow:0 0 0 2.5px #bfdbfe}
.pkalt-fundo{position:fixed;inset:0;z-index:2147482000;background:rgba(20,30,50,.45);display:flex;align-items:center;justify-content:center;padding:18px}
.pkalt{width:min(1500px,96vw);height:min(860px,92vh);display:flex;flex-direction:column;background:#fff;color:#000;border:1.5px solid #000;border-top:6px solid #0b3d91;border-radius:10px;box-shadow:0 12px 32px rgba(0,0,0,.25);font-family:'Segoe UI',Roboto,Arial,sans-serif;overflow:hidden}
.pkalt-t{display:flex;align-items:center;gap:10px;padding:12px 16px;border-bottom:1px solid #e3e8ef;cursor:move;user-select:none}.pkalt-t svg{color:#0b3d91;width:20px;height:20px}
.pkalt-t b{font-size:18px;font-weight:600}.pkalt-t span{color:#5a6b7c;font-size:13px}
.pkalt-x{margin-left:auto;border:1px solid #c5cfdd;background:#fff;border-radius:6px;width:32px;height:32px;cursor:pointer;font-size:15px;color:#000}.pkalt-x:hover{background:#f1f4f8}
.pkalt-c{flex:1;display:grid;grid-template-columns:210px minmax(0,1fr);min-height:0}
.pkalt-l{border-right:1px solid #e3e8ef;padding:12px;display:flex;flex-direction:column;gap:8px;min-height:0;background:#f6f8fb}
.pkalt-lb{font-size:12px;font-weight:700;color:#5a6b7c;text-transform:uppercase;letter-spacing:.4px}
.pkalt-l input{height:32px;border:1px solid #c5cfdd;border-radius:6px;padding:0 9px;font:14px 'Segoe UI',Arial,sans-serif;color:#000;background:#fff;color-scheme:light}
.pkalt-ll{flex:1;overflow:auto;display:flex;flex-direction:column;gap:4px}
.pkalt-li{display:flex;align-items:center;justify-content:space-between;gap:8px;border:1px solid transparent;background:none;border-radius:7px;padding:7px 10px;cursor:pointer;font:inherit;color:#1c2a38;text-align:left}
.pkalt-li:hover{background:#e7edf6}.pkalt-li.on{background:#5f6b7a;color:#fff;font-weight:700}.pkalt-li b{font-size:15px}.pkalt-li small{font-size:11.5px;opacity:.8}
.pkalt-r{display:flex;flex-direction:column;min-height:0;min-width:0}
.pkalt-rh{display:flex;align-items:center;gap:10px;padding:10px 14px;border-bottom:1px solid #e3e8ef;flex-wrap:wrap}.pkalt-rh h4{margin:0;font-size:16px;font-weight:600}
.pkalt-rh .pcnt{background:#eef2f7;border-radius:999px;padding:2px 10px;font-size:12.5px;font-weight:700}
.pkalt .pkbusca{display:flex;align-items:center;gap:8px;width:280px;height:32px;padding:0 10px;border:1px solid #c5cfdd;border-radius:8px;background:#fff;color:#5a6b7c}
.pkalt .pkbusca svg{width:15px;height:15px;fill:none;stroke:currentColor;stroke-width:2.3;stroke-linecap:round}
.pkalt .pkbusca input{flex:1;border:0;outline:0;background:transparent;font:600 13px 'Segoe UI',Arial,sans-serif;color:#000;color-scheme:light}
.pkalt .pkbusca input::placeholder{text-transform:uppercase;letter-spacing:.5px;font-size:12px;color:#7b8794}
.pkalt-so{display:inline-flex;align-items:center;gap:7px;margin-left:auto;padding:5px 11px 5px 9px;border:1px solid #d5dbe4;border-radius:3px;background:#fff;color:#5a6b7c;font:700 12.5px 'Segoe UI',Arial,Helvetica,sans-serif;cursor:pointer;user-select:none}
.pkalt-so:hover{border-color:#aab4c2}.pkalt-so input{accent-color:#0b3d91;width:15px;height:15px;margin:0;cursor:pointer;color-scheme:light}
.pkalt-so:has(input:checked){background:#dc2626;border-color:#dc2626;color:#fff}
.pkalt-tb{flex:1;overflow:auto}
.pkalt-row{display:grid;grid-template-columns:130px minmax(190px,1.3fr) minmax(100px,.75fr) minmax(130px,1.1fr) minmax(140px,1.4fr) minmax(80px,.75fr) minmax(80px,.75fr) minmax(80px,.75fr) minmax(60px,.6fr) 96px 100px;gap:10px;align-items:center;padding:7px 14px;border-bottom:1px solid #edf0f3;font-size:13px;color:#1c2a38;min-width:1250px;cursor:pointer}
.pkalt-row > span{min-width:0;overflow:hidden;text-overflow:ellipsis;white-space:nowrap}.pkalt-row .num{text-align:right}.pkalt-row .pcode{font-family:Consolas,monospace;font-weight:700;overflow:visible}
.pkalt-row.pth{position:sticky;top:0;z-index:1;background:#5f6b7a;font-size:12.5px;font-weight:700;color:#fff;cursor:default;border-bottom:0;padding-top:9px;padding-bottom:9px}
.pkalt-row.pth > *{position:relative;overflow:visible}
.pkalt-row.pth > *:not(:first-child)::before{content:'';position:absolute;left:-5px;top:-9px;bottom:-9px;width:1px;background:#fff}
.pkalt-row.pth .pkall{color:#fff}
.pkalt-row.pth input{accent-color:#fff}
.pkalt-row input{width:16px;height:16px;accent-color:#0b3d91;color-scheme:light;cursor:pointer;margin:0}
.pkalt-row:not(.pth):hover{background:#eef4fb}.pkalt-row.sel{background:#dbe8fb}.pkalt-row.rv{box-shadow:inset 4px 0 0 #dc2626}
.pkalt-row .pkall{display:flex;align-items:center;gap:7px;white-space:nowrap;cursor:pointer;color:#1c2a38}
.pkalt-row .pkchip{display:inline-block;padding:2px 9px;border-radius:999px;font-size:11.5px;font-weight:700}
.pkalt .c-imp{background:#dcf5e3;color:#15803d;border-radius:3px!important}.pkalt .c-pen{background:#fff1d6;color:#b45309;border-radius:3px!important}.pkalt .c-val{background:#fde7c7;color:#a85a00}.pkalt .c-rev{background:#dc2626;color:#fff;border-radius:3px!important}
.pkalt-row .pkobst{color:#991b1b;font-weight:600}
.pkalt-v{padding:26px;text-align:center;color:#5a6b7c}
.pkalt-p{display:flex;align-items:center;gap:12px;padding:12px 16px;border-top:1px solid #e3e8ef;background:#f6f8fb;flex-wrap:wrap}
.pkalt-p #altSel{font-weight:700;margin-right:auto}
.pkalt-p #altSel.pkalt-msg{color:#15803d}
.pkalt-p label{display:flex;align-items:center;gap:8px;font-size:14px;font-weight:600}
.pkalt-p input{width:120px;height:36px;border:1px solid #c5cfdd;border-radius:6px;padding:0 10px;font:600 15px 'Segoe UI',Arial,sans-serif;color:#000;background:#fff;color-scheme:light}
.pkalt-p input:focus{outline:0;border-color:#0b3d91;box-shadow:0 0 0 3px rgba(11,61,145,.15)}
.pkalt-ok,.pkalt-no{font:600 14px 'Segoe UI',Arial,sans-serif;padding:9px 18px;border-radius:6px;cursor:pointer}
.pkalt-ok{background:#5f6b7a;border:1px solid #5f6b7a;color:#fff;font-weight:700}.pkalt-ok:hover{background:#4c5664}.pkalt-ok:disabled{opacity:.45;cursor:not-allowed}
.pkalt-no{background:#fff;border:1px solid #c5cfdd;color:#000}.pkalt-no:hover{background:#f1f4f8}
/* V184: Alteração de LOTE / Blocos de notas acompanham o tema do sistema (escuro ou claro) */
html[data-theme=dark] .pkalt,html[data-theme=dark] .pkalt.pkalt-win{background:#0f1626;color:#e5e9f0;border-color:#000;border-top-color:#0b3d91}
html[data-theme=dark] .pkalt-t{border-color:#26314a}html[data-theme=dark] .pkalt-t span{color:#9aa6b8}html[data-theme=dark] .pkalt-t svg{color:#7aa7ff}html[data-theme=dark] .pkalt-x{background:#162033;border-color:#33405c;color:#e5e9f0}
html[data-theme=dark] .pkalt-l{background:#0b1120;border-color:#26314a}html[data-theme=dark] .pkalt-lb{color:#9aa6b8}
html[data-theme=dark] .pkalt-l input,html[data-theme=dark] .pkalt-p input,html[data-theme=dark] .pkalt .pkbusca{background:#0b1120!important;border-color:#33405c!important;color:#e5e9f0!important;color-scheme:dark}
html[data-theme=dark] .pkalt .pkbusca input{color:#e5e9f0;color-scheme:dark}
html[data-theme=dark] .pkalt-li{color:#c9d2e0}html[data-theme=dark] .pkalt-li:hover{background:#1c2740}html[data-theme=dark] .pkalt-li.on{background:#5f6b7a;color:#fff}
html[data-theme=dark] .pkalt-rh{border-color:#26314a}html[data-theme=dark] .pkalt-rh .pcnt{background:#1c2740;color:#e5e9f0}
html[data-theme=dark] .pkalt-row{color:#e5e9f0;border-color:#1f2a40}html[data-theme=dark] .pkalt-row:not(.pth):hover{background:#16223a}html[data-theme=dark] .pkalt-row.sel{background:#1d3157}
html[data-theme=dark] .pkalt-row .pkall{color:#fff}html[data-theme=dark] .pkalt-row .pkobst{color:#fca5a5}html[data-theme=dark] .pkalt-v{color:#9aa6b8}
html[data-theme=dark] .pkalt .pkchip{background:#162033!important;border-color:#33405c!important;color:#e5e9f0!important}
html[data-theme=dark] .pkde{background:#162033;border-color:#33405c;color:#e5e9f0}
html[data-theme=dark] .pkalt-so{background:#162033;border-color:#33405c;color:#c9d2e0}
html[data-theme=dark] .pkalt-p{background:#0b1120;border-color:#26314a}html[data-theme=dark] .pkalt-p label{color:#e5e9f0}
html[data-theme=dark] .pkalt-no{background:#162033;border-color:#33405c;color:#e5e9f0}html[data-theme=dark] .pkalt-no:hover{background:#1c2740}
html[data-theme=dark] .pkalt-win{color-scheme:dark}html[data-theme=dark] body:has(.pkalt-win){background:#0f1626!important}
/* V241: Alteração de LOTE no padrão do sistema (quadros cinza com faixa de título, tabela clara, selos com ícone) — igual no tema claro e escuro */
html .pkalt:not(#zz),html .pkalt.pkalt-win:not(#zz){background:#e6eaef!important;color:#000!important;border:1px solid #545659!important;border-top:3px solid #0b3d91!important;color-scheme:light}
html body:has(.pkalt-win){background:#e6eaef!important}
html .pkalt .pkalt-t:not(#zz){background:linear-gradient(#d7dce3,#c2c9d3)!important;border-bottom:1px solid #aab2bd!important}html .pkalt .pkalt-t b{color:#000!important;font-weight:700!important}html .pkalt .pkalt-t span:not(#zz){color:#374151!important}html .pkalt .pkalt-t svg:not(#zz){color:#0b3d91!important;stroke:#0b3d91}
html .pkalt .pkalt-x:not(#zz){background:linear-gradient(#e3e8ee,#cdd4de)!important;border:1px solid #98a3b3!important;color:#000!important;border-radius:4px!important}
html .pkalt .pkalt-c:not(#zz){gap:10px;padding:10px;background:transparent!important}
html .pkalt .pkalt-l:not(#zz),html .pkalt .pkalt-r:not(#zz){background:#eef1f5!important;border:1px solid #98a3b3!important;border-radius:4px;overflow:hidden;padding:0!important;gap:0!important}
html .pkalt .pkalt-lb:not(#zz){display:block;padding:11px 12px;background:linear-gradient(#d7dce3,#c2c9d3);border-bottom:1px solid #aab2bd;color:#000!important;font-size:14px;text-transform:none;letter-spacing:0}
html .pkalt .pkalt-l input:not(#zz){margin:8px;height:32px;background:linear-gradient(#f3f5f8,#e6eaf0)!important;border:1px solid #98a3b3!important;border-radius:4px!important;color:#000!important;font-weight:600}
html .pkalt .pkalt-ll:not(#zz){padding:0 8px 8px;gap:2px}
html .pkalt .pkalt-li:not(#zz){color:#000!important;background:transparent!important;border-radius:4px}html .pkalt .pkalt-li b{font-weight:800}html .pkalt .pkalt-li small{color:#4b5563!important}
html .pkalt .pkalt-li:not(#zz):hover{background:#d9dee5!important}html .pkalt .pkalt-li.on:not(#zz){background:linear-gradient(#c2cad5,#aeb8c5)!important;border-color:#5f6b7a!important;color:#000!important}
html .pkalt .pkalt-rh:not(#zz){background:linear-gradient(#aab2bd,#aab2bd) 0 52px/100% 1px no-repeat,linear-gradient(#d7dce3,#c2c9d3) 0 0/100% 52px no-repeat,#eef1f5!important;border:0!important;padding:10px 12px 12px!important;row-gap:10px}html .pkalt .pkalt-row:not(.rv) .pkobst:not(#zz){color:#6b7280!important;font-weight:400}
html .pkalt .pkalt-rh h4{color:#000!important;order:1}html .pkalt .pkalt-rh .pcnt:not(#zz){order:2;background:#fff!important;border:1px solid #98a3b3;color:#000!important}html .pkalt .pkalt-so:not(#zz){order:3}
html .pkalt .pkalt-rh::after{content:'';order:9;flex-basis:100%;height:0}html .pkalt .pkalt-rh .pkbusca:not(#zz){order:10;width:280px;background:linear-gradient(#f3f5f8,#e6eaf0)!important;border:1px solid #98a3b3!important;border-radius:4px!important;color:#000!important}
html .pkalt .pkalt .pkbusca input,html .pkalt .pkbusca input:not(#zz){color:#000!important;color-scheme:light}
html .pkalt .pkalt-so:not(#zz){background:linear-gradient(#e3e8ee,#cdd4de)!important;border:1px solid #98a3b3!important;color:#000!important;font-weight:700;border-radius:4px!important}html .pkalt .pkalt-so:has(input:checked):not(#zz){background:#dc2626!important;border-color:#b91c1c!important;color:#fff!important}
html .pkalt .pkalt-tb:not(#zz){margin:0 10px 10px;background:#fff;border:1px solid #c5cbd6;border-radius:4px}
html .pkalt .pkalt-row.pth:not(#zz){background:linear-gradient(#e3e8ee,#cdd4de)!important;color:#000!important;border-bottom:1px solid #98a3b3!important}html .pkalt .pkalt-row.pth *:not(#zz){color:#000!important}
html .pkalt .pkalt-row.pth > *:not(:first-child)::before{background:#98a3b3!important}
html .pkalt .pkalt-row:not(#zz){color:#000!important;border-color:#e3e8ef!important;background:#fff}html .pkalt .pkalt-row:not(.pth):nth-child(odd):not(#zz){background:#f6f7f9}
html .pkalt .pkalt-row:not(.pth):hover:not(#zz){background:#eef4fb!important}html .pkalt .pkalt-row.sel:not(#zz){background:#dbe8fb!important}
html .pkalt .pkalt-row:not(.pth):has(.c-imp):not(#zz){box-shadow:inset 4px 0 0 #1e9e4a}html .pkalt .pkalt-row:not(.pth):has(.c-val):not(#zz){box-shadow:inset 4px 0 0 #ea580c}html .pkalt .pkalt-row.rv:not(#zz){box-shadow:inset 4px 0 0 #dc2626!important}
html .pkalt .pkalt-row input:not(#zz){accent-color:#0b3d91;color-scheme:light}html .pkalt .pkalt-row .pkall:not(#zz){color:#000!important}html .pkalt .pkalt-row .pkobst:not(#zz){color:#991b1b!important}
html .pkalt .pkchip:not(#zz){display:inline-flex!important;align-items:center;gap:5px;border-radius:999px!important;padding:3px 10px!important;font-weight:700!important;border:0!important}
html .pkalt .pkchip:not(#zz)::before{content:'';width:13px;height:13px;flex:none;background:currentColor;-webkit-mask:var(--ic) center/contain no-repeat;mask:var(--ic) center/contain no-repeat}
html .pkalt .pkchip.c-val:not(#zz){background:#fde4d8!important;color:#c2410c!important;--ic:url("data:image/svg+xml,%3Csvg xmlns='http://www.w3.org/2000/svg' viewBox='0 0 24 24' fill='none' stroke='black' stroke-width='2.4' stroke-linecap='round' stroke-linejoin='round'%3E%3Cpath d='M12 3 2 20h20z'/%3E%3Cpath d='M12 10v4M12 17h.01'/%3E%3C/svg%3E")}
html .pkalt .pkchip.c-imp:not(#zz){background:#dcf5e3!important;color:#15803d!important;--ic:url("data:image/svg+xml,%3Csvg xmlns='http://www.w3.org/2000/svg' viewBox='0 0 24 24' fill='none' stroke='black' stroke-width='2.4' stroke-linecap='round' stroke-linejoin='round'%3E%3Ccircle cx='12' cy='12' r='9'/%3E%3Cpath d='m8 12 3 3 5-6'/%3E%3C/svg%3E")}
html .pkalt .pkchip.c-pen:not(#zz){background:#fdecc8!important;color:#b45309!important;--ic:url("data:image/svg+xml,%3Csvg xmlns='http://www.w3.org/2000/svg' viewBox='0 0 24 24' fill='none' stroke='black' stroke-width='2.4' stroke-linecap='round' stroke-linejoin='round'%3E%3Ccircle cx='12' cy='12' r='9'/%3E%3Cpath d='M12 7v5l3 2'/%3E%3C/svg%3E")}
html .pkalt .pkchip.c-rev:not(#zz){background:#fde2e2!important;color:#b91c1c!important;--ic:url("data:image/svg+xml,%3Csvg xmlns='http://www.w3.org/2000/svg' viewBox='0 0 24 24' fill='none' stroke='black' stroke-width='2.4' stroke-linecap='round' stroke-linejoin='round'%3E%3Cpath d='M12 3 2 20h20z'/%3E%3Cpath d='M12 10v4M12 17h.01'/%3E%3C/svg%3E")}
html .pkalt .pkde:not(#zz){background:#fff!important;border-color:#98a3b3!important;color:#000!important}html .pkalt .pkalt-v:not(#zz){color:#374151!important}
html .pkalt .pkalt-p:not(#zz){margin:0 10px 10px;background:linear-gradient(#d7dce3,#c2c9d3)!important;border:1px solid #98a3b3!important;border-radius:4px}html .pkalt .pkalt-p label:not(#zz),html .pkalt .pkalt-p #altSel:not(#zz){color:#000!important}
html .pkalt .pkalt-p input:not(#zz){background:linear-gradient(#f3f5f8,#e6eaf0)!important;border:1px solid #98a3b3!important;border-radius:4px!important;color:#000!important;color-scheme:light}html .pkalt .pkalt-p input:focus:not(#zz){background:#fff!important;border-color:#5f6b7a!important}
html .pkalt .pkalt-ok:not(#zz),html .pkalt .pkalt-no:not(#zz){display:inline-flex;align-items:center;gap:6px;background:linear-gradient(#e3e8ee,#cdd4de)!important;border:1px solid #98a3b3!important;color:#000!important;font-weight:700!important;border-radius:4px!important;box-shadow:0 1px 1px rgba(16,24,40,.08)}
html .pkalt .pkalt-ok:not(#zz):hover:not(:disabled),html .pkalt .pkalt-no:not(#zz):hover{background:linear-gradient(#d9dfe7,#c2cad5)!important;border-color:#808c9e!important}html .pkalt .pkalt-ok:disabled:not(#zz){opacity:.5}
html .pkalt .pkalt-ok svg,html .pkalt .pkalt-no svg{stroke:#000}
/* V242: Impressão (Impressa / Pendente) no mesmo modelo da Tela inicial — selo branco com bolinha colorida */
html .pkalt .pkchip.c-imp:not(#zz),html .pkalt .pkchip.c-pen:not(#zz){gap:7px;padding:2px 10px 2px 7px!important;border:1px solid #d5dbe4!important;border-radius:3px!important;background:#fff!important;color:#1c2a38!important;font-weight:600!important}html .pkalt .pkchip.c-imp:not(#zz)::before,html .pkalt .pkchip.c-pen:not(#zz)::before{width:10px;height:10px;border-radius:50%;-webkit-mask:none;mask:none;background:var(--pd)!important;box-shadow:0 0 0 2.5px var(--pr)}html .pkalt .pkchip.c-imp:not(#zz){--pd:#16a34a;--pr:#bbf7d0}html .pkalt .pkchip.c-pen:not(#zz){--pd:#f59e0b;--pr:#fde68a}
/* V243: tabela da Alteração de LOTE cabe na janela (sem barra de rolagem para o lado) */
html .pkalt .pkalt-row:not(#zz){grid-template-columns:118px minmax(105px,1fr) minmax(80px,.7fr) minmax(95px,1fr) minmax(90px,1.2fr) minmax(70px,.7fr) minmax(70px,.7fr) minmax(70px,.7fr) minmax(50px,.5fr) 104px 100px;gap:8px;min-width:0;padding-left:10px;padding-right:10px}html .pkalt .pkalt-tb:not(#zz){overflow-x:hidden;overflow-y:auto}html .pkalt .pkalt-c:not(#zz){grid-template-columns:200px minmax(0,1fr)}
/* V243: Alteração de LOTE — todas as colunas cabem na janela, sem barras de rolagem aparecendo */
html .pkalt .pkalt-row:not(#zz){grid-template-columns:118px minmax(108px,1.2fr) minmax(78px,.7fr) minmax(96px,1fr) minmax(88px,1.2fr) minmax(70px,.7fr) minmax(76px,.7fr) minmax(70px,.7fr) minmax(50px,.5fr) 100px 96px;gap:8px;min-width:0;padding:7px 12px}html .pkalt .pkalt-tb:not(#zz),html .pkalt .pkalt-ll:not(#zz){scrollbar-width:none}html .pkalt .pkalt-tb::-webkit-scrollbar,html .pkalt .pkalt-ll::-webkit-scrollbar{display:none}html .pkalt .pkalt-tb:not(#zz){overflow-x:hidden}
.hw .kg.pk6{display:grid;grid-template-columns:repeat(6,minmax(0,1fr));gap:14px;margin:0 0 14px}
@media (max-width:1250px){.hw .kg.pk6{grid-template-columns:repeat(3,minmax(0,1fr))}}
.hw .pkpcc{margin:0;display:flex;flex-direction:column}
.hw .pkpcc .pch{min-height:58px;box-sizing:border-box;align-items:center}
.hw .pkpcc .pkrow{grid-template-columns:150px minmax(110px,1.1fr) minmax(80px,.75fr) minmax(130px,1.1fr) minmax(150px,1.6fr) minmax(80px,.8fr) minmax(80px,.8fr) minmax(80px,.8fr) minmax(70px,.7fr) 100px 128px;gap:10px;cursor:default;min-width:1320px}
.hw .pkobs{display:flex;align-items:center;gap:4px;min-width:0}
.hw .pknota{flex:1;min-width:0;width:100%;box-sizing:border-box;border:1px solid #b9c2ce;background:#fff;color:#111827;border-radius:5px;padding:4px 8px;font:600 12.5px Arial,Helvetica,sans-serif;outline:none}
.hw .pknota::placeholder{color:#9aa3af;font-weight:500;font-style:italic}
.hw .pknota:hover{border-color:#6b7a8f}.hw .pknota:focus{border-color:#0b3d91;box-shadow:0 0 0 2px rgba(11,61,145,.18)}
.hw .pknota.salvando{background:#fffbea}.hw .pknota.salvo{border-color:#16a34a;background:#effaf1}
html .hw .pknota:not(#zz){background:#fff!important;color:#111827!important;border:1px solid #b9c2ce!important;border-radius:5px!important;padding:4px 8px!important;font:600 12.5px Arial,Helvetica,sans-serif!important;height:auto!important;min-height:0!important;box-shadow:none!important}
html .hw .pknota:not(#zz)::placeholder{color:#9aa3af!important;font-weight:500;font-style:italic}
html .hw .pknota:not(#zz):focus{border-color:#0b3d91!important;box-shadow:0 0 0 2px rgba(11,61,145,.18)!important}
html .hw .pknota.salvando:not(#zz){background:#fffbea!important}html .hw .pknota.salvo:not(#zz){border-color:#16a34a!important;background:#effaf1!important}
.hw .pkobsrv:empty{display:none}
.hw .pkobsb{flex:none;display:block;max-width:100%;overflow:hidden;text-overflow:ellipsis;white-space:nowrap;border:1px solid #f3b4b4;background:#fff5f5;color:#991b1b;border-radius:6px;padding:3px 8px;font:600 12px Arial,Helvetica,sans-serif;cursor:pointer;text-align:left}
.hw .pkobsb:hover{background:#fde2e2;border-color:#dc2626}
/* V172: cabeçalho da tabela no cinza-azulado e barra da planilha com faixa azul */
.hw .pkpcc .pkrow.pth{background:#5f6b7a!important;color:#fff!important;font-size:12.5px;padding-top:10px;padding-bottom:10px;border-bottom:0}
.hw .pkpcc .pkrow.pth > *{position:relative;overflow:visible!important}
.hw .pkpcc .pkrow.pth > *:not(:first-child)::before{content:'';position:absolute;left:-5px;top:-10px;bottom:-10px;width:1px;background:#74808f}
.hw .pkpcc .pkrow.pth .pkall{color:#fff}
.hw .pkpcc .pkrow.pth .pkall input{accent-color:#fff}
/* V211 — Alteração de LOTE no modelo dos botões do Agrupador | Base; cabeçalho da tabela com letra preta */
.hw .pkaltb{background:linear-gradient(#e3e8ee,#cdd4de)!important;border:1px solid #98a3b3!important;color:#000!important;border-radius:4px!important;box-shadow:0 1px 1px rgba(16,24,40,.08)!important;font-weight:700!important}
.hw .pkaltb:hover{background:linear-gradient(#d9dfe7,#c2cad5)!important;border-color:#808c9e!important}
.hw .pkpcc .pkrow.pth,.hw .pkpcc .pkrow.pth *,.hw .pkpcc .pkrow.pth .pkall{color:#000!important}
.hw .pkpcc .pkrow.pth .pkall input{accent-color:#000}
/* V212 — nomes do cabeçalho no centro, negrito básico */
.hw .pkpcc .pkrow.pth>*{text-align:center!important;justify-content:center!important;font-weight:700!important}
/* V214 — cabeçalho da tabela no tema dos botões (cinza-azulado claro, letra preta) */
.hw .pkpcc .pkrow.pth{background:linear-gradient(#e3e8ee,#cdd4de)!important;border-top:1px solid #98a3b3!important;border-bottom:1px solid #98a3b3!important}
.hw .pkpcc .pkrow.pth > *:not(:first-child)::before{background:#98a3b3!important}
/* V217 — Tela inicial: faixa da planilha e busca no tema dos botões */
html body .hw .pkinfo{background:linear-gradient(#e3e8ee,#cdd4de)!important;border:1px solid #98a3b3!important;border-left:4px solid #0b3d91!important;border-radius:4px!important;color:#000!important;box-shadow:0 1px 1px rgba(16,24,40,.08)!important}
html body .hw .pkinfo span{color:#000!important}
html body .hw .pkbusca{background:linear-gradient(#f3f5f8,#e6eaf0)!important;border:1px solid #98a3b3!important;border-radius:4px!important;color:#000!important}
html body .hw .pkbusca:focus-within{background:#fff!important;border-color:#5f6b7a!important;box-shadow:0 0 0 2px #dfe3ea!important}
html body .hw .pkbusca input{color:#000!important;font-weight:700!important}
html body .hw .pkbusca input::placeholder{color:#4b5563!important}
/* V225 — seletor do pacote no modelo do Fluxo alvo */
html body .hw #pkLote{background:linear-gradient(#f3f5f8,#e6eaf0)!important;border:1px solid #98a3b3!important;border-radius:4px!important;color:#000!important;font-weight:700!important;box-shadow:none!important;color-scheme:light}
html body .hw #pkLote:focus{background:#fff!important;border-color:#5f6b7a!important;outline:none!important}
.hw .pkpcc .pkrow.pth .pkall{justify-content:center!important;width:100%}
.hw .pkinfo{background:#fff!important;border:1px solid #e3e8ef;border-left:4px solid #0b3d91;border-radius:6px!important;padding:9px 14px!important;color:#4b5563;font-size:12.5px;box-shadow:0 1px 2px rgba(15,23,42,.06)}
.hw .pkinfo b{color:#000;margin:0 4px}
.hw .pklink{background:#e6ecf5!important;border:1px solid #c3d1e8!important;border-radius:4px!important;box-shadow:none!important;color:#0b3d91!important;font:600 12.5px 'Segoe UI',Arial,Helvetica,sans-serif!important;padding:4px 12px!important}
.hw .pklink:hover{background:#d6e1f1!important;border-color:#9fb4d8!important}
/* V173: leve borda preta nos quadros da Tela inicial (cards e tabela); a faixa colorida de cima continua */
.hw .kg.pk6 .k{border-left:1px solid rgba(0,0,0,.45)!important;border-right:1px solid rgba(0,0,0,.45)!important;border-bottom:1px solid rgba(0,0,0,.45)!important}
.hw .pkpcc{border:1px solid rgba(0,0,0,.45)!important}
.hw .pkinfo{border-top:1px solid rgba(0,0,0,.45)!important;border-right:1px solid rgba(0,0,0,.45)!important;border-bottom:1px solid rgba(0,0,0,.45)!important}
.hw .pkpcc .pklist{overflow:auto}
.hw .pkpcc .pkrow .num{text-align:right}
.hw .pkpcc .pkrow > span{min-width:0;overflow:hidden;text-overflow:ellipsis}
.hw .pkpcc .pkpeso{font-size:12.5px}
.hw .pkpcc .pkrow > span.pcode{overflow:visible;white-space:normal;line-height:1.5}
.hw .pkck{display:flex;align-items:center;height:100%;cursor:pointer}
.hw .pkrv{display:inline-flex;align-items:center;gap:7px;cursor:pointer;padding:3px 10px 3px 8px;border:1px solid #d5dbe4;border-radius:3px;background:#fff;font:700 12px Arial,Helvetica,sans-serif;color:#5a6b7c;width:max-content}
.hw .pkrv input{width:15px;height:15px;accent-color:#dc2626;color-scheme:light;cursor:pointer;margin:0}
.hw .pkrow.rv{background:#fdecec;box-shadow:inset 4px 0 0 #dc2626}
.hw .pkrow.rv:not(.pth):hover{background:#fbdcdc}
.hw .pkrow.rv .pkrv{background:#dc2626;border-color:#dc2626;color:#fff}
.hw .pkrevk #pkRev{color:#b91c1c}.hw .pkrevk.pkon{outline-color:#ef4444}
.hw .pkgrid{display:grid;grid-template-columns:minmax(0,1fr) minmax(0,1fr);grid-template-rows:auto auto;grid-auto-flow:column;gap:14px;align-items:stretch}
.hw .pkcol{display:contents}
.hw .pkgrid > .pkcol > *{min-width:0}
.hw .pkgrid .kg.pk3{margin:0;align-items:stretch}
.hw .pkgrid .pcc{margin:0;display:flex;flex-direction:column}
.hw .pkgrid .pch{min-height:58px;box-sizing:border-box;align-items:center}
.hw .kg.pk3{grid-template-columns:repeat(3,minmax(0,1fr))}
.hw .pkpac{display:flex;align-items:center;gap:10px;justify-content:space-between}
.hw .pksel{font:600 14px Arial,Helvetica,sans-serif;padding:5px 8px;border:1px solid #c7cfdb;border-radius:7px;background:#fff;color:#1a2233;max-width:110px;cursor:pointer}
.hw .pklist{max-height:calc(100vh - 470px);min-height:240px;overflow:auto}   /* V228: sem barra de rolagem na janela */
.hw .pkrow,.hw .pkrow2{display:grid;align-items:center;gap:12px;padding:8px 14px;border-bottom:1px solid var(--line-soft,#edf0f3);font-size:14px;color:#1c2a38}
.hw .pkrow{grid-template-columns:22px minmax(110px,1fr) 100px 96px;cursor:pointer}
.hw .pkrow2{grid-template-columns:minmax(0,1.3fr) minmax(0,.75fr) minmax(0,1.15fr) minmax(0,1fr) minmax(0,1.1fr) minmax(0,.85fr) minmax(0,.85fr) minmax(0,1fr);gap:8px;font-size:12.5px;padding:7px 12px}
.hw .pkrow2 > span{min-width:0;overflow:hidden;text-overflow:ellipsis}
.hw .pkrow2 .pkchip{overflow:visible}
.hw .pkrow2 .pcode{font-size:12.5px}
.hw .pkrow2 > span:nth-child(3){font-size:11.5px;line-height:1.25}
.hw .pkrow.pth,.hw .pkrow2.pth{position:sticky;top:0;z-index:1;font-size:12px;font-weight:700;color:#5a6b7c;background:#dfe3e9;cursor:default}
.hw .pkrow:not(.pth):hover{background:#e3eefa}
.hw .pkrow.on,.hw .pkrow2.on{background:#eaf6ee}
.hw .pkrow input{width:17px;height:17px;accent-color:#0b5cad;color-scheme:light;cursor:pointer;margin:0}
.hw .pksel{color-scheme:light}
.hw .pcode{font-family:ui-monospace,Consolas,monospace;font-weight:600}
.hw .num{text-align:right;font-variant-numeric:tabular-nums}
.hw .pkchip,.pkalt .pkchip{justify-self:start;display:inline-flex!important;align-items:center;gap:7px;padding:2px 10px 2px 7px!important;border:1px solid #d5dbe4;border-radius:3px!important;background:#fff!important;color:#1c2a38!important;font-size:12.5px!important;font-weight:600!important;white-space:nowrap}
.hw .pkchip::before,.pkalt .pkchip::before{content:'';width:10px;height:10px;border-radius:50%;flex:none;background:var(--pd,#94a3b8);box-shadow:0 0 0 2.5px var(--pr,#e2e8f0)}
.hw .pkchip.c-imp,.pkalt .pkchip.c-imp{--pd:#16a34a;--pr:#bbf7d0}
.hw .pkchip.c-pen,.pkalt .pkchip.c-pen{--pd:#f59e0b;--pr:#fde68a}
.hw .pkchip.c-val,.pkalt .pkchip.c-val{--pd:#ea580c;--pr:#fed7aa}
.pkalt .pkchip.c-rev{--pd:#dc2626;--pr:#fecaca}
.hw .pkchip.c-imp{background:#dcf3e4;color:#1d8a4a}.hw .pkchip.c-pen{background:#fdf0dc;color:#b06d0b}
.hw .pkcfg,.hw .pkinfo{display:flex;align-items:center;gap:12px;flex-wrap:wrap;padding:10px 14px;border-radius:8px;background:#cfdcee;color:#1c2a38;font-size:13.5px;margin-bottom:14px}
.hw .pkinfo{background:transparent;padding:0 2px;color:#4b5563;font-size:12.5px}
.hw .pkerr{color:#b42318;font-weight:700}
.hw .pklink{background:#fff;border:1px solid #b8bfc8;border-radius:6px;box-shadow:0 1px 3px rgba(90,100,115,.35);color:#0b5cad;font:600 12.5px Arial,Helvetica,sans-serif;cursor:pointer;text-decoration:none;padding:3px 10px}
.hw .pklink:hover{background:#eef3fa;border-color:#8f99a6;box-shadow:0 2px 5px rgba(90,100,115,.4)}
.hw .pvz{padding:22px;text-align:center;color:#5a6b7c}
.hw .pkbusca{display:flex;align-items:center;gap:8px;flex:1;max-width:320px;min-width:180px;height:34px;padding:0 11px;border:1px solid #c7cfdb;border-radius:8px;background:#fff;color:#5a6b7c;cursor:text}
.hw .pkbusca:focus-within{border-color:#0b5cad;box-shadow:0 0 0 3px rgba(11,92,173,.15);color:#0b5cad}
.hw .pkbusca svg{width:16px;height:16px;flex:none;fill:none;stroke:currentColor;stroke-width:2.3;stroke-linecap:round}
.hw .pkbusca input{flex:1;min-width:0;border:0;outline:0;background:transparent;font:600 13.5px Arial,Helvetica,sans-serif;color:#1a2233;color-scheme:light}
.hw .pkbusca input::placeholder{color:#7b8794;font-weight:700;text-transform:uppercase;letter-spacing:.5px;font-size:12.5px;opacity:1}
.hw .pkrow.pth{overflow:visible}
.hw .pkall{display:flex;align-items:center;gap:8px;white-space:nowrap;cursor:pointer;color:#1c2a38;font-weight:700;width:max-content;position:relative;z-index:2}
.hw .pkall input{width:17px;height:17px;accent-color:#0b5cad;color-scheme:light;cursor:pointer;margin:0}
.hw .pkobh{text-align:center}
.hw .pklt{display:inline-block;margin-left:8px;padding:0 6px;border-radius:5px;background:#e3eaf3;color:#4b5b6c;font:700 11px Arial,Helvetica,sans-serif;vertical-align:1px}
.hw .pkchip.c-val{background:#fde7c7;color:#a85a00;white-space:nowrap}
.hw .pkvalk{text-align:left;font:inherit;color:inherit;cursor:pointer;width:100%;margin:0;appearance:none}
.hw .pkvalk:hover{filter:brightness(.97)}.hw .pkstc .pkent{max-width:none;white-space:nowrap}
.hw .pkvalk.pkon{outline:3px solid var(--c,#f59e0b);outline-offset:-3px}
.hw .pkvalk #pkVal{color:#b45309}
@media (max-width:1250px){.hw .pkgrid{grid-template-columns:1fr;grid-auto-flow:row}.hw .pklist{max-height:none}}
`;document.head.appendChild(st)})();
document.addEventListener('change',e=>{const t=e.target;if(!t||cur!=='home')return;
 if(t.id==='pkLote'){PK.lote=t.value;PK.busca='';PK.soValidar=false;PK.soValidadas=false;PK.soRevisao=false;try{localStorage.setItem('ppcpm:home:lote',t.value)}catch(_){}render();return}
 if(t.id==='pkTodos'){const on=t.checked,v=pkVisiveis().map(el=>el.querySelector('input.pkchk')).filter(cb=>cb.checked!==on).map(cb=>({lote:cb.dataset.lote,obra:cb.dataset.obra}));
  if(!v.length){pkTodosEstado();return}
  (async()=>{const so9=on&&v.every(x=>x.lote===PK_VALIDAR);/* V337: no pacote 9999, marcar = validar (pede confirmação no aviso padrão) */
   const ok=so9&&window.__pergunta?await __pergunta(`Confirmar que ${v.length===1?'a obra '+v[0].obra+' foi validada':'as '+v.length+' obras foram validadas'} com sucesso?\n\n${v.length===1?'Ela vai':'Elas vão'} para o quadro Obras Validadas.`,{titulo:'SISTEMA PPCPM - VALIDAR OBRA',icone:'ok',cor:'#16a34a',sim:'Sim, validar',nao:'Cancelar'}):(v.length<2||!window.__pergunta||await __pergunta(`${on?'Marcar':'Desmarcar'} ${v.length} obras como ${on?'impressas':'não impressas'}?`,{titulo:'Selecionar todos',sim:on?'Marcar':'Desmarcar',nao:'Cancelar'}));
   if(ok&&so9)toast(v.length===1?'Obra validada com sucesso.':v.length+' obras validadas com sucesso.');
   if(ok)pkMarcarVarios(v,on);else pkTodosEstado()})();return}
 if(t.classList&&t.classList.contains('pkrev')){pkRevisar(t.dataset.lote,t.dataset.obra,t.checked,t);return}
 if(t.classList&&t.classList.contains('pkchk')){if(t.checked&&t.dataset.lote===PK_VALIDAR&&window.__pergunta){/* V337: validar obra do pacote 9999 com confirmação */
  const lo=t.dataset.lote,ob=t.dataset.obra;__pergunta(`Confirmar que a obra ${ob} foi validada com sucesso?\n\nEla vai para o quadro Obras Validadas.`,{titulo:'SISTEMA PPCPM - VALIDAR OBRA',icone:'ok',cor:'#16a34a',sim:'Sim, validar',nao:'Cancelar'}).then(ok=>{if(ok){pkMarcar(lo,ob,true);toast('Obra '+ob+' validada com sucesso.')}else t.checked=false});return}
  pkMarcar(t.dataset.lote,t.dataset.obra,t.checked)}});
document.addEventListener('click',async e=>{const b=e.target.closest&&e.target.closest('[data-pk]');if(!b||cur!=='home')return;
 if(b.dataset.pk==='zerar'){
  const ok=!window.__pergunta||await __pergunta('A Tela inicial vai voltar sem dados para você colocar uma planilha nova (novos lotes e processos). As obras já marcadas como impressas continuam guardadas.',{titulo:'Atualizar — planilha nova',icone:'refresh',sim:'Zerar e escolher planilha',nao:'Cancelar'});
  if(!ok)return;
  try{await fetch('/api/pc/pacotes_limpar',{cache:'no-store',headers:{'X-PPCPM':'1'}})}catch(_){}
  if(SB){const {error}=await SB.from('pacotes_obras').delete().neq('lote','\u0000');
   if(error){window.__avisa?__avisa('Não consegui zerar os pacotes no servidor: '+error.message):alert(error.message);return}
   await SB.from('pacotes_meta').upsert({id:1,arquivo:'',modificado:'',sinc:'vazio@'+Date.now(),linhas:0,em:new Date().toISOString()})}
  Object.assign(PK,{linhas:[],base:[],meta:null,sincLido:null,caminho:'',erro:'',lote:null,busca:'',soValidar:false,soValidadas:false,ok:true});try{localStorage.removeItem('ppcpm:home:lote')}catch(_){}
  render();toast('Tela inicial zerada — escolha a planilha nova');return}
 if(b.dataset.pk==='alt'){pkAbrirAlt();return}
 if(b.dataset.pk==='adc'){pkAbrirAdc();return}
 if(b.dataset.pk==='notas'){ntAbrir();return}
 if(b.dataset.pk==='obs'){const row=b.closest('.pkrow');if(row)pkEditarObs(row.dataset.pklote,row.dataset.pkobra);return}
 if(b.dataset.pk==='revisao'){PK.soRevisao=!PK.soRevisao;if(PK.soRevisao){PK.soValidar=false;PK.soValidadas=false}pkFiltrar();return}
 /* V338: quadro Obras Validadas — mesmo jeito do Obras para validar: abre o 9999 só com as obras validadas; clicar de novo volta */
 if(b.dataset.pk==='validadas'){PK.soRevisao=false;PK.soValidar=false;if(pkLoteAtual()===PK_VALIDAR&&PK.soValidadas){PK.soValidadas=false;render();return}
  if(!pkLotes().includes(PK_VALIDAR)){toast('O pacote 9999 não está na planilha.');return}
  PK.lote=PK_VALIDAR;PK.busca='';PK.soValidadas=true;try{localStorage.setItem('ppcpm:home:lote',PK_VALIDAR)}catch(_){}render();return}
 if(b.dataset.pk==='validar'){PK.soRevisao=false;PK.soValidadas=false;if(pkLoteAtual()===PK_VALIDAR&&PK.soValidar){PK.soValidar=false;render();return}
  if(!pkLotes().includes(PK_VALIDAR)){toast('O pacote 9999 não está na planilha.');return}
  PK.lote=PK_VALIDAR;PK.busca='';PK.soValidar=true;try{localStorage.setItem('ppcpm:home:lote',PK_VALIDAR)}catch(_){}render();return}
 if(b.dataset.pk==='ler'){toast('Lendo a planilha…');PK.meta=null;await pkTick(true);return}
 if(b.dataset.pk==='plan'){if(!window.PPCPM_PC){alert('Essa opção é do sistema instalado no PC.');return}
  const fs=await window.PPCPM_PC.abrir({accept:'.xlsx,.xlsm',multiple:false});const f=fs&&fs[0];if(!f)return;const c=f.ppcpmCaminho;if(!c){alert('Não consegui pegar o caminho do arquivo.');return}
  const r=await fetch('/api/pc/pacotes_config?caminho='+encodeURIComponent(c),{cache:'no-store',headers:{'X-PPCPM':'1'}});const j=await r.json().catch(()=>({}));
  if(!r.ok){window.__avisa?__avisa(j.erro||'Não consegui usar essa planilha.'):alert(j.erro);return}
  toast('Planilha ligada — lendo os pacotes…');PK.caminho=j.caminho;PK.meta=null;await pkTick(true)}});


/* OPs */
function opsV(){return`<h2>Ordens de Produção</h2>${filt()}<input id="xq" placeholder="Buscar por OP ou produto" value="${esc(F.q)}" aria-label="Buscar"><button class="btn" data-a="new">+ Nova OP</button></div><div class="pn" id="opl"></div>`}
function lst(){const q=F.q.toLowerCase(),a=L().filter(o=>(o.id+o.produto).toLowerCase().includes(q));$('#opl').innerHTML=tbl(a,'Produzido')+`<p style="color:var(--mu);margin-top:8px;font-size:12px">${a.length} OP(s). Toque numa linha para apontar produção ou editar.</p>`;applyI18n($('#opl'))}

/* PLANEJAMENTO */
function planV(){const y=CM.getFullYear(),m=CM.getMonth(),f=new Date(y,m,1).getDay(),dm=new Date(y,m+1,0).getDate(),t=today();let h='';
 for(let i=0;i<f;i++)h+='<div class="cd o"></div>';
 for(let d=1;d<=dm;d++){const k=iso(new Date(y,m,d));h+=`<div class="cd ${k===t?'t':''}"><b>${d}</b>${ops.filter(o=>o.prazo===k).map(o=>`<button class="ch" style="--c:${COL[risk(o)?'Em risco':stat(o)]}" data-id="${o.id}" title="${esc(o.produto)}">${o.id.slice(3)} ${esc(o.produto)}</button>`).join('')}</div>`}
 return`<h2>Planejamento · prazos de entrega</h2><div class="tb"><button class="btn g" data-a="pm" aria-label="Mês anterior">‹</button><b style="align-self:center;min-width:140px;text-align:center">${CM.toLocaleDateString(LOC[LANG],{month:'long',year:'numeric'})}</b><button class="btn g" data-a="nm" aria-label="Próximo mês">›</button><button class="btn" data-a="new">+ Nova OP</button></div><div class="cal">${['Dom','Seg','Ter','Qua','Qui','Sex','Sáb'].map(d=>`<div class="cw">${d}</div>`).join('')}${h}</div>`}

/* CONFIG */
function cfgV(){const m=DB.meta(),ad=USER&&USER.adm,T=ad?{ops:['Ordens de produção',ops.length],apontamentos:['Apontamentos',DB.nAp()],historico:['Ações registradas (últimas)',DB.get('historico').length],perfis:['Usuários',DB.get('perfis').length],solicitacoes:['Solicitações de cadastro',DB.get('solicitacoes').length]}:{ops:['Ordens de produção',ops.length]};
 return`<h2>Configurações</h2><div class="pn"><h3>Banco de dados na nuvem</h3>
 <p style="color:var(--mu);margin-bottom:12px">Tudo o que você cadastra é salvo na hora no servidor privado da empresa (Supabase). Só usuários ativos e autenticados conseguem ver os dados.</p>
 <div class="dbt">${Object.keys(T).map(t=>`<div><b>${nf(T[t][1])}</b><small>${T[t][0]}</small></div>`).join('')}</div>
 <p style="color:var(--mu);font-size:12px;margin-bottom:12px">Última atualização: <b style="color:var(--tx)">${hm(m.atualizado_em)}</b> · Conexão: <b style="color:var(--tx)">${OFF?'sem conexão':'online'}</b></p>
 ${ad?`<div class="tb"><button class="btn g" data-a="exp">Exportar backup (JSON)</button>${ops.length?'':'<button class="btn" data-a="seedb">Carregar OPs de exemplo</button>'}</div>`:''}</div>
 <div class="pn" style="margin-top:12px"><h3>Aparência</h3><div class="ap"><span class="cl">Tema</span><div class="seg" role="group" aria-label="Tema"><button type="button" data-th="dark">${ico('moon')}Escuro</button><button type="button" data-th="light">${ico('sun')}Claro</button></div></div><div class="ap"><span class="cl">Idioma</span><div class="seg" role="group" aria-label="Idioma"><button type="button" data-lg="en">English</button><button type="button" data-lg="es">Español</button><button type="button" data-lg="pt">Português</button></div></div>${ad?`<label class="chk" style="color:var(--tx);margin:4px 0 10px"><input type="checkbox" id="anim" ${ANIM?'checked':''}> Mostrar a animação de abertura ao entrar no sistema <small style="color:var(--mu);font-weight:400">(opção só do administrador)</small></label>`:''}${ad?'<button class="btn g" data-a="intro">▶ Ver animação agora</button>':''}</div>
 ${ad?`<div class="pn" style="margin-top:12px"><h3>Últimas ações registradas</h3>${(()=>{const h=DB.get('historico'),nm=id=>(DB.get('perfis').find(p=>p.id===id)||{}).login||'—';return h.length?`<div class="tw"><table><tr><th>Quando</th><th>Usuário</th><th>Ação</th><th>Registro</th></tr>${h.map(x=>`<tr><td>${hm(x.em)}</td><td>${esc(nm(x.usuario))}</td><td>${esc(x.acao)}</td><td>${esc(x.registro_id||'—')}</td></tr>`).join('')}</table></div>`:'<p style="color:var(--mu)">Nenhuma ação registrada ainda.</p>'})()}</div>`:''}
 <div class="pn" style="margin-top:12px"><h3>Sobre o sistema</h3><p style="color:var(--mu);line-height:1.6"><b style="color:var(--tx)">Sistema Operacional · Grupo Projeart</b> · ${VERSAO}<br>Módulos desta versão: Tela inicial, Ordens de Produção, Planejamento, Usuários e Configurações.<br>Previstos para a próxima versão: Produção, Materiais / Estoque, Capacidade, Qualidade / RNC, Indicadores e Relatórios.</p></div>`}
function baixar(txt,tipo,nome){const a=document.createElement('a');a.href=URL.createObjectURL(new Blob([txt],{type:tipo}));a.download=nome;document.body.append(a);a.click();a.remove();setTimeout(()=>URL.revokeObjectURL(a.href),2000)}
function exportar(){baixar(JSON.stringify({sistema:'Sistema Operacional - Grupo Projeart',versao:VERSAO,exportado_em:DB.now(),tabelas:{ops,perfis:DB.get('perfis').map(p=>({login:p.login,email:p.email,perfil:p.perfil,ativo:p.ativo}))}},null,1),'application/json','projeart-pcp-backup-'+today()+'.json');DB.log('sistema',null,'exportar_json');toast('Backup exportado')}
async function semear(){if(!(USER&&USER.adm)||ops.length)return;const {error}=await SB.from('ops').insert(seed());if(error)return falha(error);DB.log('ops',null,'carregar_exemplo');await DB.refresh();toast('Dados de exemplo carregados');render()}


/* APONTAMENTO GIRATÓRIO · CometDial portado para JS puro (mola, arrasto, inércia e rastro) */
const Dial=(()=>{
 const R=80,DEAD=44,K=12,V_FULL=4,V_FLICK=2,TAU=2*Math.PI,TICK=TAU/K,NS='http://www.w3.org/2000/svg',N=10;
 const rm=matchMedia('(prefers-reduced-motion: reduce)'),sv=$('#cdsvg'),wr=$('#cdw'),hd=$('#cdh'),hl=$('#cdhl'),pg=$('#cdp'),vv=$('#cdv'),vs=$('#cdsub'),ff=$('#ff'),fq=$('#fq');
 const PC=TAU*66;pg.style.strokeDasharray=PC;
 const segs=[...Array(N)].map(()=>{const p=document.createElementNS(NS,'path');$('#cdt').append(p);return p});
 for(let i=0;i<K;i++){const a=i*TICK-Math.PI/2,l=document.createElementNS(NS,'line');l.setAttribute('x1',76*Math.cos(a));l.setAttribute('y1',76*Math.sin(a));l.setAttribute('x2',84*Math.cos(a));l.setAttribute('y2',84*Math.sin(a));$('#cdk').append(l)}
 let ang=-Math.PI/2,acc=0,v=0,max=0,base=0,step=1,mode=0,last=null,lt=0,om=0,tgt=ang,sp=0,hist=[],raf=0,ft=0;
 const P=a=>(R*Math.cos(a)).toFixed(2)+' '+(R*Math.sin(a)).toFixed(2);
 const arc=(a0,a1)=>{const s=a1-a0;return`M${P(a0)}A${R} ${R} 0 ${Math.abs(s)>Math.PI?1:0} ${s>0?1:0} ${P(a1)}`};
 function draw(){const x=R*Math.cos(ang),y=R*Math.sin(ang);for(const c of[hd,hl]){c.setAttribute('cx',x);c.setAttribute('cy',y)}
  const now=performance.now();hist=hist.filter(h=>now-h.t<240);
  if(!rm.matches&&hist.length){const span=Math.max(-5,Math.min(5,ang-hist[0].a)),a0=ang-span;
   segs.forEach((p,i)=>{p.setAttribute('d',Math.abs(span)>.01?arc(a0+span*i/N,a0+span*(i+1)/N):'');p.style.opacity=((i+1)/N)**1.6;p.style.strokeWidth=2+8*(i+1)/N})}
  else segs.forEach(p=>p.setAttribute('d',''));
  const r=max?v/max:0;pg.style.strokeDashoffset=PC*(1-r);pg.style.stroke=r>=1?'var(--gr)':'var(--bl)';
  vv.textContent=nf(v);const d=v-base;vs.textContent=max?Tf(`de ${nf(max)} · ${d>=0?'+':''}${nf(d)} agora`,`of ${nf(max)} · ${d>=0?'+':''}${nf(d)} now`,`de ${nf(max)} · ${d>=0?'+':''}${nf(d)} ahora`):Tf('informe a quantidade','enter the quantity','indica la cantidad');
  wr.classList.toggle('off',!max);sv.setAttribute('aria-valuenow',v);sv.setAttribute('aria-valuemax',max);sv.setAttribute('aria-valuetext',Tf(`${nf(v)} de ${nf(max)} peças`,`${nf(v)} of ${nf(max)} pieces`,`${nf(v)} de ${nf(max)} piezas`))}
 function bump(n){const nv=Math.max(0,Math.min(max,v+n));if(nv===v)return false;v=nv;ff.value=v;if(navigator.vibrate&&!rm.matches)try{navigator.vibrate(4)}catch(e){}return true}
 function turn(d,speed){const blocked=(d>0&&v>=max)||(d<0&&v<=0);
  if(blocked){if(Math.abs(acc+d*.2)<TICK*.8){ang+=d*.2;acc+=d*.2}if(mode===2)om=0;hist.push({a:ang,t:performance.now()});return}
  ang+=d;acc+=d;hist.push({a:ang,t:performance.now()});const m=speed>V_FULL?10:1;
  while(acc>=TICK){acc-=TICK;if(!bump(step*m)){acc+=TICK;break}}while(acc<=-TICK){acc+=TICK;if(!bump(-step*m)){acc-=TICK;break}}}
 function settle(){tgt=ang-acc;acc=0;sp=0;if(rm.matches){ang=tgt;mode=0;draw()}else mode=3;loop()}
 function kick(s){if(rm.matches){ang+=s*TICK;return draw()}tgt=(mode===3?tgt:ang)+s*TICK;acc=0;mode=3;loop()}
 function loop(){if(raf)return;ft=performance.now();const f=now=>{const dt=Math.min(.05,(now-ft)/1000);ft=now;
   if(mode===2){om*=Math.exp(-dt*2.6);turn(om*dt,Math.abs(om));if(Math.abs(om)<1.2)settle()}
   if(mode===3){sp+=(220*(tgt-ang)-26*sp)*dt;ang+=sp*dt;hist.push({a:ang,t:now});if(Math.abs(tgt-ang)<.002&&Math.abs(sp)<.02){ang=tgt;mode=0}}
   draw();raf=(mode||hist.length)?requestAnimationFrame(f):0};raf=requestAnimationFrame(f)}
 const pt=e=>{const b=sv.getBoundingClientRect(),s=200/b.width;return[(e.clientX-b.left)*s-100,(e.clientY-b.top)*s-100]};
 sv.addEventListener('pointerdown',e=>{if(!max)return;const[x,y]=pt(e);if(Math.hypot(x,y)<DEAD)return;e.preventDefault();sv.focus({preventScroll:true});
  sv.setPointerCapture(e.pointerId);mode=1;acc=0;last=Math.atan2(y,x);lt=performance.now();om=0;sv.classList.add('gr');loop()});
 sv.addEventListener('pointermove',e=>{if(mode!==1)return;const[x,y]=pt(e),now=performance.now();if(Math.hypot(x,y)<DEAD){last=null;return}
  const a=Math.atan2(y,x);if(last===null){last=a;lt=now;return}let d=a-last;d-=Math.round(d/TAU)*TAU;
  const dt=Math.max(1,now-lt)/1000;om=om*.6+(d/dt)*.4;last=a;lt=now;turn(d,Math.abs(om))});
 const up=()=>{if(mode!==1)return;sv.classList.remove('gr');if(performance.now()-lt>90)om=0;if(!rm.matches&&Math.abs(om)>V_FLICK){mode=2;loop()}else settle()};
 sv.addEventListener('pointerup',up);sv.addEventListener('pointercancel',up);
 sv.addEventListener('keydown',e=>{if(!max)return;const k={ArrowUp:1,ArrowRight:1,ArrowDown:-1,ArrowLeft:-1,PageUp:10,PageDown:-10}[e.key];
  if(k){e.preventDefault();if(bump(step*k))kick(Math.sign(k));draw();return}
  if(e.key==='Home'||e.key==='End'){e.preventDefault();v=e.key==='Home'?0:max;ff.value=v;kick(e.key==='Home'?-1:1);draw()}});
 wr.addEventListener('click',e=>{const s=e.target.closest('[data-st]'),k=e.target.closest('[data-dk]');
  if(s){step=+s.dataset.st;wr.querySelectorAll('[data-st]').forEach(b=>b.classList.toggle('on',b===s));savePrefs()}
  if(k){if(k.dataset.dk==='max'){if(v<max){v=max;ff.value=v;kick(1)}}else{const n=+k.dataset.dk;if(bump(step*n))kick(n)}draw()}});
 ff.addEventListener('input',()=>{v=Math.max(0,Math.min(max,Math.round(+ff.value||0)));draw()});
 fq.addEventListener('input',()=>{max=Math.max(0,Math.round(+fq.value||0));if(v>max){v=max;ff.value=v}draw()});
 return{getStep:()=>step,setStep(n){if(![1,10,100].includes(+n))return;step=+n;wr.querySelectorAll('[data-st]').forEach(b=>b.classList.toggle('on',+b.dataset.st===step))},set(f,q){max=Math.max(0,Math.round(+q||0));base=v=Math.min(max,Math.max(0,Math.round(+f||0)));ang=tgt=-Math.PI/2;acc=0;mode=0;hist=[];draw()}};
})();

/* ===== ANIMAÇÃO DE ABERTURA (Início) =====
   Blocos isométricos dos módulos enviam dados pelas linhas até o bloco central (P);
   a tela entra no bloco e o painel aparece. Liga/desliga em Configurações. */
let ANIM=true,INTRO=false;
function introHTML(){
 const NSV=(x,y)=>`${x.toFixed(1)} ${y.toFixed(1)}`,P=(a,b)=>[(a-b)*.7071,(a+b)*.408];
 const blk=(x,y,w,h,top,sl,sr,inner,lb,d)=>{const L=P(-w/2,h/2),B=P(w/2,h/2),Rr=P(w/2,-h/2),T=P(-w/2,-h/2),D=9;
  return`<g transform="translate(${x} ${y})"><g class="tile" style="transition-delay:${d}ms">
  <path d="M${NSV(...L)}L${NSV(...B)}L${NSV(B[0],B[1]+D)}L${NSV(L[0],L[1]+D)}Z" fill="${sl}"/>
  <path d="M${NSV(...B)}L${NSV(...Rr)}L${NSV(Rr[0],Rr[1]+D)}L${NSV(B[0],B[1]+D)}Z" fill="${sr}"/>
  <path d="M${NSV(...T)}L${NSV(...Rr)}L${NSV(...B)}L${NSV(...L)}Z" fill="${top}"/>
  <g transform="matrix(.7071,.408,-.7071,.408,0,0)">${inner}</g>${lb?`<text class="tl" y="${B[1]+D+20}" text-anchor="middle">${lb}</text>`:''}</g></g>`};
 const ic=n=>`<g transform="rotate(-45) translate(-15.6 -15.6) scale(1.3)" fill="none" stroke="#0b2a7a" stroke-width="1.9" stroke-linecap="round" stroke-linejoin="round">${IC[n]}</g>`;
 const H=[560,140],E=i=>i===5?[H[0]+34,H[1]+20]:i===6?[H[0]+12,H[1]+27]:[H[0]-46+i*8,H[1]+4+i*4.5];
 const paths=[`M150 262C250 350 430 235 ${NSV(...E(0))}`,`M240 160C300 214 410 214 ${NSV(...E(1))}`,`M382 120C425 150 470 160 ${NSV(...E(2))}`,
  `M470 250C478 214 500 190 ${NSV(...E(3))}`,`M382 345C372 270 480 236 ${NSV(...E(4))}`,`M690 252C650 226 625 196 ${NSV(...E(5))}`,`M595 326C592 290 590 245 ${NSV(...E(6))}`];
 const W='#ffffff',S1='#d3def3',S2='#a9bbdf',emb=($('.emb')||{}).src||'';
 return`<div id="intro" role="img" aria-label="Animação de abertura: dados da produção entrando no sistema">
 <svg viewBox="95 60 650 360" preserveAspectRatio="xMidYMid meet" aria-hidden="true">
  <circle cx="420" cy="220" r="250" fill="rgba(255,255,255,.035)"/><circle cx="420" cy="220" r="170" fill="rgba(255,255,255,.035)"/>
  <g>${paths.map(d=>`<path class="ln" d="${d}"/>`).join('')}</g><g id="ipl"></g>
  ${blk(150,250,56,56,W,S1,S2,ic('pal'),'Estoque',0)}${blk(240,148,56,56,W,S1,S2,ic('op'),'Ordens de Produção',180)}
  ${blk(382,108,56,56,W,S1,S2,ic('gan'),'Planejamento',360)}${blk(690,240,56,56,W,S1,S2,ic('gau'),'Capacidade',540)}
  ${blk(382,333,56,56,W,S1,S2,ic('nut'),'Qualidade',720)}${blk(595,345,56,56,W,S1,S2,ic('db'),'Gestão de Dados',810)}
  ${blk(470,262,150,40,W,S1,S2,`<text font-size="12.5" font-weight="800" fill="#0b2a7a" text-anchor="middle" dominant-baseline="central" letter-spacing=".6">PPCP · PROJEART</text>`,'',900)}
  <ellipse class="rip" cx="${H[0]}" cy="${H[1]+4}" rx="56" ry="32"/><ellipse class="rip b" cx="${H[0]}" cy="${H[1]+4}" rx="56" ry="32"/>
  ${blk(H[0],H[1],72,72,'#2f6bff','#1d47c9','#16379e',`<rect x="-28" y="-28" width="56" height="56" rx="6" fill="#4b82ff"/>`,'',1080)}${emb?`<g transform="translate(${H[0]} ${H[1]-6})"><g class="tile" style="transition-delay:1250ms"><image href="${emb}" x="-23" y="-34" width="46" height="46"/></g></g>`:''}
 </svg>
 <div class="q">“Dados da produção conectados em um só lugar.”<small id="ist">Iniciando…</small></div></div>`}
function countUp(){document.querySelectorAll('#view .k .v,#view .dn b').forEach(el=>{const tx=el.textContent.trim(),m=tx.match(/^([\d.,\s\u00a0]+)(%?)$/);if(!m)return;const alvo=parseInt(m[1].replace(/\D/g,''),10);if(!(alvo>0)||alvo>1e9)return;const suf=m[2],t0=performance.now(),D=1100;
  (function f(now){const p=Math.min(1,(now-t0)/D),e=1-Math.pow(1-p,3);el.textContent=p<1?nf(alvo*e)+suf:tx;if(p<1&&el.isConnected)requestAnimationFrame(f)})(t0)})}
function runIntro(){const el=$('#intro'),vw=$('#view');if(!el)return;vw.classList.add('pre');vw.classList.remove('rv');
 const NSV='http://www.w3.org/2000/svg',ln=[...el.querySelectorAll('.ln')],tm=[],st=$('#ist');
 ln.forEach(p=>{p._L=p.getTotalLength();p.style.strokeDasharray=p._L;p.style.strokeDashoffset=p._L});
 const dots=ln.flatMap((p,i)=>[0,.5].map(o=>{const c=document.createElementNS(NSV,'circle');c.setAttribute('r','3.4');c.setAttribute('class','pl');c.style.opacity=0;$('#ipl').append(c);return{c,p,o:(o+i*.17)%1}}));
 requestAnimationFrame(()=>requestAnimationFrame(()=>el.classList.add('on')));
 tm.push(setTimeout(()=>ln.forEach((p,i)=>{p.style.transition=`stroke-dashoffset 1.4s ease-out ${i*160}ms`;p.style.strokeDashoffset=0}),1300));
 const msgs=['Conectando estoque…','Conectando ordens de produção…','Conectando planejamento…','Conectando capacidade…','Conectando qualidade…','Conectando gestão de dados…','Entrando no sistema…'];
 msgs.forEach((m,i)=>tm.push(setTimeout(()=>{if(st)st.textContent=TX(m)},1300+i*700)));
 const t0=performance.now();(function f(now){if(!el.isConnected||el.classList.contains('go'))return;const t=(now-t0)/1000;
  if(t>2.6)for(const d of dots){const u=((t-2.6)/1.3+d.o)%1,pt=d.p.getPointAtLength(u*d.p._L);d.c.setAttribute('cx',pt.x);d.c.setAttribute('cy',pt.y);d.c.style.opacity=Math.sin(u*Math.PI).toFixed(2)}
  requestAnimationFrame(f)})(t0);
 let fim=false;const entrar=rapido=>{if(fim)return;fim=true;tm.forEach(clearTimeout);document.removeEventListener('keydown',esc_);
  if(!el.isConnected)return vw.classList.remove('pre');
  el.classList.add('go');setTimeout(()=>{vw.classList.remove('pre');vw.classList.add('rv');countUp()},rapido?60:300);
  setTimeout(()=>{el.remove()},rapido?650:950);setTimeout(()=>vw.classList.remove('rv'),2200)};
 const esc_=()=>{};
 tm.push(setTimeout(()=>entrar(false),6300))}
/* MODAL OP */
$('#fc').innerHTML=PROC.map(p=>`<option value="${p}">${p}</option>`).join('');$('#fs').innerHTML=STS.map(p=>`<option value="${p}">${p}</option>`).join('');let eid=null;
function openOP(id){eid=id||null;const o=ops.find(x=>x.id===id)||{produto:'',qtde:'',feito:0,proc:PROC[0],prazo:addD(3),st:'Em aberto'};
 $('#dgt').textContent=id?'Editar '+id:'Nova ordem de produção';$('#fp').value=o.produto;$('#fq').value=o.qtde;$('#ff').value=o.feito;$('#fc').value=o.proc;$('#fd').value=o.prazo;$('#fs').value=o.st;$('#fx').classList.toggle('hide',!id||!(USER&&USER.adm));Dial.set(o.feito,o.qtde);applyI18n($('#dg'));$('#dg').showModal()}
$('#fn').onclick=()=>$('#dg').close();
$('#fx').onclick=async()=>{if(!confirmT('Excluir '+eid+'?'))return;const x=ops.find(o=>o.id===eid);const {error}=await SB.from('ops').delete().eq('id',eid);if(error)return falha(error);DB.log('ops',eid,'excluir',{produto:x&&x.produto});await DB.refresh();$('#dg').close();render();toast('OP excluída')};
$('#df').onsubmit=async e=>{e.preventDefault();const q=+$('#fq').value,f=Math.min(q,Math.max(0,+$('#ff').value||0));let s=$('#fs').value;
 if(!$('#fp').value.trim()||q<1||!$('#fd').value)return toast('Preencha produto, quantidade e prazo');
 if(f>=q)s='Concluída';else if(f>0&&s==='Em aberto')s='Em produção';else if(s==='Concluída'&&f<q)s='Em produção';
 const d={produto:$('#fp').value.trim(),qtde:q,feito:f,proc:$('#fc').value,prazo:$('#fd').value,st:s};let id=eid,ant=0;
 const bt=$('#fv');if(bt)bt.disabled=true;
 try{if(eid){const o=ops.find(o=>o.id===eid);ant=o?+o.feito||0:0;const {error}=await SB.from('ops').update(d).eq('id',eid);if(error)throw error}
  else{for(let t=0;t<3;t++){id='OP-'+(Math.max(1049,...ops.map(o=>+o.id.slice(3)||0))+1);const {error}=await SB.from('ops').insert({id,...d});if(!error)break;if(error.code!=='23505'||t===2)throw error;await DB.refresh()}}
  if(f!==ant){const r=await SB.from('apontamentos').insert({op_id:id,quantidade:f-ant,total_apos:f});if(r.error)throw r.error}
  DB.log('ops',id,eid?'editar':'criar',{produto:d.produto,qtde:q,feito:f,st:s});await DB.refresh();$('#dg').close();render();toast('OP salva')}
 catch(err){falha(err)}finally{if(bt)bt.disabled=false}};

document.addEventListener('click',e=>{if(e.target.closest('#tt1'))return setTheme(THEME==='dark'?'light':'dark');const t=e.target.closest('[data-th]');if(t)return setTheme(t.dataset.th);const g=e.target.closest('[data-lg]');if(g)return setLang(g.dataset.lg);
 if(e.target.closest('#gb'))return pop();if(!e.target.closest('#gp'))pop(false)});
document.addEventListener('keydown',e=>{if(e.key==='Escape'&&!$('#gp').classList.contains('hide')){pop(false);$('#gb').focus()}});
document.documentElement.lang=HL[LANG];document.documentElement.setAttribute('data-theme',THEME);document.title=TX('SISTEMA - PPCPM');applyI18n();markUI();
(async()=>{let tem=false;try{tem=!!AS.getItem('sb-zlbgiodxpywrqapjlldg-auth-token')}catch(e){}if(tem)coverIntro();
 try{if(SB){const pg=await voltaDoGoogle();if(pg){await enter(uObj(pg),true);return}}}catch(e){console.error(e);try{await SB.auth.signOut()}catch(y){}loginErro('Não foi possível entrar com o Google.','Tente de novo. Se continuar, entre com login, senha e e-mail.',['#lu'])}
 try{if(!SB)throw 0;const {data}=await SB.auth.getSession();if(data&&data.session){const p=await perfilDe(data.session.user.id);if(p&&p.ativo){await enter(uObj(p),true);return}await SB.auth.signOut()}}catch(e){if(e)console.error(e)}
 const c=document.getElementById('intro');if(c&&!USER)c.remove()})();

/* V244 — Tela inicial também com zoom próprio (Ctrl + rodinha / Ctrl +/−/0 com o mouse sobre a área da aba). O menu e o topo não mudam. */
(function(){const K='ppcpm_zoom:aba:home';let z=1,sobre=false,bx=null,tt=null;try{z=+localStorage.getItem(K)||1}catch(_){}
 const v=()=>document.getElementById('view');
 const ap=()=>{const e=v();if(!e)return;e.style.zoom=(typeof cur!=='undefined'&&cur==='home'&&z!==1)?String(z):''};
 const mostra=()=>{if(!bx){bx=document.createElement('div');bx.style.cssText='position:fixed;right:14px;bottom:14px;z-index:2147483646;padding:6px 12px;border-radius:4px;background:linear-gradient(#e3e8ee,#cdd4de);border:1px solid #98a3b3;color:#000;font:700 13px "Segoe UI",Arial,sans-serif;box-shadow:0 4px 14px rgba(0,0,0,.25);pointer-events:none;transition:opacity .3s';document.body.appendChild(bx)}
  bx.textContent='Zoom desta aba: '+Math.round(z*100)+'%  ·  Ctrl 0 volta a 100%';bx.style.opacity='1';clearTimeout(tt);tt=setTimeout(()=>{bx.style.opacity='0'},1600)};
 const set=n=>{z=Math.min(3,Math.max(.5,Math.round(n*10)/10));try{localStorage.setItem(K,z)}catch(_){}ap();mostra();try{dispatchEvent(new Event('resize'))}catch(_){}};
 const ehHome=()=>typeof cur!=='undefined'&&cur==='home';
 document.addEventListener('mouseover',e=>{const x=v();sobre=!!(x&&x.contains(e.target))},true);
 addEventListener('wheel',e=>{if(!(e.ctrlKey||e.metaKey)||!ehHome())return;const x=v();if(!x||!x.contains(e.target))return;e.preventDefault();e.stopPropagation();set(z+(e.deltaY<0?.1:-.1))},{passive:false,capture:true});
 addEventListener('keydown',e=>{if(!(e.ctrlKey||e.metaKey)||e.altKey||!ehHome()||!sobre)return;if(document.querySelector('.nt-fundo,.pkalt-fundo,[role=alertdialog]'))return;const k=e.key;
  if(k==='+'||k==='='||k==='Add')set(z+.1);else if(k==='-'||k==='_'||k==='Subtract')set(z-.1);else if(k==='0')set(1);else return;e.preventDefault();e.stopPropagation()},true);
 const g=window.go;if(typeof g==='function'){window.go=function(){const r=g.apply(this,arguments);ap();return r};try{go=window.go}catch(_){}}
 setInterval(ap,1500);ap()})();
/* V235 — nunca deixa aparecer a barra de rolagem da janela: se a fonte/escala do Windows deixar o cabeçalho maior,
   a área da aba (ou a tabela da Tela inicial) encolhe só o necessário para caber na tela. */
(function(){
  function alvo(){const f=[...document.querySelectorAll('#pgpool .pgbox iframe')].find(x=>x.offsetParent);if(f)return{el:f,p:'height'};
    const l=document.querySelector('.hw .pklist');return l&&l.offsetParent?{el:l,p:'maxHeight'}:null}
  function ajustar(zerar){const a=alvo();if(!a)return;if(a.el.dataset.hOrig===undefined)a.el.dataset.hOrig=a.el.style[a.p]||'';if(zerar)a.el.style[a.p]=a.el.dataset.hOrig;
    const exc=Math.ceil(document.documentElement.scrollHeight-innerHeight);
    if(exc>0){const h=a.el.getBoundingClientRect().height;a.el.style[a.p]=Math.max(240,Math.floor(h-exc-1))+'px'}}
  let t;const ag=z=>{clearTimeout(t);t=setTimeout(()=>ajustar(z),60)};
  addEventListener('resize',()=>ag(true));setInterval(()=>ajustar(true),1200);
  const g=window.go;if(typeof g==='function'){window.go=function(){const r=g.apply(this,arguments);setTimeout(()=>ajustar(true),120);setTimeout(()=>ajustar(true),900);return r};try{go=window.go}catch(e){}}
})();
