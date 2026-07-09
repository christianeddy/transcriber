# CLAUDE.md

This file provides guidance to Claude Code (claude.ai/code) when working with code in this repository.

## Entorno

Python 3.10+, `venv/` generado localmente (puede no existir — ver global CLAUDE.md).

```bash
# Restaurar entorno
python -m venv venv && source venv/bin/activate && pip install -r requirements.txt

# Activar entorno (siempre antes de correr)
source venv/bin/activate
```

Requiere `ffmpeg` instalado en el sistema: `sudo apt install ffmpeg`

## Correr el transcriber

```bash
# Engine recomendado: assemblyai (diarización integrada, sin modelos locales)
python3 transcribe.py audios/archivo.ogg --engine assemblyai

# OpenAI Whisper API (rápido, diarización via pyannote local)
python3 transcribe.py audios/archivo.ogg --engine api

# Engine local (lento en CPU, sin costo de API)
python3 transcribe.py audios/archivo.ogg --engine local --model medium

# Carpeta completa
python3 transcribe.py audios/ --engine assemblyai

# Sin diarización
python3 transcribe.py archivo.ogg --no-diarization
```

Output guardado en `output/` junto al audio de origen, como `<nombre>.txt`.

## Variables de entorno (`.env`)

```
OPENAI_API_KEY=sk-...
ASSEMBLYAI_API_KEY=...
HF_TOKEN=hf_...       # O en archivo .hf_token — solo necesario para engine local/api con diarización
```

## Arquitectura

**Punto de entrada único:** `transcribe.py` → `cli.py::main()`

**Flujo:**
1. `cli.py` parsea args y decide qué engine usar
2. Engine transcribe → devuelve `{"segments": [...], "diarized": bool}`
3. Si aplica: `diarizer.py` asigna speakers (solo engines local/api)
4. `combiner.py` formatea el texto y lo escribe a `.txt`

**Engines** (`engines/`):
- `local.py` — whisperX en CPU/GPU, requiere modelos HuggingFace (~1.9GB en `~/.cache/`)
- `whisper_api.py` — OpenAI Whisper API (`whisper-1`), retorna `verbose_json`
- `assemblyai.py` — AssemblyAI con `universal-3-pro`, diarización nativa sin pyannote

**Diarización:**
- AssemblyAI: la hace internamente, no usa `diarizer.py`
- Local/API: usa `diarizer.py` con `pyannote/speaker-diarization-3.1` via HF_TOKEN

**Formato de salida** (`combiner.py`):
- Con diarización: `SPEAKER_00: texto\n\nSPEAKER_01: texto`
- Sin diarización: texto plano concatenado

## Carpetas de audio

- `audios/` — audios a procesar (fuente)
- `audios/output/` — transcripciones generadas
- `audios/procesados/` — audios ya procesados (mover manualmente)
