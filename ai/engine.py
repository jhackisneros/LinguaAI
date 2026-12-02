from ai.personalization import personalize_prompt
import streamlit as st

from ai import offline
from ai import online

from groq import (
    APIConnectionError,
    APITimeoutError,
    RateLimitError
)

from core.connectivity import has_internet


def generate_response(prompt, schema=None):
    prompt = personalize_prompt(prompt)

    mode = st.session_state.get("ai_mode", "offline")

    if mode == "offline":

        print("[LinguaAI] Motor OFFLINE: Ollama")

        st.session_state["last_engine"] = "Ollama"

        return offline.generate_response(prompt, schema)

    if not has_internet():

        raise ValueError(
            "No hay Internet. Activa el modo sin conexion."
        )

    try:

        print("[LinguaAI] Motor ONLINE: Groq")

        result = online.generate_response(prompt, schema)

        st.session_state["last_engine"] = "Groq"

        return result

    except RateLimitError:

        raise ValueError(
            "Cuota gratuita agotada. Activa el modo offline."
        )

    except (APIConnectionError, APITimeoutError):

        raise ValueError(
            "Groq no esta disponible. Activa el modo offline."
        )


def evaluate_text(text):

    return offline.evaluate_text(
        text,
        generator=generate_response
    )

