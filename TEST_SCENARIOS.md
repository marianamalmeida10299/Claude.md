# Cenários de Teste — Cotefácil

> Arquivo de cenários de teste do site https://www.cotefacil.com/, conforme
> definido em `PRD.md`.
>
> **Status:** Fase 2 — cenários preenchidos a partir da análise exploratória
> do site com o usuário de teste (`teste.qa`, credenciais fornecidas fora
> deste repositório).
>
> Formato: Gherkin (Given/When/Then), em português. Todos os cenários têm o
> mesmo nível de prioridade — a organização é por módulo.
>
> Lembrete de escopo (ver `PRD.md` seção 3.2): **nunca** enviar/finalizar um
> pedido real, nunca alterar dados reais de forma persistente, sem testes de
> carga/segurança ofensiva, sem áreas administrativas, sem automação nesta
> fase.

## Mapa do site — URLs identificadas

### Páginas públicas (sem autenticação)

| URL | Descrição |
|-----|-----------|
| `/` | Homepage — apresentação da plataforma, depoimentos, CTA de cadastro |
| `/login/` | Formulário de login com campos de usuário e senha |
| `/cadastro/1/fornecedor/` | Cadastro de fornecedor — formulário multi-etapa |
| `/solucoes/comprador/` | Landing page de soluções para compradores (farmácias) |
| `/solucoes/fornecedor/` | Landing page de soluções para fornecedores (distribuidoras) |
| `/esqueci-minha-senha/` | Recuperação de senha — informar e-mail/usuário |
| `/esqueci-minha-senha/codigo/` | Etapa de inserção do código de recuperação |

### Páginas institucionais (navegação principal)

| URL | Descrição |
|-----|-----------|
| `/depoimentos/` | Depoimentos de clientes sobre a plataforma |
| `/parceiros/` | Software houses integradas e parceiros |
| `/noticias/` | Notícias e atualizações |
| `/contato/` | Formulário de contato e informações |
| `/perguntas-frequentes/` | FAQ — dúvidas comuns sobre a plataforma |

### Sistema interno (pós-login)

| URL | Descrição |
|-----|-----------|
| `sistemas.cotefacil.com/CTFLLogan-webapp/...` | Webapp de cotações (Spring/Java) |
| `.../representante/respostas/cotacao` | Tela de respostas de cotações (representante/fornecedor) |

> **Nota:** O sistema interno roda em `sistemas.cotefacil.com` (aplicação
> Spring/Java), separado do site institucional em `www.cotefacil.com`. O
> login no site institucional redireciona para o sistema interno.

---

## 1. Login e Autenticação

