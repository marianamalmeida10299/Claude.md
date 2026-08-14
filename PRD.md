# PRD — QA Exploratório e Cenários de Teste: Cotefácil

## 1. Contexto

O Cotefácil (https://www.cotefacil.com/) é uma plataforma de cotações B2B. Este
projeto tem como objetivo mapear as funcionalidades do site através de uma
exploração manual guiada, identificar bugs e comportamentos inesperados, e
documentar cenários de teste passo a passo que sirvam de base para uma futura
suíte de testes automatizados (ex.: Playwright, Cypress).

Este documento (`PRD.md`) define o **escopo, as regras e a estrutura** do
trabalho. Os cenários de teste em si vivem em `TEST_SCENARIOS.md`.

## 2. Objetivo

Produzir uma documentação de QA que:

1. Mapeie todas as áreas navegáveis do site acessíveis ao usuário de teste.
2. Registre bugs e inconsistências encontrados durante a exploração.
3. Descreva cenários de teste em formato Gherkin (Given/When/Then), claros o
   suficiente para serem executados manualmente **e** posteriormente
   convertidos em testes automatizados sem retrabalho de análise.

Este projeto está sendo construído em duas fases:

- **Fase 1 (este momento):** definição do PRD e do template/estrutura dos
  cenários de teste. Nenhuma navegação real no site e nenhum código de
  automação são produzidos aqui.
- **Fase 2 (futura):** exploração real do site com o usuário de teste,
  preenchimento dos cenários com dados reais e registro dos bugs
  encontrados.

## 3. Escopo

### 3.1 Dentro do escopo

- Cobertura completa de **todas as áreas navegáveis** do site acessíveis com
  o usuário de teste fornecido, incluindo (lista inicial a ser expandida
  durante a exploração real):
  - Login e autenticação (login, recuperação de senha, logout, sessão
    expirada, erros de credenciais).
  - Navegação e dashboard principal (menus, cards/widgets, links).
  - Fluxo de cotações (criar, visualizar, editar, comparar cotações) —
    **sem finalizar/enviar pedido real**.
  - Cadastro e perfil do usuário (dados cadastrais, preferências,
    empresas/fornecedores vinculados).
  - Qualquer outra funcionalidade descoberta durante a navegação com o
    usuário de teste.
- Identificação e registro de bugs/inconsistências de UX, validação,
  performance percebida e responsividade.
- Cenários de teste cobrindo fluxos "felizes" (happy path) e edge cases.
- Uso exclusivo do usuário de teste `teste.qa` (credenciais fornecidas fora
  deste repositório — ver seção 8).

### 3.2 Explicitamente fora de escopo

- **Envio de pedidos reais.** Em nenhuma hipótese um pedido/cotação deve ser
  finalizado/enviado através da plataforma. Não há autorização para isso.
- **Alterações em dados reais.** Não editar ou excluir cadastros,
  fornecedores, cotações ou configurações que persistam após o teste. Usar
  apenas observação ou dados descartáveis quando a interação for
  inevitável.
- **Testes de carga/performance e segurança ofensiva.** Sem testes de
  stress, DoS, pentest invasivo, brute force de credenciais ou scanners
  automatizados agressivos contra o site.
- **Áreas administrativas/backoffice.** Não explorar painéis de admin,
  integrações internas ou áreas que exijam permissões além das do usuário
  de teste fornecido.
- **Automação de testes (código).** Nesta fase só serão produzidos
  documentos Markdown. Nenhum script de automação (Playwright, Cypress,
  Selenium etc.) será escrito.
- Testes em ambientes de staging/homologação — nesta fase considera-se
  apenas o ambiente de produção público, salvo indicação em contrário.

## 4. Stakeholders / Público-alvo

- Responsável pela análise e execução manual: usuária deste projeto
  (moraesdealmeida.mariana.nana@gmail.com).
- Consumidores futuros do documento: time de QA e/ou desenvolvedores que
  venham a construir automação a partir dos cenários descritos.

## 5. Comportamentos de UX a validar

Durante a exploração (Fase 2), cada funcionalidade mapeada deve ser avaliada
quanto a:

- **Feedback ao usuário:** mensagens de sucesso/erro claras e visíveis após
  ações (login, filtros, buscas, salvar dados etc.).
- **Estados de carregamento:** indicadores de loading, timeouts, e
  comportamento em conexões lentas.
- **Validação de formulários:** mensagens de erro para campos obrigatórios,
  formatos inválidos (e-mail, CPF/CNPJ, telefone), limites de caracteres.
- **Navegação e consistência:** botões voltar/avançar, breadcrumbs, estado
  mantido ao navegar entre páginas.
- **Responsividade:** comportamento em diferentes tamanhos de tela (desktop,
  tablet, mobile) dentro do mesmo navegador.
- **Acessibilidade básica:** foco em teclado, contraste e leitura de labels
  em formulários (nível exploratório, não uma auditoria formal de
  acessibilidade).

## 6. Edge cases a priorizar

Todos os tipos abaixo devem ser considerados ao escrever os cenários de
teste, sem uma ordem de prioridade fixa entre eles:

- **Validação de formulários:** campos obrigatórios vazios, formatos
  inválidos, limites de caracteres, caracteres especiais/injeção de texto
  em campos de busca ou formulário.
- **Sessão e permissões:** sessão expirada, login com credenciais
  inválidas, acesso direto a URLs internas sem estar logado, múltiplas
  abas/sessões simultâneas.
- **Estados de rede/carregamento:** lentidão, timeout, erro de servidor
  (5xx), páginas sem dados/vazias (empty state), comportamento de retry
  após falha.
- **Responsividade e compatibilidade:** diferentes tamanhos de tela e, na
  medida do possível, diferentes navegadores.

## 7. Formato dos cenários de teste

Os cenários serão escritos em **Gherkin** (Given/When/Then), em português,
no arquivo `TEST_SCENARIOS.md`, organizados por módulo/funcionalidade. Cada
cenário deve conter:

```gherkin
Cenário: <nome curto e descritivo>
  Dado que <pré-condição / estado inicial>
  Quando <ação do usuário>
  Então <resultado esperado>
  E <resultados adicionais, se houver>
```

Todos os cenários têm o mesmo nível de prioridade nesta fase (sem
classificação P0/P1/P2) — a organização é por módulo, não por criticidade.

## 8. Credenciais de teste

O login será feito com um usuário de teste (`teste.qa`) fornecido pela
usuária deste projeto fora deste repositório (via chat/canal seguro). **Por
segurança, nenhuma senha real é ou será registrada em arquivos deste
repositório.** Onde necessário, os documentos referenciam apenas "usuário de
teste QA fornecido separadamente".

## 9. Registro de bugs

Bugs encontrados durante a exploração (Fase 2) serão documentados com:

- **ID** sequencial (ex.: BUG-001).
- **Módulo/funcionalidade** afetado.
- **Passos para reproduzir.**
- **Resultado esperado vs. resultado obtido.**
- **Severidade:** `Crítico` / `Alto` / `Médio` / `Baixo`, com base no
  impacto para o usuário:
  - **Crítico:** bloqueia um fluxo essencial (ex.: impossível logar).
  - **Alto:** funcionalidade importante quebrada, mas com contorno
    possível.
  - **Médio:** comportamento incorreto sem bloquear o fluxo principal.
  - **Baixo:** problema cosmético ou de baixo impacto.
- **Evidência:** referência a print/gravação, quando aplicável (a ser
  anexada fora deste repositório se contiver dados sensíveis).

## 10. Critérios de aceite desta fase (Fase 1)

- [x] `PRD.md` criado na raiz do projeto, cobrindo objetivo, escopo (dentro
      e fora), stakeholders, comportamentos de UX, edge cases, formato dos
      cenários e critérios de severidade de bugs.
- [x] `TEST_SCENARIOS.md` criado com a estrutura/template organizada por
      módulo, pronta para ser preenchida na Fase 2.
- [ ] Nenhuma navegação real ao site nem código de automação produzidos
      nesta fase.

## 11. Próximos passos (Fase 2 — fora do escopo deste PRD)

1. Realizar login real no site com o usuário de teste.
2. Navegar e mapear todas as funcionalidades encontradas, atualizando a
   lista de módulos na seção 3.1 conforme necessário.
3. Preencher `TEST_SCENARIOS.md` com os cenários reais (Gherkin) para cada
   funcionalidade mapeada.
4. Registrar bugs encontrados conforme o formato da seção 9.
5. Validar com a usuária se algum módulo deve ser reclassificado como fora
   de escopo antes de prosseguir para uma eventual automação.
