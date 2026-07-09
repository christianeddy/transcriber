"""Carga de DiarizationPipeline y asignación de speakers."""

import whisperx
from whisperx.diarize import DiarizationPipeline


def load_pipeline(hf_token: str, device: str) -> DiarizationPipeline:
    """Carga y retorna el pipeline de diarización (pyannote)."""
    return DiarizationPipeline(
        model_name="pyannote/speaker-diarization-3.1",
        token=hf_token,
        device=device,
    )


def diarize(pipeline: DiarizationPipeline, audio_path, result_aligned: dict) -> list:
    """Asigna speakers a los segmentos alineados. Retorna lista de segmentos con 'speaker'."""
    diarize_segments = pipeline(str(audio_path))
    result_diarized = whisperx.assign_word_speakers(diarize_segments, result_aligned)
    return result_diarized["segments"]
