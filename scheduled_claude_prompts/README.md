# Prompt agendado no Claude

Script Python que envia um prompt fixo para o Claude todos os dias às **08h, 12h e 16h** (horário configurável) e salva as respostas em um arquivo de log.

## Instalação

```bash
cd scheduled_claude_prompts
python -m venv venv
source venv/bin/activate
pip install -r requirements.txt
```

## Configuração

Copie `.env.example` para `.env` e ajuste os valores (ou exporte as variáveis diretamente no ambiente):

```bash
cp .env.example .env
```

Variáveis:

- `ANTHROPIC_API_KEY`: sua chave da API Anthropic. Se você já rodou `ant auth login`, pode deixar sem definir.
- `CLAUDE_MODEL`: modelo a usar (padrão `claude-opus-5`).
- `PROMPT_TEXT`: texto do prompt a enviar. Ou use `PROMPT_FILE` apontando para um arquivo `.txt`.
- `SCHEDULE_TIMEZONE`: fuso horário dos horários agendados (padrão `America/Sao_Paulo`).
- `OUTPUT_LOG`: arquivo onde as respostas são salvas (padrão `respostas.log`).

Se estiver usando um arquivo `.env`, carregue-o antes de rodar o script, por exemplo:

```bash
export $(grep -v '^#' .env | xargs)
python run_scheduler.py
```

## Uso

Rodar o agendador (fica em execução contínua, disparando às 08h, 12h e 16h todos os dias):

```bash
python run_scheduler.py
```

Testar o envio do prompt imediatamente, sem esperar o horário agendado:

```bash
python run_scheduler.py --now
```

## Observações

- O processo precisa ficar rodando continuamente para os agendamentos funcionarem (use `screen`, `tmux`, um serviço `systemd`, ou um container) — não é um cron job do sistema operacional.
- Alternativa: se você quiser que o próprio Claude rode de forma autônoma na nuvem em um cron gerenciado pela Anthropic (sem precisar manter este processo no ar), veja o recurso "scheduled deployments" da Managed Agents API.
