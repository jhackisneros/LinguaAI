import streamlit as st

from database.profile import (
    get_profile,
    save_profile
)


def show_profile():

    profile = get_profile()

    languages = [
        "Espanol",
        "Darija marroqui",
        "Arabe",
        "Francais",
        "Portugues",
        "Deutsch",
        "Italiano",
        "Chinese",
        "English",
        "Other"
    ]

    accents = ["British", "American"]

    levels = ["A1", "A2", "B1", "B2", "C1", "C2"]

    goals = [
        "General conversation",
        "University studies",
        "Professional English",
        "Travel",
        "Exam preparation"
    ]

    def selected(options, value):
        return options.index(value) if value in options else 0

    st.header("Mi perfil")

    with st.form("user_profile_form"):

        native_language = st.selectbox(
            "Lengua materna",
            languages,
            index=selected(
                languages,
                profile["native_language"]
            )
        )

        st.text_input(
            "Idioma de aprendizaje",
            value="English",
            disabled=True
        )

        accent = st.selectbox(
            "Acento preferido",
            accents,
            index=selected(accents, profile["accent"])
        )

        target_level = st.selectbox(
            "Nivel objetivo",
            levels,
            index=selected(levels, profile["target_level"])
        )

        goal = st.selectbox(
            "Objetivo de aprendizaje",
            goals,
            index=selected(goals, profile["goal"])
        )

        submitted = st.form_submit_button(
            "Guardar mi perfil"
        )

        if submitted:

            save_profile({
                "native_language": native_language,
                "target_language": "English",
                "accent": accent,
                "target_level": target_level,
                "goal": goal
            })

            st.success("Perfil guardado correctamente.")

    st.caption(
        "Tu perfil se guarda en tu ordenador. "
        "En modo online, tus preferencias de aprendizaje "
        "se utilizan para personalizar las consultas a Groq."
    )
