"""CLI: argparse y orquestación del flujo de transcripción."""

from dotenv import load_dotenv
load_dotenv()

import sys
import argparse
from pathlib import Path

import config
from engines import assemblyai as engine_assemblyai
from combiner import format_transcript, format_transcript_no_diarization, write_output


def _transcribe_file_assemblyai(
    audio_path: Path,
    output_dir: Path,
    use_diarization: bool,
) -> Path | None:
    """Transcribe con AssemblyAI (transcripción + diarización en la nube)."""
    print(f"\n[+] Transcribiendo (AssemblyAI): {audio_path.name}")
    result = engine_assemblyai.transcribe(
        audio_path, language=config.LANGUAGE, use_diarization=use_diarization,
    )
    if result is None:
        return None
    print(f"    Segmentos: {len(result['segments'])}")
    if result.get("diarized"):
        transcript = format_transcript(result["segments"])
    else:
        transcript = format_transcript_no_diarization(result["segments"])
    output_dir.mkdir(parents=True, exist_ok=True)
    output_file = output_dir / (audio_path.stem + ".txt")
    write_output(transcript, output_file)
    print(f"    Guardado en: {output_file}")
    return output_file


def _transcribe_file_api(
    audio_path: Path,
    model,
    align_model,
    align_metadata,
    diarize_pipeline,
    output_dir: Path,
    use_diarization: bool,
    device: str,
    load_local_models_fn,
) -> Path:
    """Transcribe con Whisper API; si falla, hace fallback a engine local."""
    from engines import whisper_api as engine_api
    from diarizer import diarize
    print(f"\n[+] Transcribiendo (API): {audio_path.name}")
    result = engine_api.transcribe(audio_path, language=config.LANGUAGE)
    if result is None:
        print("    [!] API falló, usando engine local como fallback...")
        load_local_models_fn()
        return transcribe_file(
            audio_path,
            model,
            align_model,
            align_metadata,
            diarize_pipeline,
            output_dir,
            use_diarization,
            device,
        )
    print(f"    Segmentos: {len(result['segments'])}")
    # API ya retorna timestamps alineados, no hay align()
    result_aligned = result
    if use_diarization and diarize_pipeline is not None:
        print("    Diarizando (identificando speakers)...")
        segments_with_speakers = diarize(diarize_pipeline, audio_path, result_aligned)
        transcript = format_transcript(segments_with_speakers)
    else:
        transcript = format_transcript_no_diarization(result_aligned["segments"])
    output_dir.mkdir(parents=True, exist_ok=True)
    output_file = output_dir / (audio_path.stem + ".txt")
    write_output(transcript, output_file)
    print(f"    Guardado en: {output_file}")
    return output_file


