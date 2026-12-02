import streamlit as st

from database.voice_settings import (
    get_voice_settings,
    save_voice_settings
)

from database.profile import get_profile
from voice.personalized import generate_personalized_voice


def show_voice_settings():

    st.divider()
    st.header("Configuracion de voz")

    settings = get_voice_settings()
    profile = get_profile()

    st.caption(
        f"Acento seleccionado: {profile['accent']}"
    )

    genders = ["Femenina", "Masculina"]

    with st.form("voice_settings_form"):

        gender = st.radio(
            "Tipo de voz",
            genders,
            index=genders.index(settings["gender"]),
            horizontal=True
        )

        speed = st.slider(
            "Velocidad de voz",
            min_value=0.75,
            max_value=1.25,
            value=float(settings["speed"]),
            step=0.05
        )

        if st.form_submit_button("Guardar preferencias de voz"):

            save_voice_settings(gender, speed)

            st.success("Preferencias guardadas.")

    if st.button("Escuchar mi profesor"):

        try:

            with st.spinner("Generando voz..."):

                audio = generate_personalized_voice(
                    "Hello! I am your personal English teacher. "
                    "Welcome to LinguaAI. Let's learn together."
                )

            st.audio(audio, format="audio/wav")

        except Exception as error:

            st.error(str(error))
