PHONETIC_TIPS = {
    "\u03b8": {
        "description": "TH sin vibracion",
        "tip": "Coloca suavemente la lengua entre los dientes y deja salir el aire.",
        "examples": "think, three, thank, thing"
    },
    "\u00f0": {
        "description": "TH con vibracion",
        "tip": "Coloca la lengua entre los dientes y haz vibrar las cuerdas vocales.",
        "examples": "this, that, those, together"
    },
    "p": {
        "description": "Sonido P",
        "tip": "Junta los labios y libera el aire sin vibracion vocal.",
        "examples": "pen, Peter, people, park"
    },
    "b": {
        "description": "Sonido B",
        "tip": "Junta los labios y utiliza la vibracion de las cuerdas vocales.",
        "examples": "book, blue, baby, bag"
    },
    "v": {
        "description": "Sonido V",
        "tip": "Coloca los dientes superiores sobre el labio inferior y produce vibracion.",
        "examples": "very, visit, voice, five"
    },
    "f": {
        "description": "Sonido F",
        "tip": "Deja pasar el aire entre los dientes superiores y el labio inferior sin vibracion.",
        "examples": "fine, food, friend, four"
    },
    "\u026a": {
        "description": "Vocal de ship",
        "tip": "Pronuncia una vocal relajada y relativamente corta.",
        "examples": "ship, sit, bit, live"
    },
    "i\u02d0": {
        "description": "Vocal de sheep",
        "tip": "Eleva la lengua hacia delante y produce una vocal mas cerrada.",
        "examples": "sheep, seat, beat, leave"
    },
    "\u0283": {
        "description": "Sonido SH",
        "tip": "Redondea ligeramente los labios y deja salir el aire.",
        "examples": "ship, shop, she, fish"
    }
}


def get_phonetic_recommendations(result):

    recommendations = []
    detected = set()

    for item in result["differences"]:

        if item["status"] not in ["replace", "delete"]:
            continue

        for phoneme in item["expected"].split():

            if phoneme in PHONETIC_TIPS and phoneme not in detected:

                recommendations.append({
                    "phoneme": phoneme,
                    **PHONETIC_TIPS[phoneme]
                })

                detected.add(phoneme)

    return recommendations[:4]
