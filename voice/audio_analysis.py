def analyze_speech(result):

    duration = result["duration"]
    word_count = result["word_count"]
    words = result.get("words", [])

    wpm = (
        round(word_count / duration * 60, 1)
        if duration > 0 else 0
    )

    pauses = []

    for i in range(1, len(words)):

        gap = words[i]["start"] - words[i - 1]["end"]

        if gap >= 0.5:
            pauses.append(round(gap, 2))

    total_pauses = round(sum(pauses), 2)

    average_pause = (
        round(total_pauses / len(pauses), 2)
        if pauses else 0
    )

    pause_percentage = (
        round(total_pauses / duration * 100, 1)
        if duration > 0 else 0
    )

    return {
        "duration": duration,
        "word_count": word_count,
        "wpm": wpm,
        "pause_count": len(pauses),
        "total_pauses": total_pauses,
        "average_pause": average_pause,
        "pause_percentage": pause_percentage,
        "long_pauses": sum(p >= 2 for p in pauses),
        "pauses": pauses
    }
