from pathlib import Path
from voice.phonetic_comparison import compare_phonemes

folder = Path("tests/voice_samples")

reference = (
    folder / "britanica_femenina.wav"
).read_bytes()

student = (
    folder / "britanica_masculina.wav"
).read_bytes()

print("PRUEBA 1: MISMO AUDIO")

result = compare_phonemes(reference, reference)

print("Coincidencia:", result["score"], "%")

print()
print("PRUEBA 2: VOCES DIFERENTES")

result = compare_phonemes(reference, student)

print("Coincidencia:", result["score"], "%")
print("Referencia:", result["reference_phonemes"])
print("Comparacion:", result["student_phonemes"])

print()
print("DIFERENCIAS DETECTADAS")

for item in result["differences"]:

    if item["status"] != "equal":

        print(item)