```gherkin
Cenário: Login com credenciais válidas
  Dado que o usuário de teste QA está na página "/login/"
  E o usuário possui credenciais válidas fornecidas separadamente
  Quando preenche o campo de usuário com as credenciais do usuário de teste
  E preenche o campo de senha com a senha do usuário de teste
  E clica no botão "Entrar"
  Então o sistema redireciona para o dashboard/painel principal
  E o nome do usuário aparece na área logada
  E nenhuma mensagem de erro é exibida

Cenário: Login com senha incorreta
  Dado que o usuário está na página "/login/"
  Quando preenche o campo de usuário com o login do usuário de teste
  E preenche o campo de senha com "senhaerrada123"
  E clica no botão "Entrar"
  Então uma mensagem de erro é exibida (ex.: "Usuário ou senha inválidos")
  E o usuário permanece na página de login
  E o campo de senha é limpo

Cenário: Login com usuário inexistente
  Dado que o usuário está na página "/login/"
  Quando preenche o campo de usuário com "usuario_nao_existe_xyz"
  E preenche o campo de senha com "qualquersenha"
  E clica no botão "Entrar"
  Então uma mensagem genérica de erro é exibida
  E a mensagem não revela se o usuário existe ou não (segurança)
  E nenhum stack trace ou informação técnica é exposta

Cenário: Login com campos vazios
  Dado que o usuário está na página "/login/"
  Quando deixa ambos os campos (usuário e senha) vazios
  E clica no botão "Entrar"
  Então validação client-side impede o envio
  E mensagem indicando que os campos são obrigatórios é exibida
  E o formulário não é submetido ao servidor

Cenário: Login com injeção SQL no campo de usuário
  Dado que o usuário está na página "/login/"
  Quando preenche o campo de usuário com "' OR '1'='1"
  E preenche o campo de senha com "' OR '1'='1"
  E clica no botão "Entrar"
  Então o sistema rejeita a tentativa de login normalmente
  E nenhum acesso não autorizado é concedido
  E nenhum erro de banco de dados é exibido ao usuário

Cenário: Tentativas múltiplas de login — bloqueio por tentativas
  Dado que o usuário está na página "/login/"
  Quando tenta login com o usuário de teste e senhas incorretas 5 vezes consecutivas
  E observa o comportamento do sistema após cada tentativa
  Então após N tentativas falhas o sistema bloqueia temporariamente o acesso ou exibe CAPTCHA
  E há rate limiting para prevenir ataques de força bruta

Cenário: Persistência de sessão após fechar navegador
  Dado que o usuário realizou login com sucesso
  Quando fecha completamente o navegador (todas as abas)
  E reabre o navegador e acessa "https://www.cotefacil.com/"
  Então conforme política de segurança: sessão expira ao fechar o navegador OU permanece ativa por tempo determinado

Cenário: Logout e invalidação de sessão
  Dado que o usuário está logado no sistema
  E copiou a URL da página logada
  Quando clica no botão/link de "Sair" ou "Logout"
  Então é redirecionado para a página de login
  E ao colar a URL copiada no navegador, é redirecionado para o login
  E o botão "Voltar" do navegador não exibe conteúdo protegido
```

## 2. Navegação e Dashboard Principal

```gherkin
Cenário: Verificação de todos os links do menu principal
  Dado que o usuário está na homepage "https://www.cotefacil.com/"
  Quando identifica todos os itens do menu de navegação principal
  E clica em cada link: Soluções > Comprador, Soluções > Fornecedor, Depoimentos, Parceiros, Notícias, Contato, FAQ
  Então cada página carrega corretamente sem erro 404/500
  E o breadcrumb ou indicador de página atual está correto
  E todas as páginas carregam em até 3 segundos

Cenário: Navegação responsiva (mobile)
  Dado que o usuário acessa o site em dispositivo móvel ou viewport 375x667
  Quando verifica se o menu hambúrguer aparece
  E clica no menu hambúrguer
  Então todos os itens de navegação estão acessíveis
  E o layout se adapta sem quebras visuais
  E não há scroll horizontal indesejado
  E textos são legíveis sem zoom

Cenário: Verificação de páginas legadas (2008)
  Dado que o usuário acessa "/2008/parceiros/soft_houses/list_software_houses.php"
  Quando a página é carregada
  Então verifica se a página é acessível publicamente
  E verifica se o layout é consistente com o site atual
  E verifica se há links quebrados
  E verifica se há informações desatualizadas ou sensíveis expostas
  # Esperado: páginas legadas devem redirecionar 301 para equivalentes no site novo

Cenário: Consistência entre domínios (www vs sistemas)
  Dado que o usuário faz login via "www.cotefacil.com/login/"
  Quando é redirecionado para o sistema interno
  Então a sessão é mantida entre "www.cotefacil.com" e "sistemas.cotefacil.com"
  E ao acessar diretamente "sistemas.cotefacil.com" sem login, é redirecionado para o login

Cenário: Verificação de links do rodapé (footer)
  Dado que o usuário está em qualquer página do site
  Quando rola até o rodapé
  E clica em cada link: Download, Sala de Imprensa, Mapa de Clientes, redes sociais
  Então todos os links direcionam para páginas válidas
  E links externos abrem em nova aba (target="_blank")
  E nenhum erro 404 ocorre
```

## 3. Fluxo de Cotações

> ⚠️ Nenhum cenário aqui deve finalizar/enviar um pedido real.

