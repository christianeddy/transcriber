"""Constantes y configuración del transcriber."""

import os
from pathlib import Path

SUPPORTED_FORMATS = {".mp3", ".m4a", ".wav", ".ogg", ".webm", ".flac", ".mp4"}
LANGUAGE = "es"

ENGINE_LOCAL = "local"
ENGINE_API = "api"
ENGINE_ASSEMBLYAI = "assemblyai"
DEFAULT_ENGINE = ENGINE_LOCAL
MODEL = "medium"
OUTPUT_DIR = "output"
BATCH_SIZE = 8


def get_openai_api_key() -> str | None:
    """Lee la API key de OpenAI desde la variable de entorno OPENAI_API_KEY."""
    return os.environ.get("OPENAI_API_KEY")


def get_assemblyai_api_key() -> str | None:
    """Lee la API key de AssemblyAI desde la variable de entorno ASSEMBLYAI_API_KEY."""
    return os.environ.get("ASSEMBLYAI_API_KEY")


def get_hf_token() -> str | None:
    """Lee el token de HuggingFace desde variable de entorno o archivo local."""
    token = os.environ.get("HF_TOKEN")
    if token:
        return token
    token_file = Path(__file__).parent / ".hf_token"
    if token_file.exists():
        return token_file.read_text().strip()
    return None
