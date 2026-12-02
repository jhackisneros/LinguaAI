from kokoro import KPipeline
from functools import lru_cache
from threading import Lock
from io import BytesIO

import numpy as np
import soundfile as sf

from voice.legacy_tts import generate_voice as legacy_voice

VOICES = {
    "americana_femenina": ("a", "af_heart"),
    "americana_masculina": ("a", "am_michael"),
    "britanica_femenina": ("b", "bf_emma"),
    "britanica_masculina": ("b", "bm_george")
}

voice_lock = Lock()


@lru_cache(maxsize=2)
def load_pipeline(language):

    return KPipeline(
        lang_code=language,
        device="cpu"
    )


def generate_voice(
    text,
    voice="americana_femenina",
    speed=1.0
):

    if not text.strip():
        raise ValueError("El texto esta vacio.")

    try:

        language, voice_id = VOICES[voice]

        with voice_lock:

            pipeline = load_pipeline(language)

            generator = pipeline(
                text,
                voice=voice_id,
                speed=speed
            )

            chunks = [
                audio.cpu().numpy()
                for _, _, audio in generator
                if audio is not None
            ]

        if not chunks:
            raise ValueError("No se ha generado audio.")

        output = BytesIO()

        sf.write(
            output,
            np.concatenate(chunks),
            24000,
            format="WAV"
        )

        return output.getvalue()

    except Exception as error:

        print(f"Error Kokoro: {error}")
        print("Utilizando motor de voz alternativo.")

        return legacy_voice(text)
