"""Formato de transcripción y escritura de salida."""

from pathlib import Path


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


def write_output(transcript: str, output_path: Path) -> None:
    """Escribe el texto en el archivo .txt en UTF-8."""
    output_path.write_text(transcript, encoding="utf-8")
