from database.history import save_evaluation
import streamlit as st

from voice.personalized import generate_personalized_voice
from voice.phonetic_comparison import compare_phonemes
from voice.phonetic_tips import get_phonetic_recommendations


def show_advanced_pronunciation(reference, recording):

    st.divider()

    st.header("Analisis fonetico avanzado")

    st.caption(
        "Compara los sonidos reconocidos en tu grabacion "
        "con una voz de referencia."
    )

    audio_bytes = recording.getvalue()

    if st.button("Analizar mis fonemas"):

        try:

            with st.spinner("Analizando los sonidos de tu voz..."):

                reference_audio = generate_personalized_voice(
                    reference
                )

                result = compare_phonemes(
                    reference_audio,
                    audio_bytes
                )

                save_evaluation(
                    activity="Fonetica",
                    score=result["score"],
                    engine="Wav2Vec2 local",
                    details={**result, "reference": reference}
                )
                
                st.session_state["advanced_phonetics"] = {
                    "reference": reference,
                    "audio": audio_bytes,
                    "result": result
                }

        except Exception as error:

            st.error(f"Error en el analisis fonetico: {error}")

    saved = st.session_state.get("advanced_phonetics")

    if (
        not saved
        or saved["reference"] != reference
        or saved["audio"] != audio_bytes
    ):
        return

    result = saved["result"]

    st.metric(
        "Similitud fonetica estimada",
        f'{result["score"]}%'
    )

    st.progress(result["score"] / 100)

    with st.expander("Ver transcripciones foneticas"):

        st.markdown("**Voz de referencia**")
        st.write(result["reference_phonemes"])

        st.markdown("**Tu grabacion**")
        st.write(result["student_phonemes"])

    st.subheader("Diferencias detectadas")

    differences = [
        item for item in result["differences"]
        if item["status"] != "equal"
    ]

    if not differences:

        st.success(
            "No se han detectado diferencias "
            "en las secuencias reconocidas."
        )

    for item in differences:

        col1, col2 = st.columns(2)

        col1.write("Referencia")
        col1.info(item["expected"] or "-")

        col2.write("Detectado")
        col2.warning(item["spoken"] or "-")

    recommendations = get_phonetic_recommendations(result)

    if recommendations:

        st.subheader("Sonidos que puedes practicar")

        for tip in recommendations:

            with st.container(border=True):

                st.markdown(
                    f'### /{tip["phoneme"]}/'
                )

                st.write(tip["description"])
                st.write(tip["tip"])

                st.write(
                    f'Ejemplos: {tip["examples"]}'
                )

                if st.button(
                    "Escuchar ejemplos",
                    key=f'phonetic_tip_{tip["phoneme"]}'
                ):

                    try:

                        audio = generate_personalized_voice(
                            tip["examples"]
                        )

                        st.audio(audio, format="audio/wav")

                    except Exception as error:

                        st.error(str(error))

    st.info(
        "Las diferencias pueden deberse al acento, "
        "al ruido o a errores del reconocedor. "
        "No constituyen errores de pronunciacion confirmados."
    )

