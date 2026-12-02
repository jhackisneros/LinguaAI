from difflib import SequenceMatcher

from voice.phonetics import recognize_phonemes


def compare_phonemes(reference_audio, student_audio):

    reference = recognize_phonemes(reference_audio)
    student = recognize_phonemes(student_audio)

    expected = reference["phonemes"]
    spoken = student["phonemes"]

    if not expected or not spoken:
        raise ValueError("No hay suficientes fonemas detectados.")

    matcher = SequenceMatcher(
        None,
        expected,
        spoken,
        autojunk=False
    )

    differences = []

    for tag, i1, i2, j1, j2 in matcher.get_opcodes():

        differences.append({
            "status": tag,
            "expected": " ".join(expected[i1:i2]),
            "spoken": " ".join(spoken[j1:j2])
        })

    score = round(matcher.ratio() * 100, 1)

    return {
        "score": score,
        "reference_phonemes": reference["phonetic_text"],
        "student_phonemes": student["phonetic_text"],
        "differences": differences
    }
