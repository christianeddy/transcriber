# Transcriber — Audio a texto con diarización

Transcripción de audio en español con identificación de speakers usando **whisperX**.

## Requisitos del sistema
- Python 3.10+
- ffmpeg (`sudo apt install ffmpeg`)
- Token de HuggingFace (para diarización)

## Instalación rápida

```bash
bash setup.sh
```

O manual:
```bash
python3 -m venv venv
source venv/bin/activate
pip install torch torchaudio --index-url https://download.pytorch.org/whl/cpu
pip install whisperx pyannote.audio
```

## Configurar token de HuggingFace

La diarización usa **pyannote.audio**, que requiere aceptar sus términos en HuggingFace:

1. Crear cuenta en https://huggingface.co/join
2. Ir a https://huggingface.co/settings/tokens → **New token** (tipo: Read)
3. Aceptar términos en:
   - https://huggingface.co/pyannote/speaker-diarization-3.1
   - https://huggingface.co/pyannote/segmentation-3.0
4. Guardar token:
   ```bash
   # Opción A: variable de entorno (temporal)
   export HF_TOKEN=hf_xxxxxxxxxxxxx

   # Opción B: archivo local (persistente)
   echo "hf_xxxxxxxxxxxxx" > .hf_token
   ```

## Uso

```bash
# Activar entorno
source venv/bin/activate

# Un solo archivo
python3 transcribe.py audio.mp3
python3 transcribe.py reunion.m4a

# Carpeta completa
python3 transcribe.py ./mis-audios/

# Sin diarización (más rápido, sin speakers)
python3 transcribe.py audio.mp3 --no-diarization

# Especificar modelo
python3 transcribe.py audio.mp3 --model large-v3

# Carpeta de salida personalizada
python3 transcribe.py audio.mp3 --output /ruta/salida/
```

## Formatos soportados
`mp3` · `m4a` · `wav` · `ogg` · `webm` · `flac` · `mp4`

## Output

Los archivos `.txt` se guardan en `output/` junto al audio:

```
Speaker 1: Buenos días, ¿cómo están todos?

Speaker 2: Bien, gracias. Hoy vamos a hablar sobre el proyecto.

Speaker 1: Perfecto, empecemos con el resumen de la semana.
```

## Modelos disponibles

| Modelo   | Velocidad | Calidad | VRAM (GPU) |
|----------|-----------|---------|------------|
| tiny     | ⚡⚡⚡⚡  | ★★☆☆  | ~1 GB      |
| base     | ⚡⚡⚡   | ★★★☆  | ~1 GB      |
| small    | ⚡⚡     | ★★★☆  | ~2 GB      |
| **medium** (default) | ⚡ | ★★★★ | ~5 GB |
| large-v3 | 🐢       | ★★★★★ | ~10 GB     |

*En CPU todos los modelos son lentos — medium tarda ~2-4x el tiempo del audio.*

## Troubleshooting

**"No module named whisperx"** → Activa el venv: `source venv/bin/activate`

**"ffmpeg not found"** → `sudo apt install ffmpeg`

**"401 Unauthorized" (pyannote)** → Revisa tu HF_TOKEN y que aceptaste los términos de los modelos

**Audio muy largo** → Usa `--model small` para más velocidad en CPU
