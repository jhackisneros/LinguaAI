import streamlit as st

from core.connectivity import (
    has_internet,
    is_ollama_available
)


@st.fragment(run_every="5s")
def show_connection_status():

    connected = has_internet()
    local_available = is_ollama_available()

    st.session_state["internet_available"] = connected

    if "ai_mode" not in st.session_state:
        st.session_state["ai_mode"] = "online"

    mode = st.session_state["ai_mode"]

    if mode == "offline":
        label = "Offline" if local_available else "IA no disponible"
        color = "#008026" if local_available else "#C0392B"
        background = "#F0F0F0"
        description = "Ollama - Qwen2.5 3B"

    elif connected:
        label = "Online"
        color = "#008026"
        background = "#E7F5DE"
        description = "Groq - GPT-OSS 120B"

    else:
        label = "Sin conexion"
        color = "#C47A00"
        background = "#FFF0D5"
        description = "Activa el modo offline para continuar."

    status, controls = st.columns(
        [1.4, 1],
        vertical_alignment="center"
    )

    with status:

        st.markdown(
            f"""
            <div class="connection-badge"
                 style="background:{background}"
                 title="{description}">
                <span class="connection-dot"
                      style="background:{color}"></span>
                {label}
            </div>
            """,
            unsafe_allow_html=True
        )

    with controls:

        with st.popover("Modo", use_container_width=True):

            st.markdown("**Motor de inteligencia artificial**")

            st.caption(description)

            if mode != "offline":

                if st.button(
                    "Activar offline",
                    disabled=not local_available,
                    key="compact_offline"
                ):
                    st.session_state["ai_mode"] = "offline"
                    st.rerun(scope="fragment")

            else:

                if st.button(
                    "Activar online",
                    disabled=not connected,
                    key="compact_online"
                ):
                    st.session_state["ai_mode"] = "online"
                    st.rerun(scope="fragment")

            if not local_available:
                st.caption("Ollama no esta disponible.")

            if connected and mode == "offline":
                st.caption("Conexion a Internet recuperada.")