```gherkin
Cenário: Criar nova cotação (até a etapa anterior ao envio)
  Dado que o usuário está logado como comprador com fornecedores vinculados
  Quando localiza e clica em "Nova Cotação" no dashboard
  E adiciona produtos manualmente ou importa lista de produtos
  E verifica que os campos obrigatórios são sinalizados (produto, quantidade)
  E seleciona fornecedores destinatários da cotação
  E define prazo para respostas
  E visualiza resumo antes do envio (preview)
  Então o formulário funciona corretamente
  E os produtos são adicionados com sucesso
  E fornecedores são selecionáveis
  E o preview mostra dados corretos
  # PARAR AQUI — Não clicar em enviar/confirmar

Cenário: Cotação com importação de arquivo de produtos
  Dado que o usuário está criando uma nova cotação
  Quando seleciona opção de importar arquivo
  E importa arquivo no formato aceito (CSV, TXT ou formato do ERP)
  Então os produtos são carregados corretamente
  E produtos não encontrados no catálogo são sinalizados
  Quando testa com arquivo vazio
  Então mensagem de erro adequada é exibida
  Quando testa com arquivo em formato incorreto
  Então mensagem de erro de formato é exibida
  Quando testa com arquivo muito grande
  Então limite de tamanho é respeitado com mensagem clara

Cenário: Visualizar cotações ativas e histórico
  Dado que o usuário está logado como comprador
  Quando acessa "Cotações" ou "Histórico de Cotações" no menu
  Então a lista de cotações é exibida com filtros (data, status, fornecedor)
  Quando aplica filtro por status: "Em andamento", "Finalizadas", "Canceladas"
  Então a lista é filtrada corretamente
  Quando clica em uma cotação para ver detalhes
  Então todos os dados são exibidos: produtos, quantidades, preços dos fornecedores

Cenário: Comparação de preços entre fornecedores
  Dado que o usuário abre uma cotação com respostas de múltiplos fornecedores
  Quando visualiza a tela de comparação
  Então todos os preços por distribuidor são mostrados em uma única visualização
  E há comparação do preço atual com o último preço pago
  E o menor preço é destacado visualmente
  E a IA identifica descontos progressivos e promoções (quando aplicável)

Cenário: Cotação expirada — prazo de resposta vencido
  Dado que existe uma cotação com prazo de resposta expirado
  Quando o comprador verifica o status da cotação
  Então o status é atualizado automaticamente para "Expirada"
  Quando o fornecedor tenta responder a cotação expirada
  Então o sistema não permite a resposta após o prazo
  E o comprador recebe alerta sobre cotação sem respostas
  E opção de estender prazo está disponível

Cenário: Conferência de nota fiscal
  Dado que o comprador acessa a seção de conferência de NF
  Quando localiza um pedido com NF emitida
  Então a comparação entre pedido e NF é exibida: quantidades, preços, impostos
  E divergências são sinalizadas visualmente
  E aprovação/rejeição da conferência funciona
  E histórico é mantido

Cenário: IA — sugestão de descontos progressivos
  Dado que o comprador está criando cotação com produtos que possuem descontos progressivos
  Quando o sistema analisa as quantidades cotadas
  Então sugere quantidades maiores com desconto
  E a sugestão aparece no momento da geração de pedido
  E o cálculo de economia é preciso
  E o comprador pode aceitar ou ignorar a sugestão

Cenário: Função Looping — redistribuição automática
  Dado que existe uma cotação com itens não faturados pelo fornecedor original
  Quando o sistema aciona o Looping automaticamente
  Então o item é redistribuído para o próximo fornecedor com melhor preço
  E o preço redistribuído respeita a cotação original
  E há notificação/alerta sobre a redistribuição
  E o limite de tempo é respeitado
  # Ref: BUG-006
```

## 4. Cadastro e Perfil do Usuário

