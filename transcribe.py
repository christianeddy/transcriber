#!/usr/bin/env python3
"""
transcribe.py — Transcripción de audio con diarización usando whisperX
Uso:
    python3 transcribe.py audio.mp3
    python3 transcribe.py ./carpeta-de-audios/
"""

import sys
import os
import argparse
from pathlib import Path

SUPPORTED_FORMATS = {".mp3", ".m4a", ".wav", ".ogg", ".webm", ".flac", ".mp4"}
OUTPUT_DIR = "output"
LANGUAGE = "es"
MODEL = "medium"


def get_hf_token() -> str | None:
    """Lee el token de HuggingFace desde variable de entorno o archivo local."""
    token = os.environ.get("HF_TOKEN")
    if token:
        return token
    token_file = Path(__file__).parent / ".hf_token"
    if token_file.exists():
        return token_file.read_text().strip()
    return None


def format_transcript(segments_with_speakers) -> str:
    """Convierte segmentos en texto limpio con formato 'Speaker X: texto'."""
    lines = []
    current_speaker = None
    current_text = []

    for seg in segments_with_speakers:
        speaker = seg.get("speaker", "Speaker desconocido")
        text = seg.get("text", "").strip()
        if not text:
            continue

        if speaker != current_speaker:
            if current_text:
                lines.append(f"{current_speaker}: {' '.join(current_text)}")
            current_speaker = speaker
            current_text = [text]
        else:
            current_text.append(text)

    # Último bloque
    if current_text and current_speaker:
        lines.append(f"{current_speaker}: {' '.join(current_text)}")

    return "\n\n".join(lines)


def format_transcript_no_diarization(segments) -> str:
    """Formato sin diarización (texto plano)."""
    return " ".join(seg.get("text", "").strip() for seg in segments if seg.get("text", "").strip())


def transcribe_file(
    audio_path: Path,
    model,
    align_model,
    align_metadata,
    diarize_model,
    output_dir: Path,
    use_diarization: bool,
    device: str,
) -> Path:
    """Transcribe un único archivo de audio y guarda el .txt resultante."""
    import whisperx

    print(f"\n[+] Transcribiendo: {audio_path.name}")

    # 1. Transcripción
    result = model.transcribe(str(audio_path), language=LANGUAGE, batch_size=8)
    print(f"    Segmentos: {len(result['segments'])}")

    # 2. Alineación de timestamps
    result_aligned = whisperx.align(
        result["segments"],
        align_model,
        align_metadata,
        str(audio_path),
        device,
        return_char_alignments=False,
    )

    # 3. Diarización (opcional)
    if use_diarization and diarize_model is not None:
        print("    Diarizando (identificando speakers)...")
        diarize_segments = diarize_model(str(audio_path))
        result_diarized = whisperx.assign_word_speakers(diarize_segments, result_aligned)
        transcript = format_transcript(result_diarized["segments"])
    else:
        transcript = format_transcript_no_diarization(result_aligned["segments"])

    # 4. Guardar .txt
    output_dir.mkdir(parents=True, exist_ok=True)
    output_file = output_dir / (audio_path.stem + ".txt")
    output_file.write_text(transcript, encoding="utf-8")
    print(f"    Guardado en: {output_file}")
    return output_file


