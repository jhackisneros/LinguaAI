import pyttsx3
import tempfile
from pathlib import Path


def generate_voice(text):

    if not text.strip():
        raise ValueError("El texto esta vacio.")

    with tempfile.TemporaryDirectory() as folder:

        output = Path(folder) / "response.wav"

        engine = pyttsx3.init()

        voices = engine.getProperty("voices")

        for voice in voices:

            name = voice.name.lower()

            if "english" in name:
                engine.setProperty("voice", voice.id)
                break

        engine.setProperty("rate", 150)
        engine.setProperty("volume", 1.0)

        engine.save_to_file(text, str(output))
        engine.runAndWait()
        engine.stop()

        return output.read_bytes()