```gherkin
Cenário: Cadastro de fornecedor com dados válidos
  Dado que o usuário acessa "/cadastro/1/fornecedor/"
  Quando preenche Etapa 1: dados da empresa (razão social, CNPJ, endereço)
  E clica em "Próximo"
  E preenche Etapa 2: dados do responsável (nome, e-mail, telefone)
  E clica em "Próximo"
  E preenche Etapa 3: dados de acesso (usuário, senha, confirmação de senha)
  E aceita os termos de uso
  E clica em "Finalizar Cadastro"
  Então o cadastro é criado com sucesso
  E mensagem de confirmação é exibida
  E e-mail de boas-vindas é enviado
  E o usuário consegue fazer login com as credenciais criadas

Cenário: Cadastro de comprador com dados válidos
  Dado que o usuário acessa a homepage e clica no botão "Cadastrar" como Comprador
  Quando preenche dados da farmácia/empresa (razão social, CNPJ, endereço)
  E preenche dados do responsável
  E define credenciais de acesso
  E informa o sistema de gestão utilizado (ERP)
  E finaliza cadastro
  Então o cadastro é criado com sucesso
  E acesso é liberado para área do comprador
  E integração com ERP é orientada no pós-cadastro

Cenário: Cadastro com CNPJ inválido
  Dado que o usuário está na página de cadastro de fornecedor
  Quando insere CNPJ inválido: "00.000.000/0000-00"
  E preenche demais campos corretamente
  E tenta avançar para próxima etapa
  Então validação do CNPJ impede o avanço
  E mensagem clara indica que o CNPJ é inválido
  E a validação ocorre antes do submit (tempo real)
  # Ref: BUG-013

Cenário: Cadastro com CNPJ já existente
  Dado que o usuário está na página de cadastro
  Quando insere um CNPJ que já está cadastrado no sistema
  E preenche todos os campos
  E tenta finalizar cadastro
  Então o sistema informa que o CNPJ já está cadastrado
  E orienta o usuário a recuperar o acesso ou contatar suporte
  E não permite duplicidade de cadastro

Cenário: Cadastro com e-mail inválido
  Dado que o usuário está na página de cadastro
  Quando insere e-mail inválido: "emailsem@arroba" e "email@.com"
  E tenta avançar o formulário
  Então validação de formato de e-mail impede o avanço
  E mensagem específica sobre formato inválido é exibida

Cenário: Navegação entre etapas do cadastro (voltar/avançar)
  Dado que o usuário preenche a Etapa 1 do cadastro completamente
  E avança para Etapa 2 e preenche parcialmente
  Quando clica em "Voltar" para retornar à Etapa 1
  Então os dados da Etapa 1 são preservados
  Quando avança novamente para Etapa 2
  Então os dados parciais da Etapa 2 são preservados

Cenário: Cadastro com senha fraca
  Dado que o usuário está na etapa de credenciais do cadastro
  Quando insere senha fraca: "123"
  Então o sistema exige requisitos mínimos de senha (tamanho, complexidade)
  E indicador de força de senha é exibido
  Quando insere "aaa", "senha", "12345"
  Então senhas fracas são rejeitadas
```

## 5. Recuperação de Senha

```gherkin
Cenário: Recuperação de senha com e-mail válido
  Dado que o usuário acessa "/esqueci-minha-senha/"
  Quando insere o e-mail/usuário cadastrado
  E clica em "Enviar" ou "Recuperar"
  Então é redirecionado para "/esqueci-minha-senha/codigo/"
  E recebe e-mail com código em até 5 minutos
  Quando insere o código recebido
  E define nova senha
  E confirma nova senha
  Então a nova senha é aceita
  E o login com a nova senha funciona

Cenário: Recuperação com e-mail não cadastrado
  Dado que o usuário está na página de recuperação de senha
  Quando insere e-mail que não existe no sistema: "naoexiste@teste.com"
  E clica em "Enviar"
  Então mensagem genérica é exibida: "Se o e-mail estiver cadastrado, você receberá as instruções"
  E NÃO informa que o e-mail não existe (segurança)

Cenário: Código de recuperação expirado
  Dado que o usuário solicitou código de recuperação
  Quando aguarda o tempo de expiração do código
  E insere o código expirado
  Então mensagem informa que o código expirou
  E opção de reenviar um novo código é oferecida
  E não permite definir nova senha com código expirado

Cenário: Acesso direto à página de código sem solicitar recuperação
  Dado que o usuário acessa diretamente "/esqueci-minha-senha/codigo/"
  Quando a página é carregada sem ter passado pela etapa anterior
  Então o sistema redireciona para a primeira etapa da recuperação
  Ou exibe mensagem orientando a iniciar o processo do início
  E não exibe formulário funcional
  # Ref: BUG-010

Cenário: Múltiplas solicitações de código em sequência
  Dado que o usuário solicita recuperação de senha para o mesmo e-mail 10 vezes em 1 minuto
  Quando verifica o comportamento do sistema
  Então rate limiting impede envio excessivo de e-mails
  E apenas o código mais recente funciona
  E mensagem de "tente novamente em X minutos" é exibida após limite excedido
```

