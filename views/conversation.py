import streamlit as st

from ai.conversation import conversation_reply
from voice.speech_to_text import transcribe_audio
from voice.personalized import generate_personalized_voice as generate_voice


def show_conversation():

    st.title("AI Conversation")

    st.caption(
        "Practica ingles hablando o escribiendo con LinguaAI."
    )

    st.info("Online: conversacion con Groq. Offline: conversacion con Ollama.")

    if "chat_history" not in st.session_state:

        st.session_state.chat_history = [
            {
                "role": "assistant",
                "content": "Hello! I am LinguaAI, your English teacher. How are you today?"
            }
        ]

    if "audio_version" not in st.session_state:
        st.session_state.audio_version = 0

    if st.button("Nueva conversacion"):

        st.session_state.pop("chat_history", None)
        st.session_state.pop("reply_audio", None)
        st.session_state.audio_version += 1
        st.rerun()

    for message in st.session_state.chat_history:

        with st.chat_message(message["role"]):
            st.write(message["content"])

    mode = st.radio(
        "Modo de conversacion",
        ["Texto", "Voz"],
        horizontal=True
    )

    user_message = None

    if mode == "Texto":

        user_message = st.chat_input(
            "Write your message in English..."
        )

    else:

        audio = st.audio_input(
            "Speak in English",
            key=f'chat_audio_{st.session_state.audio_version}'
        )

        if audio and st.button("Enviar mensaje de voz"):

            try:

                with st.spinner("Escuchando..."):

                    result = transcribe_audio(
                        audio.getvalue()
                    )

                    user_message = result["text"]

                if not user_message:
                    st.warning("No se ha detectado voz.")

            except Exception as error:

                st.error(str(error))

    if user_message:

        st.session_state.chat_history.append(
            {
                "role": "user",
                "content": user_message
            }
        )

        st.session_state.pop("reply_audio", None)

        try:

            with st.spinner("LinguaAI esta pensando..."):

                reply = conversation_reply(
                    st.session_state.chat_history
                )

            st.session_state.chat_history.append(
                {
                    "role": "assistant",
                    "content": reply
                }
            )

        except Exception as error:

            st.session_state.chat_history.pop()
            st.error(f"Error de IA: {error}")
            return

        try:

            with st.spinner("Generando voz..."):

                st.session_state.reply_audio = (
                    generate_voice(reply)
                )

        except Exception as error:

            st.warning(f"Respuesta de texto disponible. Error de voz: {error}")

        st.session_state.audio_version += 1

        st.rerun()

    if "reply_audio" in st.session_state:

        st.audio(
            st.session_state.reply_audio,
            format="audio/wav", autoplay=True
        )

    st.caption("Reconocimiento y sintesis de voz locales.")



