import streamlit as st
import pandas as pd

from database.history import (
    get_history,
    clear_history
)

from database.profile import get_profile


def show_progress():

    st.title("Mi progreso")

    st.caption(
        "Consulta tu historial y evolucion de aprendizaje."
    )

    history = get_history()
    profile = get_profile()

    valid_levels = ["A1", "A2", "B1", "B2", "C1", "C2"]

    latest_level = next(
        (
            item["level"]
            for item in history
            if item["level"] in valid_levels
        ),
        "Sin evaluar"
    )

    duration = sum(
        item["duration"] or 0
        for item in history
    )

    col1, col2 = st.columns(2)

    col1.metric("Ultimo nivel estimado", latest_level)
    col2.metric("Nivel objetivo", profile["target_level"])

    col3, col4 = st.columns(2)

    col3.metric("Evaluaciones realizadas", len(history))
    col4.metric(
        "Audio evaluado",
        f"{duration / 60:.1f} min"
    )

    st.divider()

    if not history:

        st.info(
            "Todavia no tienes evaluaciones guardadas. "
            "Empieza practicando tu ingles."
        )

        return

    pronunciation = [
        item for item in reversed(history)
        if item["activity"] == "Pronunciacion"
        and item["score"] is not None
    ]

    if pronunciation:

        st.subheader("Coincidencia de palabras")

        chart = pd.DataFrame({
            "Intento": range(1, len(pronunciation) + 1),
            "Coincidencia (%)": [
                item["score"]
                for item in pronunciation
            ]
        })

        st.line_chart(
            chart,
            x="Intento",
            y="Coincidencia (%)",
            color="#163300"
        )

        st.caption(
            "Compara preferiblemente intentos "
            "del mismo ejercicio."
        )

    phonetics = [
        item for item in reversed(history)
        if item["activity"] == "Fonetica"
        and item["score"] is not None
    ]

    if phonetics:

        st.subheader("Evolucion fonetica")

        chart = pd.DataFrame({
            "Intento": range(1, len(phonetics) + 1),
            "Similitud fonetica (%)": [
                item["score"]
                for item in phonetics
            ]
        })

        st.line_chart(
            chart,
            x="Intento",
            y="Similitud fonetica (%)",
            color="#163300"
        )

        st.caption(
            "Compara intentos de la misma frase "
            "y con la misma voz de referencia."
        )


    st.subheader("Historial de evaluaciones")

    table = pd.DataFrame(history)

    st.dataframe(
        table[[
            "created_at",
            "activity",
            "level",
            "score",
            "engine"
        ]].rename(columns={
            "created_at": "Fecha UTC",
            "activity": "Actividad",
            "level": "Nivel",
            "score": "Coincidencia (%)",
            "engine": "Motor de IA"
        }),
        hide_index=True
    )

    st.download_button(
        "Descargar historial CSV",
        table.to_csv(index=False).encode("utf-8-sig"),
        file_name="linguaai_historial.csv",
        mime="text/csv"
    )

    st.divider()

    confirm = st.checkbox(
        "Confirmo que quiero eliminar mi historial"
    )

    if st.button(
        "Eliminar historial",
        disabled=not confirm
    ):

        clear_history()
        st.rerun()