## 6. Área do Comprador

```gherkin
Cenário: Acesso ao dashboard do comprador após login
  Dado que o usuário está logado como comprador
  Quando o dashboard é carregado
  Então exibe: resumo de cotações ativas, pedidos recentes, alertas/notificações
  E o nome da empresa e do usuário estão corretos
  E o menu lateral/superior mostra todas as opções disponíveis
  E o carregamento ocorre em até 3 segundos

Cenário: Relatórios gerenciais do comprador
  Dado que o usuário está logado como comprador
  Quando acessa seção de "Relatórios" no menu
  Então tipos de relatórios disponíveis são: retorno de faturamento, conferência de NF, histórico
  Quando seleciona período e gera relatório
  Então os dados são exibidos corretamente
  E exportação/download funciona nos formatos disponíveis (PDF, Excel)
  E filtros de período funcionam
```

## 7. Área do Fornecedor

```gherkin
Cenário: Dashboard do fornecedor após login
  Dado que o usuário está logado como fornecedor/representante
  Quando o dashboard é carregado
  Então exibe: cotações pendentes, pedidos recebidos, alertas
  E as cotações recebidas dos clientes estão listadas
  E contagem de cotações não respondidas é exibida

Cenário: Responder cotação recebida (sem enviar resposta final)
  Dado que o fornecedor tem cotação pendente de resposta
  Quando abre a cotação pendente no dashboard
  E visualiza lista de produtos solicitados com quantidades
  E preenche preços para cada item
  E preenche prazo de entrega e condições
  E verifica preview da resposta
  Então o formulário de resposta funciona
  E campos de preço aceitam formatos monetários corretos
  E preview exibe todos os dados
  E validações impedem envio incompleto
  # PARAR AQUI — Não enviar resposta

Cenário: Visualizar pedidos eletrônicos recebidos
  Dado que o fornecedor está logado
  Quando acessa seção de "Pedidos Eletrônicos" no menu
  Então lista de pedidos é exibida com status: pendente, faturado, cancelado
  Quando abre detalhes de um pedido
  Então dados completos são exibidos: produtos, quantidades, preços, dados do comprador
  E filtros por data, status, cliente funcionam

Cenário: Notificações por e-mail ao fornecedor
  Dado que uma nova cotação é enviada para o fornecedor
  Quando verifica o e-mail cadastrado
  Então e-mail de notificação é recebido
  E o link no e-mail direciona para a cotação correta
  Quando um pedido é gerado para o fornecedor
  Então o representante é notificado por e-mail
  # Ref: BUG-005

Cenário: Integração com API do fornecedor
  Dado que o fornecedor acessa a documentação de API
  Quando verifica o fluxo de integração
  Então pedidos eletrônicos são recebidos automaticamente no ERP
  E portfólio de produtos pode ser enviado via API
  E cotações fluem automaticamente para o sistema do distribuidor
  E erros de integração são reportados adequadamente
```

## 8. Páginas Institucionais

