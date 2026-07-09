"""Transcripción con AssemblyAI (incluye diarización en la nube)."""

import os
from pathlib import Path

import assemblyai as aai


def transcribe(audio_path, language: str = "es", use_diarization: bool = True) -> dict | None:
    """
    Transcribe el audio usando AssemblyAI.
    Retorna dict con estructura:
      - Con diarización: {"segments": [...], "diarized": True}
      - Sin diarización: {"segments": [...], "diarized": False}
    Retorna None si la API falla.
    """
    audio_path = Path(audio_path)
    if not audio_path.exists():
        print(f"ERROR: No existe el archivo: {audio_path}")
        return None

    api_key = os.environ.get("ASSEMBLYAI_API_KEY")
    if not api_key:
        print("ERROR: ASSEMBLYAI_API_KEY no está configurada.")
        return None

    aai.settings.api_key = api_key

    config = aai.TranscriptionConfig(
        speech_models=["universal-3-pro", "universal-2"],
        language_detection=True,
        speaker_labels=use_diarization,
    )

    try:
        transcriber = aai.Transcriber()
        transcript = transcriber.transcribe(str(audio_path), config=config)
    except Exception as e:
        print(f"ERROR AssemblyAI: {e}")
        return None

    if transcript.status == aai.TranscriptStatus.error:
        print(f"ERROR AssemblyAI: {transcript.error}")
        return None

    if use_diarization and transcript.utterances:
        speaker_map = {}
        segments = []
        for utt in transcript.utterances:
            if utt.speaker not in speaker_map:
                speaker_map[utt.speaker] = f"SPEAKER_{len(speaker_map):02d}"
            segments.append({
                "text": utt.text.strip(),
                "start": utt.start / 1000.0,
                "end": utt.end / 1000.0,
                "speaker": speaker_map[utt.speaker],
            })
        return {"segments": segments, "diarized": True}

    segments = []
    if transcript.words:
        current_text = []
        seg_start = transcript.words[0].start / 1000.0
        seg_end = seg_start

        for i, word in enumerate(transcript.words):
            current_text.append(word.text)
            seg_end = word.end / 1000.0

            is_last = (i == len(transcript.words) - 1)
            gap = 0.0
            if not is_last:
                gap = (transcript.words[i + 1].start - word.end) / 1000.0

            if is_last or gap > 1.5 or len(current_text) >= 30:
                segments.append({
                    "text": " ".join(current_text).strip(),
                    "start": seg_start,
                    "end": seg_end,
                })
                current_text = []
                if not is_last:
                    seg_start = transcript.words[i + 1].start / 1000.0
    elif transcript.text:
        segments.append({
            "text": transcript.text.strip(),
            "start": 0.0,
            "end": 0.0,
        })

    return {"segments": segments, "diarized": False}
