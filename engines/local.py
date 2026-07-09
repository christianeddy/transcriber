"""Transcripción con Whisper local y alineación WhisperX."""

import whisperx


def transcribe(audio_path, model, language: str, batch_size: int) -> dict:
    """Transcribe el audio y retorna result (dict con 'segments')."""
    return model.transcribe(str(audio_path), language=language, batch_size=batch_size)


def align(result: dict, align_model, align_metadata, audio_path, device: str) -> dict:
    """Alinea timestamps y retorna result con segmentos alineados."""
    return whisperx.align(
        result["segments"],
        align_model,
        align_metadata,
        str(audio_path),
        device,
        return_char_alignments=False,
    )
