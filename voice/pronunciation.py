import re
from difflib import SequenceMatcher


def normalize_text(text):

    return re.findall(
        r"[a-z]+(?:'[a-z]+)?",
        text.lower().replace("’", "'")
    )


def compare_pronunciation(reference, transcription):

    expected = normalize_text(reference)
    spoken = normalize_text(transcription)

    matcher = SequenceMatcher(
        None,
        expected,
        spoken,
        autojunk=False
    )

    results = []

    for tag, i1, i2, j1, j2 in matcher.get_opcodes():

        results.append({
            "status": tag,
            "expected": " ".join(expected[i1:i2]),
            "spoken": " ".join(spoken[j1:j2])
        })

    score = round(matcher.ratio() * 100, 1)

    return {
        "score": score,
        "reference": reference,
        "transcription": transcription,
        "comparison": results
    }
