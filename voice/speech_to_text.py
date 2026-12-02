from faster_whisper import WhisperModel
from functools import lru_cache
from io import BytesIO


@lru_cache(maxsize=1)
def load_model():

    return WhisperModel(
        "base",
        device="cpu",
        compute_type="int8",
        local_files_only=True
    )


def transcribe_audio(audio_bytes):

    if not audio_bytes:
        raise ValueError("No se ha recibido audio.")

    model = load_model()

    segments, info = model.transcribe(
        BytesIO(audio_bytes),
        language="en",
        beam_size=5,
        vad_filter=True,
        word_timestamps=True,
        condition_on_previous_text=False
    )

    segments = list(segments)

    text = " ".join(
        segment.text.strip()
        for segment in segments
    ).strip()

    words = []

    for segment in segments:

        for word in segment.words or []:

            words.append({
                "word": word.word.strip(),
                "start": word.start,
                "end": word.end
            })

    return {
        "text": text,
        "language": info.language,
        "duration": round(info.duration, 2),
        "word_count": len(text.split()),
        "words": words
    }
