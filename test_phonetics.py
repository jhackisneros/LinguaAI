from pathlib import Path
from voice.phonetics import recognize_phonemes

path = Path(
    "tests/voice_samples/britanica_femenina.wav"
)

print("Iniciando prueba de reconocimiento fonetico...")
print("Archivo:", path)

result = recognize_phonemes(path.read_bytes())

print()
print("RESULTADO FONETICO")
print("------------------")
print("Duracion:", result["duration"])
print("Fonemas:", result["phonetic_text"])
print("Total de simbolos:", len(result["phonemes"]))
