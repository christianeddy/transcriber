#!/usr/bin/env bash
# setup.sh — Configuración inicial del entorno de transcripción
set -e

SCRIPT_DIR="$(cd "$(dirname "${BASH_SOURCE[0]}")" && pwd)"
cd "$SCRIPT_DIR"

echo "=== Setup: Transcriber con whisperX ==="

# 1. Verificar ffmpeg
if ! command -v ffmpeg &>/dev/null; then
    echo "[!] ffmpeg no encontrado. Instalando..."
    sudo apt-get update -qq && sudo apt-get install -y ffmpeg
    echo "[+] ffmpeg instalado"
else
    echo "[+] ffmpeg OK: $(ffmpeg -version 2>&1 | head -1)"
fi

# 2. Crear venv si no existe
if [ ! -d "venv" ]; then
    echo "[*] Creando entorno virtual..."
    python3 -m venv venv
fi

# 3. Actualizar pip
echo "[*] Actualizando pip..."
./venv/bin/pip install --upgrade pip setuptools wheel -q

# 4. PyTorch (CPU)
echo "[*] Instalando PyTorch (CPU)..."
./venv/bin/pip install torch torchaudio --index-url https://download.pytorch.org/whl/cpu -q

# 5. whisperX
echo "[*] Instalando whisperX..."
./venv/bin/pip install whisperx -q

# 6. pyannote (diarización)
echo "[*] Instalando pyannote.audio..."
./venv/bin/pip install pyannote.audio -q

echo ""
echo "=== Setup completado ==="
echo ""
echo "SIGUIENTE PASO — Token de HuggingFace:"
echo "  1. Ve a: https://huggingface.co/settings/tokens"
echo "  2. Crea un token de tipo 'read'"
echo "  3. Acepta los términos de:"
echo "     - https://huggingface.co/pyannote/speaker-diarization-3.1"
echo "     - https://huggingface.co/pyannote/segmentation-3.0"
echo "  4. Guarda tu token:"
echo "     export HF_TOKEN=hf_xxxxx"
echo "     # o créalo en el archivo .hf_token:"
echo "     echo 'hf_xxxxx' > .hf_token"
echo ""
echo "Uso:"
echo "  ./venv/bin/python3 transcribe.py audio.mp3"
echo "  ./venv/bin/python3 transcribe.py ./mis-audios/"
