"""Transcripción con Whisper API de OpenAI."""

from pathlib import Path

from openai import OpenAI


def transcribe(audio_path, language: str = "es") -> dict | None:
    """
    Transcribe el audio usando Whisper API de OpenAI.
    Retorna dict con estructura: {"segments": [{"text": "...", "start": float, "end": float}, ...]}
    Retorna None si la API falla.
    """
    audio_path = Path(audio_path)
    if not audio_path.exists():
        print(f"ERROR: No existe el archivo: {audio_path}")
        return None

    try:
        client = OpenAI()
        with open(audio_path, "rb") as audio_file:
            response = client.audio.transcriptions.create(
                file=audio_file,
                model="whisper-1",
                language=language,
                response_format="verbose_json",
                timestamp_granularities=["segment"],
            )
    except Exception as e:
        print(f"ERROR Whisper API: {e}")
        return None

    # La API retorna el objeto con .segments; normalizar a dict para compatibilidad
    raw_segments = response.segments if hasattr(response, "segments") else response.get("segments", [])
    segments = []
    for seg in raw_segments:
        text = seg.text if hasattr(seg, "text") else seg.get("text", "")
        start = seg.start if hasattr(seg, "start") else seg.get("start", 0)
        end = seg.end if hasattr(seg, "end") else seg.get("end", 0)
        segments.append({
            "text": str(text).strip(),
            "start": float(start),
            "end": float(end),
        })
    return {"segments": segments}
