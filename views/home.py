import streamlit as st


ICONS = {
    "writing": '<path d="M12 20h9M16.5 3.5a2.1 2.1 0 0 1 3 3L9 17l-4 1 1-4Z"/>',
    "speaking": '<rect x="9" y="2" width="6" height="13" rx="3"/><path d="M5 10v2a7 7 0 0 0 14 0v-2M12 19v3M8 22h8"/>',
    "conversation": '<path d="M20 11a8 8 0 0 1-8 8H4l2-4a8 8 0 1 1 14-4Z"/><path d="M9 10h6M9 13h4"/>',
    "pronunciation": '<path d="M3 10v4M7 6v12M12 2v20M17 7v10M21 10v4"/>',
    "progress": '<path d="M3 3v18h18M6 16l5-5 4 3 6-8M16 6h5v5"/>',
    "profile": '<circle cx="12" cy="8" r="4"/><path d="M4 22v-3a8 8 0 0 1 16 0v3"/>'
}


def navigate(page):

    st.session_state["lingua_navigation"] = page


def show_home():

    st.html("""
    <div class="hero">
        <div class="hero-visual">
            <div class="voice-orbit orbit-one"></div>
            <div class="voice-orbit orbit-two"></div>
            <div class="voice-orbit orbit-three"></div>
            <div class="voice-wave">
                <span></span><span></span><span></span>
                <span></span><span></span><span></span>
                <span></span><span></span><span></span>
            </div>
            <div class="voice-label">
                YOUR ENGLISH. YOUR FUTURE.
            </div>
        </div>

        <div class="hero-eyebrow">
            TU PROFESOR PERSONAL DE INGLÉS
        </div>

        <h1>APRENDE.<br>HABLA.<br>SUPÉRATE.</h1>

        <p>
            Descubre tu nivel, mejora tu pronunciación
            y aprende a tu ritmo. Con o sin Internet.
        </p>

        <div class="hero-tags">
            <span>A1 — C2</span>
            <span>IA híbrida</span>
            <span>Aprendizaje gratuito</span>
        </div>
    </div>
    """)

    st.button(
        "Empezar a practicar ↗",
        key="home_start",
        on_click=navigate,
        args=("Evaluación escrita",)
    )

    st.html("""
    <div class="home-section-heading">
        <div class="home-eyebrow">
            01 / TU ESPACIO DE APRENDIZAJE
        </div>
        <h2>TU PRÓXIMA META EMPIEZA AQUÍ.</h2>
        <p>Elige cómo quieres practicar hoy.</p>
    </div>
    """)

    features = [
        (
            "writing",
            "Evaluación escrita",
            "Descubre tu nivel y mejora tu gramática.",
            "Evaluación escrita"
        ),
        (
            "speaking",
            "Evaluación oral",
            "Habla con confianza y mejora tu fluidez.",
            "Evaluación oral"
        ),
        (
            "conversation",
            "Conversación IA",
            "Tu profesor de inglés, siempre disponible.",
            "Conversación IA"
        ),
        (
            "pronunciation",
            "Pronunciación",
            "Escucha, repite y mejora cada sonido.",
            "Pronunciación"
        ),
        (
            "progress",
            "Mi progreso",
            "Descubre cuánto has avanzado.",
            "Mi progreso"
        ),
        (
            "profile",
            "Mi perfil",
            "Una experiencia adaptada a ti.",
            "Configuración"
        )
    ]

    for start in range(0, len(features), 3):

        columns = st.columns(3)

        for column, item in zip(
            columns,
            features[start:start + 3]
        ):

            icon, title, description, page = item
            number = features.index(item) + 1

            with column:

                with st.container(
                    key=f"home_card_{icon}"
                ):

                    st.html(f"""
                    <div class="tile-top">
                        <svg viewBox="0 0 24 24"
                             fill="none"
                             stroke="currentColor"
                             stroke-width="1.6"
                             stroke-linecap="round"
                             stroke-linejoin="round">
                            {ICONS[icon]}
                        </svg>
                        <span>0{number}</span>
                    </div>

                    <div class="tile-title">{title}</div>
                    <div class="tile-description">
                        {description}
                    </div>
                    """)

                    st.button(
                        title,
                        key=f"open_{icon}",
                        on_click=navigate,
                        args=(page,),
                        use_container_width=True
                    )

    st.html("""
    <div class="offline-section">
        <div class="offline-eyebrow">
            02 / APRENDIZAJE SIN BARRERAS
        </div>
        <h2>SIN INTERNET.<br>SIN LÍMITES.</h2>
        <p>
            Tu aprendizaje no depende de una conexión.
            LinguaAI utiliza inteligencia artificial local
            para que puedas seguir practicando.
        </p>
    </div>
    """)

