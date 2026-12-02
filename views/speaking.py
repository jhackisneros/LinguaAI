from database.history import save_evaluation
import streamlit as st

from voice.speech_to_text import transcribe_audio
from ai.speaking import evaluate_speaking


def show_speaking():

    st.title("Evaluación oral")

    st.caption(
        "Analiza tu expresión oral mediante inteligencia artificial."
    )

    st.info("Audio local. En modo online, la transcripcion se envia a Groq.")

    st.markdown("### Tema de conversación")

    st.markdown(
        "Introduce yourself. Talk about your hobbies, "
        "your daily routine and your future plans."
    )

    st.caption(
        "Intenta hablar durante al menos 60 segundos."
    )

    audio = st.audio_input(
        "Graba tu respuesta en inglés",
        key="speaking_recording"
    )

    if not audio:
        return

    audio_bytes = audio.getvalue()

    if st.button("Analizar mi expresión oral"):

        try:

            with st.spinner("Transcribiendo tu voz..."):

                transcription = transcribe_audio(audio_bytes)

            with st.spinner("Analizando tu expresión oral..."):

                result = evaluate_speaking(transcription)

            evaluation = result.get("evaluation") or {}
            save_evaluation(
                activity="Oral",
                level=evaluation.get("nivel"),
                engine=st.session_state.get("last_engine", "Local") if evaluation else "Whisper local",
                duration=result["statistics"]["duration"],
                details=result
            )
            st.session_state["oral_result"] = result
            st.session_state["oral_audio"] = audio_bytes

        except Exception as error:

            st.error(f"Error durante el análisis: {error}")

    if (
        "oral_result" not in st.session_state
        or st.session_state.get("oral_audio") != audio_bytes
    ):
        return

    result = st.session_state["oral_result"]
    stats = result["statistics"]
    evaluation = result["evaluation"]

    st.divider()

    st.subheader("Tu transcripción")

    st.write(result["transcription"])

    st.subheader("Estadísticas del habla")

    col1, col2, col3 = st.columns(3)

    col1.metric("Duración", f'{stats["duration"]} s')
    col2.metric("Palabras", stats["word_count"])
    col3.metric("Palabras/minuto", stats["wpm"])

    col4, col5, col6 = st.columns(3)

    col4.metric("Pausas detectadas", stats["pause_count"])
    col5.metric("Tiempo en pausas", f'{stats["total_pauses"]} s')
    col6.metric("Pausas largas", stats["long_pauses"])

    st.markdown("### Análisis de pausas")

    st.progress(
        min(stats["pause_percentage"] / 100, 1)
    )

    st.caption(
        f'{stats["pause_percentage"]}% de la grabación '
        "corresponde a pausas detectadas entre palabras."
    )

    st.caption(
        "Las métricas dependen de la precisión "
        "de las marcas temporales de Whisper."
    )

    st.divider()

    if evaluation is None:

        st.warning(
            "Necesitamos al menos 50 palabras para "
            "solicitar una estimación lingüística."
        )

    else:

        level = evaluation["nivel"]

        allowed_levels = [
            "A1", "A2", "B1", "B2", "C1", "C2",
            "Insuficiente"
        ]

        if level not in allowed_levels:
            level = "Insuficiente"

        st.markdown(f"""
        <div style="
            background:#9FE870;
            color:#163300;
            padding:35px;
            border-radius:30px;">
            <p>Nivel lingüístico estimado</p>
            <h1 style="font-size:75px;">{level}</h1>
            <p>Evaluación orientativa de la transcripción</p>
        </div>
        """, unsafe_allow_html=True)

        st.subheader("Justificación")

        st.write(evaluation["justificacion"])

        st.subheader("Correcciones")

        for error in evaluation["errores"]:

            with st.container(border=True):

                st.caption(error["tipo"])
                st.error(error["original"])
                st.success(error["correccion"])
                st.write(error["explicacion"])

        st.subheader("Recomendaciones")

        for recommendation in evaluation["recomendaciones"]:

            st.write(f"- {recommendation}")

    st.caption(
        "La pronunciación y el acento todavía no se evalúan."
    )


