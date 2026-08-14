# Cenários de Teste — Cotefácil

> Este arquivo é o template/estrutura para os cenários de teste do site
> https://www.cotefacil.com/, conforme definido em `PRD.md`.
>
> **Status:** template vazio (Fase 1). Os cenários abaixo serão preenchidos
> na Fase 2, durante a exploração real do site com o usuário de teste
> (`teste.qa`, credenciais fornecidas fora deste repositório).
>
> Formato: Gherkin (Given/When/Then), em português. Todos os cenários têm o
> mesmo nível de prioridade — a organização é por módulo.
>
> Lembrete de escopo (ver `PRD.md` seção 3.2): **nunca** enviar/finalizar um
> pedido real, nunca alterar dados reais de forma persistente, sem testes de
> carga/segurança ofensiva, sem áreas administrativas, sem automação nesta
> fase.

## Como preencher cada cenário

```gherkin
Cenário: <nome curto e descritivo>
  Dado que <pré-condição / estado inicial>
  Quando <ação do usuário>
  Então <resultado esperado>
  E <resultados adicionais, se houver>
```

Se o cenário revelar um bug, referenciar o ID do bug (ex.: `BUG-001`) no
comentário do cenário e registrar o bug na seção "Bugs encontrados" no final
deste arquivo.

---

## 1. Login e Autenticação

_Cenários a preencher na Fase 2. Exemplos de casos a cobrir:_

- Login com credenciais válidas.
- Login com senha incorreta.
- Login com usuário inexistente.
- Campos obrigatórios vazios.
- Recuperação de senha (fluxo de "esqueci minha senha").
- Logout e confirmação de que a sessão é encerrada.
- Sessão expirada (acesso a uma página interna após expirar a sessão).
- Acesso direto a uma URL interna sem estar autenticado.

```gherkin
# TODO: preencher cenários reais na Fase 2
```

## 2. Navegação e Dashboard Principal

_Cenários a preencher na Fase 2. Exemplos de casos a cobrir:_

- Elementos do dashboard carregam corretamente após login.
- Links do menu principal levam às páginas corretas.
- Estado vazio (empty state) quando não há dados a exibir.
- Comportamento responsivo do menu/dashboard em diferentes tamanhos de
  tela.

```gherkin
# TODO: preencher cenários reais na Fase 2
```

## 3. Fluxo de Cotações

> ⚠️ Nenhum cenário aqui deve finalizar/enviar um pedido real.

_Cenários a preencher na Fase 2. Exemplos de casos a cobrir:_

- Criar uma nova cotação (até a etapa anterior ao envio).
- Visualizar detalhes de uma cotação existente.
- Editar uma cotação (sem envio final).
- Comparar cotações/fornecedores.
- Validação de campos obrigatórios no formulário de cotação.
- Cancelar a criação de uma cotação a meio caminho.

```gherkin
# TODO: preencher cenários reais na Fase 2
```

## 4. Cadastro e Perfil do Usuário

_Cenários a preencher na Fase 2. Exemplos de casos a cobrir:_

- Visualizar dados cadastrais do usuário de teste.
- Editar preferências/configurações de conta (sem alterar dados de forma
  persistente onde evitável).
- Validação de formatos (e-mail, CPF/CNPJ, telefone) em campos de
  cadastro.
- Visualizar empresas/fornecedores vinculados ao usuário.

```gherkin
# TODO: preencher cenários reais na Fase 2
```

## 5. Outras funcionalidades (a mapear)

> Módulos adicionais encontrados durante a exploração real devem ser
> adicionados aqui como novas seções (##), seguindo o mesmo padrão.

```gherkin
# TODO: preencher após mapeamento completo do site na Fase 2
```

---

## Bugs encontrados

> A preencher na Fase 2, conforme formato definido em `PRD.md` seção 9.

| ID | Módulo | Severidade | Resumo | Passos para reproduzir | Esperado vs. obtido |
|----|--------|------------|--------|-------------------------|----------------------|
| _(nenhum registrado ainda)_ | | | | | |