```gherkin
Cenário: Homepage — conteúdo e CTAs
  Dado que o usuário acessa "https://www.cotefacil.com/"
  Quando a página é carregada
  Então todos os elementos visuais carregam (imagens, banners)
  E CTAs estão presentes: "Cadastre-se", "Saiba Mais", "Login"
  Quando clica em cada CTA
  Então redirecionamento funciona corretamente
  E seção de depoimentos é exibida na homepage
  E seção de números/estatísticas da plataforma é exibida

Cenário: Página de Contato — formulário
  Dado que o usuário acessa a página de Contato
  Quando verifica a presença de formulário, telefone, e-mail, WhatsApp, endereço
  E preenche formulário de contato com dados válidos
  E envia
  Então mensagem de confirmação é exibida
  Quando tenta enviar com campos vazios
  Então validação de campos obrigatórios impede o envio
  Quando insere e-mail inválido
  Então é rejeitado com mensagem adequada

Cenário: Página de FAQ — perguntas frequentes
  Dado que o usuário acessa a página de Perguntas Frequentes
  Quando verifica a listagem de perguntas
  Então perguntas estão organizadas
  Quando clica em cada pergunta para expandir a resposta (accordion)
  Então respostas são exibidas/ocultadas corretamente
  E respostas estão atualizadas e corretas

Cenário: Página de Depoimentos
  Dado que o usuário acessa a página de Depoimentos
  Quando a página é carregada
  Então depoimentos são exibidos com: nome, empresa, texto
  E há paginação ou scroll para mais depoimentos
  E imagens/fotos dos depoentes carregam

Cenário: Página de Parceiros — software houses
  Dado que o usuário acessa a página de Parceiros
  Quando a página é carregada
  Então listagem de sistemas de gestão integrados é exibida
  E paginação funciona (se houver múltiplas páginas)
  E links para sites dos parceiros funcionam
  E logos/imagens dos parceiros carregam

Cenário: Seção de Download
  Dado que o usuário acessa a seção de Download
  Quando verifica lista de materiais disponíveis
  E tenta baixar cada arquivo disponível
  Então downloads funcionam
  E arquivos não estão corrompidos
  E tamanhos de arquivo são informados
```

## 9. Testes Não-Funcionais

```gherkin
Cenário: Performance — tempo de carregamento
  Dado que ferramentas de medição (Lighthouse, GTmetrix) estão configuradas
  Quando mede homepage: First Contentful Paint, Largest Contentful Paint, Time to Interactive
  Então Homepage: LCP < 2.5s
  Quando mede página de login
  Então TTI < 2s
  Quando mede dashboard após login
  Então carregamento < 3s
  Quando mede tela de cotação com 100+ itens
  Então sem travamento ou lentidão perceptível
  # Ref: BUG-001

Cenário: Compatibilidade de navegadores
  Dado que o site é acessado nos navegadores: Chrome, Firefox, Safari, Edge (últimas versões)
  Quando testa login, navegação e formulários em cada navegador
  Então todas as funcionalidades funcionam corretamente
  E não há erros de JavaScript específicos de navegador
  E layout é consistente entre navegadores

Cenário: Segurança — HTTPS e certificados
  Dado que os domínios "www.cotefacil.com", "sistemas.cotefacil.com" e "cotefacil.online" são verificados
  Quando verifica certificados SSL
  Então todos usam HTTPS com certificados válidos
  E acesso via HTTP redireciona para HTTPS (301)
  E headers de segurança estão configurados: HSTS, X-Frame-Options, CSP, X-Content-Type-Options
  E cookies de sessão têm flags Secure e HttpOnly
  # Ref: BUG-011

Cenário: Acessibilidade — WCAG básico
  Dado que ferramentas de acessibilidade (axe, WAVE) estão configuradas
  Quando executa scan de acessibilidade
  Então sem violações críticas de WCAG 2.1 nível A
  E todas as imagens têm atributo alt
  E contraste mínimo 4.5:1
  E navegação por teclado funcional (Tab, Enter, Escape)
  E formulários têm labels associados aos campos
  E alertas e mensagens de erro são anunciados por leitores de tela

Cenário: Tratamento de erros e páginas de erro
  Dado que o usuário acessa URL inexistente "https://www.cotefacil.com/pagina-que-nao-existe"
  Quando a página é carregada
  Então página 404 personalizada e amigável é exibida
  E tem link para voltar à homepage
  E nenhum stack trace ou informação técnica é exposta
  Quando testa URLs malformadas e caracteres especiais
  Então não causa erro 500
```

