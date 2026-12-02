from views.advanced_pronunciation import show_advanced_pronunciation
from database.history import save_evaluation
import streamlit as st

from voice.exercises import EXERCISES
from voice.personalized import generate_personalized_voice
from voice.speech_to_text import transcribe_audio
from voice.pronunciation import compare_pronunciation


def show_pronunciation():

    st.title("Pronunciacion")
    st.caption("Escucha, repite y mejora tu ingles.")

    exercise_index = st.selectbox(
        "Selecciona un ejercicio",
        range(len(EXERCISES)),
        format_func=lambda i: (
            EXERCISES[i]["level"]
            + " - "
            + EXERCISES[i]["sound"]
        )
    )

    exercise = EXERCISES[exercise_index]

    reference = exercise["text"]

    st.subheader("Frase de referencia")

    st.info(reference)

    if st.button("Escuchar pronunciacion"):

        try:
            with st.spinner("Generando ejemplo..."):

                audio = generate_personalized_voice(reference)

            st.audio(audio, format="audio/wav")

        except Exception as error:

            st.error(str(error))

    st.divider()

    recording = st.audio_input(
        "Graba tu pronunciacion",
        key=f"pronunciation_{exercise_index}"
    )

    if recording and st.button("Analizar mi pronunciacion"):

        try:

            with st.spinner("Analizando grabacion..."):

                transcription = transcribe_audio(
                    recording.getvalue()
                )

                if not transcription["text"].strip():
                    st.warning("No se ha detectado voz.")
                    return

                result = compare_pronunciation(
                    reference,
                    transcription["text"]
                )

                save_evaluation(
                    activity="Pronunciacion",
                    score=result["score"],
                    engine="Whisper local",
                    duration=transcription["duration"],
                    details=result
                )
                
                st.session_state["pronunciation_result"] = {
                    "exercise": exercise_index,
                    "audio": recording.getvalue(),
                    "result": result
                }

        except Exception as error:

            st.error(str(error))

    saved = st.session_state.get("pronunciation_result")

    if (
        saved is None
        or saved["exercise"] != exercise_index
        or recording is None
        or saved["audio"] != recording.getvalue()
    ):
        return

    result = saved["result"]

    st.divider()

    st.metric(
        "Coincidencia de palabras",
        f'{result["score"]}%'
    )

    st.progress(result["score"] / 100)

    st.subheader("Lo que has dicho")
    st.write(result["transcription"])

    st.subheader("Comparacion")

    for item in result["comparison"]:

        if item["status"] == "equal":

            st.success(item["expected"])

        elif item["status"] == "replace":

            st.warning(
                f'Esperado: {item["expected"]} | '
                f'Reconocido: {item["spoken"]}'
            )

        elif item["status"] == "delete":

            st.warning(
                f'Palabras no reconocidas: {item["expected"]}'
            )

        elif item["status"] == "insert":

            st.info(
                f'Palabras adicionales: {item["spoken"]}'
            )

    st.caption(
        "Este resultado mide la coincidencia entre palabras. "
        "No es una puntuacion fonetica ni una medida del acento."
    )

    show_advanced_pronunciation(reference, recording)

