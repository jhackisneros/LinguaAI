from voice.text_to_speech import generate_voice
from pathlib import Path

voices = [
    "americana_femenina",
    "americana_masculina",
    "britanica_femenina",
    "britanica_masculina"
]

output = Path("tests/voice_samples")
output.mkdir(parents=True, exist_ok=True)

text = (
    "Hello! Welcome to LinguaAI. "
    "I am your personal English teacher. "
    "Let's learn English together."
)

for voice in voices:

    print(f"Probando voz: {voice}")

    try:

        audio = generate_voice(text, voice=voice)

        file = output / f"{voice}.wav"

        file.write_bytes(audio)

        print(f"Audio generado: {file}")

    except Exception as error:

        print(f"Error: {error}")

print("Pruebas finalizadas.")