def main():
    parser = argparse.ArgumentParser(
        description="Transcripción de audio con diarización (whisperX)",
        formatter_class=argparse.RawDescriptionHelpFormatter,
        epilog="""
Ejemplos:
  python3 transcribe.py audio.mp3
  python3 transcribe.py ./mis-audios/
  python3 transcribe.py audio.mp3 --no-diarization
        """,
    )
    parser.add_argument("input", help="Archivo de audio o carpeta con audios")
    parser.add_argument(
        "--no-diarization",
        action="store_true",
        help="Desactivar identificación de speakers",
    )
    parser.add_argument(
        "--model",
        default=MODEL,
        choices=["tiny", "base", "small", "medium", "large-v2", "large-v3"],
        help=f"Modelo whisper (default: {MODEL})",
    )
    parser.add_argument(
        "--output",
        default=None,
        help="Carpeta de salida (default: ./output/)",
    )
    args = parser.parse_args()

    # Importar whisperX después de parsear args (falla informativa)
    try:
        import whisperx
    except ImportError:
        print("ERROR: whisperX no está instalado.")
        print("Instala con: pip install whisperx")
        sys.exit(1)

    import torch

    device = "cuda" if torch.cuda.is_available() else "cpu"
    compute_type = "float16" if device == "cuda" else "int8"
    print(f"[*] Usando dispositivo: {device.upper()} | compute_type: {compute_type}")

    # Resolver input
    input_path = Path(args.input).expanduser().resolve()
    if not input_path.exists():
        print(f"ERROR: No existe: {input_path}")
        sys.exit(1)

    # Resolver archivos a procesar
    if input_path.is_file():
        if input_path.suffix.lower() not in SUPPORTED_FORMATS:
            print(f"ERROR: Formato no soportado: {input_path.suffix}")
            print(f"Formatos válidos: {', '.join(SUPPORTED_FORMATS)}")
            sys.exit(1)
        audio_files = [input_path]
        base_output = input_path.parent / OUTPUT_DIR
    elif input_path.is_dir():
        audio_files = sorted(
            f for f in input_path.iterdir() if f.suffix.lower() in SUPPORTED_FORMATS
        )
        if not audio_files:
            print(f"ERROR: No se encontraron audios en: {input_path}")
            print(f"Formatos válidos: {', '.join(SUPPORTED_FORMATS)}")
            sys.exit(1)
        base_output = input_path / OUTPUT_DIR
    else:
        print(f"ERROR: {input_path} no es un archivo ni carpeta válida")
        sys.exit(1)

    output_dir = Path(args.output).expanduser().resolve() if args.output else base_output

    print(f"[*] Archivos a procesar: {len(audio_files)}")
    print(f"[*] Carpeta de salida:   {output_dir}")

    # Cargar modelo whisper
    print(f"\n[*] Cargando modelo '{args.model}'...")
    model = whisperx.load_model(args.model, device, compute_type=compute_type, language=LANGUAGE)

    # Cargar modelo de alineación
    print("[*] Cargando modelo de alineación...")
    align_model, align_metadata = whisperx.load_align_model(language_code=LANGUAGE, device=device)

    # Cargar modelo de diarización
    use_diarization = not args.no_diarization
    diarize_model = None
    if use_diarization:
        hf_token = get_hf_token()
        if not hf_token:
            print("\n[!] AVISO: No se encontró token de HuggingFace.")
            print("    La diarización requiere aceptar los términos de pyannote.audio.")
            print("    Opciones:")
            print("    1. Exporta: export HF_TOKEN=tu_token_aquí")
            print("    2. Crea el archivo .hf_token con tu token")
            print("    3. Continúa sin diarización con --no-diarization\n")
            resp = input("    ¿Continuar sin diarización? [S/n]: ").strip().lower()
            if resp in ("", "s", "si", "sí", "y", "yes"):
                use_diarization = False
            else:
                print("    Por favor configura HF_TOKEN y vuelve a ejecutar.")
                sys.exit(1)
        else:
            print("[*] Cargando modelo de diarización (pyannote)...")
            from whisperx.diarize import DiarizationPipeline
            diarize_model = DiarizationPipeline(
                model_name="pyannote/speaker-diarization-3.1",
                token=hf_token,
                device=device,
            )

    # Procesar archivos
    results = []
    errors = []
    for audio_path in audio_files:
        try:
            out = transcribe_file(
                audio_path,
                model,
                align_model,
                align_metadata,
                diarize_model,
                output_dir,
                use_diarization,
                device,
            )
            results.append(out)
        except Exception as e:
            print(f"    ERROR procesando {audio_path.name}: {e}")
            errors.append((audio_path, e))

    # Resumen
    print(f"\n{'='*50}")
    print(f"RESUMEN: {len(results)} transcripciones completadas, {len(errors)} errores")
    for r in results:
        print(f"  ✓ {r}")
    for path, err in errors:
        print(f"  ✗ {path.name}: {err}")
    print("="*50)


if __name__ == "__main__":
    main()
