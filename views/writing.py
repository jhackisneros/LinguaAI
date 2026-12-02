from database.history import save_evaluation
import streamlit as st
from ai.engine import evaluate_text


def show_writing():

    st.title("Evaluación escrita")

    st.caption(
        "Descubre tu nivel de expresión escrita en inglés."
    )

    st.info("Online: texto enviado a Groq. Offline: procesamiento local.")

    st.markdown("### Tema de evaluación")

    st.markdown(
        "Describe your daily routine, your hobbies "
        "and your plans for the future."
    )

    answer = st.text_area(
        "Escribe tu respuesta en inglés",
        height=250,
        key="writing_answer"
    )

    words = len(answer.split())

    st.caption(f"Palabras escritas: {words}")

    if words < 50:
        st.caption(
            "Escribe al menos 50 palabras para solicitar "
            "una estimación del nivel."
        )

    if st.button(
        "Evaluar mi nivel",
        disabled=words < 50,
        use_container_width=True
    ):

        try:
            with st.spinner("LinguaAI está analizando tu texto..."):
                result = evaluate_text(answer)

            save_evaluation(
                activity="Escrita",
                level=result.get("nivel"),
                engine=st.session_state.get("last_engine", "Local"),
                details=result
            )
            
            st.session_state["writing_result"] = result
            st.session_state["evaluated_text"] = answer

        except Exception as error:
            st.error(f"No se pudo completar la evaluación: {error}")

    if (
        "writing_result" in st.session_state
        and st.session_state.get("evaluated_text") == answer
    ):

        result = st.session_state["writing_result"]

        st.divider()

        st.subheader("Resultados de tu evaluación")

        st.metric(
            "Nivel MCER estimado",
            result["nivel"]
        )

        st.caption(
            "Estimación orientativa. No es una certificación oficial."
        )

        st.markdown("### Justificación")
        st.write(result["justificacion"])

        st.markdown("### Errores detectados")

        if result["errores"]:

            for error in result["errores"]:

                with st.container(border=True):

                    st.caption(error["tipo"])

                    st.error(error["original"])

                    st.success(error["correccion"])

                    st.write(error["explicacion"])

        else:
            st.info(
                "El modelo no ha registrado errores concretos. "
                "Consulta también el texto corregido."
            )

        st.markdown("### Texto corregido")
        st.write(result["texto_corregido"])

        st.markdown("### Puntos fuertes")

        for point in result["puntos_fuertes"]:
            st.write(f"- {point}")

        st.markdown("### Recomendaciones personalizadas")

        for recommendation in result["recomendaciones"]:
            st.write(f"- {recommendation}")