def transcribe_file(
    audio_path: Path,
    model,
    align_model,
    align_metadata,
    diarize_pipeline,
    output_dir: Path,
    use_diarization: bool,
    device: str,
) -> Path:
    """Transcribe un único archivo de audio y guarda el .txt resultante."""
    print(f"\n[+] Transcribiendo: {audio_path.name}")

    # 1. Transcripción
    from engines import local as engine_local
    from diarizer import diarize
    result = engine_local.transcribe(
        audio_path, model, config.LANGUAGE, config.BATCH_SIZE
    )
    print(f"    Segmentos: {len(result['segments'])}")

    # 2. Alineación de timestamps
    result_aligned = engine_local.align(
        result, align_model, align_metadata, audio_path, device
    )

    # 3. Diarización (opcional)
    if use_diarization and diarize_pipeline is not None:
        print("    Diarizando (identificando speakers)...")
        segments_with_speakers = diarize(diarize_pipeline, audio_path, result_aligned)
        transcript = format_transcript(segments_with_speakers)
    else:
        transcript = format_transcript_no_diarization(result_aligned["segments"])

    # 4. Guardar .txt
    output_dir.mkdir(parents=True, exist_ok=True)
    output_file = output_dir / (audio_path.stem + ".txt")
    write_output(transcript, output_file)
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
  python3 transcribe.py audio.mp3 --engine api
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
        default=config.MODEL,
        choices=["tiny", "base", "small", "medium", "large-v2", "large-v3"],
        help=f"Modelo whisper (default: {config.MODEL})",
    )
    parser.add_argument(
        "--output",
        default=None,
        help="Carpeta de salida (default: ./output/)",
    )
    parser.add_argument(
        "--engine",
        default=config.DEFAULT_ENGINE,
        choices=[config.ENGINE_LOCAL, config.ENGINE_API, config.ENGINE_ASSEMBLYAI],
        help="Motor de transcripción: 'local' (Whisper en CPU, gratis), 'api' (Whisper API de OpenAI, rápido) o 'assemblyai' (transcripción + diarización en la nube)",
    )
    args = parser.parse_args()

    # Verificar OPENAI_API_KEY si se usa engine api
    if args.engine == config.ENGINE_API:
        if not config.get_openai_api_key():
            print("ERROR: --engine api requiere la variable de entorno OPENAI_API_KEY.")
            print("Configura con: export OPENAI_API_KEY=\"sk-...\"")
            sys.exit(1)

    # Verificar ASSEMBLYAI_API_KEY si se usa engine assemblyai
    if args.engine == config.ENGINE_ASSEMBLYAI:
        if not config.get_assemblyai_api_key():
            print("ERROR: --engine assemblyai requiere la variable de entorno ASSEMBLYAI_API_KEY.")
            print("Configura con: export ASSEMBLYAI_API_KEY=\"tu_key_aquí\"")
            sys.exit(1)

    # AssemblyAI no necesita whisperX, torch ni modelos locales
    if args.engine == config.ENGINE_ASSEMBLYAI:
        device = "cpu"
    else:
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
        if input_path.suffix.lower() not in config.SUPPORTED_FORMATS:
            print(f"ERROR: Formato no soportado: {input_path.suffix}")
            print(f"Formatos válidos: {', '.join(config.SUPPORTED_FORMATS)}")
            sys.exit(1)
        audio_files = [input_path]
        base_output = input_path.parent / config.OUTPUT_DIR
    elif input_path.is_dir():
        audio_files = sorted(
            f for f in input_path.iterdir() if f.suffix.lower() in config.SUPPORTED_FORMATS
        )
        if not audio_files:
            print(f"ERROR: No se encontraron audios en: {input_path}")
            print(f"Formatos válidos: {', '.join(config.SUPPORTED_FORMATS)}")
            sys.exit(1)
        base_output = input_path / config.OUTPUT_DIR
    else:
        print(f"ERROR: {input_path} no es un archivo ni carpeta válida")
        sys.exit(1)

    output_dir = Path(args.output).expanduser().resolve() if args.output else base_output

    print(f"[*] Archivos a procesar: {len(audio_files)}")
    print(f"[*] Carpeta de salida:   {output_dir}")
    print(f"[*] Motor: {args.engine}")

    # Cargar modelo whisper y alineación (solo para engine local, o fallback de api)
    model, align_model, align_metadata = None, None, None
    if args.engine == config.ENGINE_LOCAL:
        print(f"\n[*] Cargando modelo '{args.model}'...")
        model = whisperx.load_model(
            args.model, device, compute_type=compute_type, language=config.LANGUAGE
        )
        print("[*] Cargando modelo de alineación...")
        align_model, align_metadata = whisperx.load_align_model(
            language_code=config.LANGUAGE, device=device
        )

    # Cargar modelo de diarización (no necesario para AssemblyAI, que diariza en la nube)
    use_diarization = not args.no_diarization
    diarize_pipeline = None
    if use_diarization and args.engine != config.ENGINE_ASSEMBLYAI:
        hf_token = config.get_hf_token()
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
            from diarizer import load_pipeline
            print("[*] Cargando modelo de diarización (pyannote)...")
            diarize_pipeline = load_pipeline(hf_token, device)

    def _load_local_models():
        """Carga modelos Whisper local y de alineación (lazy, para fallback)."""
        nonlocal model, align_model, align_metadata, device
        if model is None:
            import whisperx as _wx
            import torch as _torch
            device = "cuda" if _torch.cuda.is_available() else "cpu"
            _ct = "float16" if device == "cuda" else "int8"
            print(f"\n[*] Cargando modelo '{args.model}' (fallback)...")
            model = _wx.load_model(
                args.model, device, compute_type=_ct, language=config.LANGUAGE
            )
            print("[*] Cargando modelo de alineación...")
            align_model, align_metadata = _wx.load_align_model(
                language_code=config.LANGUAGE, device=device
            )

    # Procesar archivos
    results = []
    errors = []
    for audio_path in audio_files:
        try:
            if args.engine == config.ENGINE_ASSEMBLYAI:
                out = _transcribe_file_assemblyai(
                    audio_path,
                    output_dir,
                    use_diarization,
                )
                if out is None:
                    print("    [!] AssemblyAI falló, intentando con engine local como fallback...")
                    _load_local_models()
                    out = transcribe_file(
                        audio_path,
                        model,
                        align_model,
                        align_metadata,
                        diarize_pipeline,
                        output_dir,
                        use_diarization,
                        device,
                    )
            elif args.engine == config.ENGINE_API:
                out = _transcribe_file_api(
                    audio_path,
                    model,
                    align_model,
                    align_metadata,
                    diarize_pipeline,
                    output_dir,
                    use_diarization,
                    device,
                    _load_local_models,
                )
            else:
                out = transcribe_file(
                    audio_path,
                    model,
                    align_model,
                    align_metadata,
                    diarize_pipeline,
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
