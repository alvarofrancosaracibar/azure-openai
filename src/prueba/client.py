# client.py

import os
import backoff
import logging
from dotenv import load_dotenv
from openai import AzureOpenAI
from rich import print as rprint

# Load environment variables from .env file
load_dotenv()

# Configure logging
logging.basicConfig(level=logging.INFO)
logger = logging.getLogger(__name__)

# Leemos las variables EXACTAMENTE como en tu script que funciona
AZ_OPENAI_KEY = os.getenv("AZOPENAI_APIKEY")
AZURE_OPENAI_ENDPOINT = os.getenv("AZURE_OPENAI_ENDPOINT")
AZURE_OPENAI_DEPLOYMENT = os.getenv("AZURE_OPENAI_DEPLOYMENT")

API_VERSION = "2025-03-01-preview"


class OpenAIClient:
    """
    Minimal Azure OpenAI client wrapper using Chat Completions API.
    No backoff, no schemas, solo que funcione estable.
    """

    def __init__(self):
        if not AZ_OPENAI_KEY or not AZURE_OPENAI_ENDPOINT:
            raise ValueError("Missing AZOPENAI_APIKEY or AZURE_OPENAI_ENDPOINT in .env")

        self.deployment = AZURE_OPENAI_DEPLOYMENT
        self.client = AzureOpenAI(
            api_key=AZ_OPENAI_KEY,
            api_version=API_VERSION,
            azure_endpoint=AZURE_OPENAI_ENDPOINT,
        )


    @backoff.on_exception(
        backoff.expo,
        Exception,
        max_tries=6,
        max_time=60,
        jitter=backoff.full_jitter,
        on_backoff=lambda details: logger.warning(
            f"[BACKOFF] intento #{details['tries']} — {details['exception']} — esperando {details['wait']:.2f}s"
        ),
        on_giveup=lambda details: logger.error(
            f"[ERROR] Retries agotados — último error: {details['exception']}"
        )
    )

    def call_responses(self, **kwargs):
        try:
            logger.info("Calling Azure OpenAI...")

            if 'max_output' in kwargs:
                kwargs['max_tokens'] = kwargs.pop('max_output')
            if 'max_output_tokens' in kwargs:
                kwargs['max_tokens'] = kwargs.pop('max_output_tokens')
                
            return self.client.chat.completions.create(**kwargs)
        except RateLimitError:
            # Error de rate limit
            logger.warning("[RATE LIMIT] Detectado error 429.")
            raise
        except InternalServerError:
            # Error del servidor
            logger.warning("[SERVER ERROR] Detectado error 500 de Azure.")
            raise
        except Exception as e:
            # Culaquier otro error
            logger.error(f"[GENERAL ERROR] Ocurrió un error: {e}")
            raise

    def get_client(self):
        return self.client
