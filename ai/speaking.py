from ai.engine import evaluate_text
from voice.audio_analysis import analyze_speech


def evaluate_speaking(transcription):

    text = transcription["text"]

    if not text.strip():
        raise ValueError("No se ha detectado voz.")

    statistics = analyze_speech(transcription)

    evaluation = None

    if statistics["word_count"] >= 50:
        evaluation = evaluate_text(text)

    return {
        "transcription": text,
        "statistics": statistics,
        "evaluation": evaluation
    }

