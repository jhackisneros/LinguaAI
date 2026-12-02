from kokoro import KPipeline
import soundfile as sf
import numpy as np

pipeline = KPipeline(
    lang_code="a",
    device="cpu"
)

text = """
Hello! Welcome to Lingua AI.
I am your personal English teacher.
Today, we are going to practice English together.
Tell me, what would you like to learn?
"""

generator = pipeline(
    text,
    voice="af_heart",
    speed=0.95
)

chunks = []

for _, _, audio in generator:
    chunks.append(audio.cpu().numpy())

sf.write(
    "test_voice.wav",
    np.concatenate(chunks),
    24000
)

print("Voz generada correctamente.")