---

## Bugs encontrados

| ID | Módulo | Severidade | Resumo | Passos para reproduzir | Esperado vs. obtido |
|----|--------|------------|--------|-------------------------|----------------------|
| BUG-001 | Disponibilidade | Crítico | Sistema fica indisponível sem aviso prévio | Acessar o site em horários variados. | Esperado: site sempre acessível ou com página de manutenção. Obtido: site não abre, cotações em andamento são perdidas. |
| BUG-002 | Integridade de dados | Crítico | Perda de cotações durante o processo | Criar cotação e aguardar conclusão do fluxo. | Esperado: cotação persiste até conclusão. Obtido: cotação desaparece sem gerar pedido ou notificação. |
| BUG-003 | Processo de compra | Crítico | Falha na geração de notas fiscais | Finalizar pedido e aguardar NF. | Esperado: NF gerada corretamente. Obtido: erros impedem geração de NF, farmácia fica sem mercadoria. |
| BUG-004 | Suporte | Alto | Suporte desconecta ligações sem resolução | Contatar suporte por telefone sobre problema técnico. | Esperado: atendimento até resolução. Obtido: ligação encerrada, chat e WhatsApp sem retorno. |
| BUG-005 | Notificações | Alto | Alertas de e-mail não enviados durante cotação | Criar cotação e aguardar notificações por e-mail. | Esperado: e-mails durante todo o processo. Obtido: e-mails não chegam ou chegam com atraso significativo. |
| BUG-006 | Lógica de negócio | Alto | Função Looping não redistribui itens corretamente | Cotação com item não faturado aciona Looping. | Esperado: redistribuição mantém melhores preços. Obtido: redistribuição pode não respeitar melhores preços da cotação. |
| BUG-007 | Financeiro/Cadastro | Alto | Problemas de cancelamento e cobrança indevida | Solicitar cancelamento de conta. | Esperado: cancelamento processado e cobranças cessam. Obtido: cobranças continuam após solicitação. |
| BUG-008 | Segurança/UX | Médio | Site legado (2008) ainda acessível publicamente | Acessar `/2008/parceiros/soft_houses/list_software_houses.php`. | Esperado: redirecionamento 301 para site novo. Obtido: página antiga com layout desatualizado acessível. |
| BUG-009 | Arquitetura/UX | Médio | Duplicidade de domínios confunde usuários | Verificar domínios ativos: www, sistemas, cotefacil.online. | Esperado: domínio único ou redirecionamentos claros. Obtido: múltiplos domínios sem orientação clara. |
| BUG-010 | UX | Médio | Página de recuperação de senha com UX frágil | Acessar diretamente `/esqueci-minha-senha/codigo/`. | Esperado: redirecionamento para etapa inicial. Obtido: possível acesso direto à segunda etapa. |
| BUG-011 | Segurança | Médio | Falta de HTTPS consistente entre domínios | Verificar certificados em todos os domínios. | Esperado: HTTPS em todos. Obtido: possível inconsistência em páginas legadas. |
| BUG-012 | UX | Médio | Falta de mensagem de erro clara no login | Inserir credenciais inválidas. | Esperado: mensagem clara e segura. Obtido: mensagem pode não distinguir adequadamente o tipo de erro. |
| BUG-013 | UX/Validação | Médio | Formulário de cadastro sem validação em tempo real | Preencher CNPJ/e-mail inválido em cadastro. | Esperado: validação em tempo real. Obtido: erros aparecem apenas no submit. |
| BUG-014 | Confiabilidade | Médio | Empresa sem selo Reclame Aqui, reclamações não respondidas | Consultar perfil no Reclame Aqui. | Esperado: empresa verificada com respostas. Obtido: sem selo, reclamações não respondidas. |
