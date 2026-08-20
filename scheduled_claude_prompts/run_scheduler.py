"""Roda um prompt no Claude todos os dias às 08h, 12h e 16h.

Configuração via variáveis de ambiente (ver .env.example):
- ANTHROPIC_API_KEY: chave da API (opcional se já autenticado via `ant auth login`)
- CLAUDE_MODEL: modelo a usar (padrão: claude-opus-5)
- PROMPT_TEXT: texto do prompt a enviar
- PROMPT_FILE: caminho de um arquivo .txt com o prompt (usado se PROMPT_TEXT não for definido)
- SCHEDULE_TIMEZONE: fuso horário dos horários agendados (padrão: America/Sao_Paulo)
- OUTPUT_LOG: arquivo onde as respostas são registradas (padrão: respostas.log)
"""

import logging
import os
import sys
import time
from pathlib import Path
from zoneinfo import ZoneInfo

import anthropic
from apscheduler.schedulers.blocking import BlockingScheduler
from apscheduler.triggers.cron import CronTrigger

MODEL = os.environ.get("CLAUDE_MODEL", "claude-opus-5")
TIMEZONE = os.environ.get("SCHEDULE_TIMEZONE", "America/Sao_Paulo")
OUTPUT_LOG = os.environ.get("OUTPUT_LOG", "respostas.log")
SCHEDULE_HOURS = [8, 12, 16]

logging.basicConfig(
    level=logging.INFO,
    format="%(asctime)s [%(levelname)s] %(message)s",
)
logger = logging.getLogger("scheduled_claude_prompts")


def load_prompt() -> str:
    prompt_text = os.environ.get("PROMPT_TEXT")
    if prompt_text:
        return prompt_text

    prompt_file = os.environ.get("PROMPT_FILE")
    if prompt_file:
        return Path(prompt_file).read_text(encoding="utf-8").strip()

    logger.error(
        "Nenhum prompt configurado. Defina PROMPT_TEXT ou PROMPT_FILE no ambiente."
    )
    sys.exit(1)


def call_claude(client: anthropic.Anthropic, prompt: str) -> None:
    logger.info("Enviando prompt para o Claude...")
    try:
        response = client.messages.create(
            model=MODEL,
            max_tokens=16000,
            messages=[{"role": "user", "content": prompt}],
        )
    except anthropic.RateLimitError as e:
        retry_after = e.response.headers.get("retry-after", "60")
        logger.error("Rate limited pela API. Tente novamente em %ss.", retry_after)
        return
    except anthropic.AuthenticationError:
        logger.error("Chave de API inválida ou ausente (ANTHROPIC_API_KEY).")
        return
    except anthropic.APIStatusError as e:
        logger.error("Erro da API (status %s): %s", e.status_code, e.message)
        return
    except anthropic.APIConnectionError:
        logger.error("Erro de conexão ao chamar a API do Claude.")
        return

    text = next((b.text for b in response.content if b.type == "text"), "")
    logger.info("Resposta recebida (%d caracteres).", len(text))

    with open(OUTPUT_LOG, "a", encoding="utf-8") as f:
        f.write(f"\n=== {time.strftime('%Y-%m-%d %H:%M:%S')} ===\n")
        f.write(text + "\n")


def main() -> None:
    prompt = load_prompt()
    client = anthropic.Anthropic()

    if "--now" in sys.argv:
        call_claude(client, prompt)
        return

    scheduler = BlockingScheduler(timezone=ZoneInfo(TIMEZONE))
    for hour in SCHEDULE_HOURS:
        scheduler.add_job(
            call_claude,
            trigger=CronTrigger(hour=hour, minute=0),
            args=[client, prompt],
            id=f"claude-prompt-{hour}h",
        )
        logger.info("Agendado: todos os dias às %02d:00 (%s)", hour, TIMEZONE)

    logger.info("Agendador iniciado. Pressione Ctrl+C para sair.")
    try:
        scheduler.start()
    except (KeyboardInterrupt, SystemExit):
        logger.info("Encerrando agendador.")


if __name__ == "__main__":
    main()
