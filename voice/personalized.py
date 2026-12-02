from database.profile import get_profile
from database.voice_settings import get_voice_settings
from voice.text_to_speech import generate_voice


def get_selected_voice():

    profile = get_profile()
    settings = get_voice_settings()

    accent = profile["accent"]
    gender = settings["gender"]

    voices = {
        ("British", "Femenina"): "britanica_femenina",
        ("British", "Masculina"): "britanica_masculina",
        ("American", "Femenina"): "americana_femenina",
        ("American", "Masculina"): "americana_masculina"
    }

    return voices.get(
        (accent, gender),
        "americana_femenina"
    )


def generate_personalized_voice(text):

    settings = get_voice_settings()

    return generate_voice(
        text,
        voice=get_selected_voice(),
        speed=settings["speed"]
    )
