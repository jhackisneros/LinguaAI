from views.conversation import show_conversation
from views.speaking import show_speaking
from views.writing import show_writing
import streamlit as st
from pathlib import Path

st.set_page_config(
    page_title="LinguaAI",
    page_icon="🌍",
    layout="wide",
    initial_sidebar_state="collapsed"
)

BASE_DIR = Path(__file__).resolve().parent

# Cargar estilos personalizados
css = BASE_DIR / "assets" / "styles.css"

st.markdown(
    f"<style>{css.read_text(encoding='utf-8-sig')}</style>",
    unsafe_allow_html=True
)

# Cabecera
left, right = st.columns([4, 1])

with left:
    st.markdown(
        '<div class="brand">LinguaAI.</div>',
        unsafe_allow_html=True
    )

with right:
    st.caption("● Modo: desarrollo")

# Navegacion
page = st.radio(
    "Navegacion",
    [
        "Inicio",
        "Evaluación escrita",
        "Evaluación oral",
        "Conversación IA",
        "Pronunciación",
        "Mi progreso",
        "Configuración"
    ],
    horizontal=True,
    label_visibility="collapsed"
)

if page == "Inicio":

    st.markdown("""
    <div class="hero">
        <h1>APRENDE.<br>HABLA.<br>SUPÉRATE.</h1>
        <p>
            Tu profesor de inglés con inteligencia artificial.
            Aprende a tu ritmo, estés donde estés.
            Con o sin Internet.
        </p>
    </div>
    """, unsafe_allow_html=True)

    st.subheader("¿Qué quieres practicar hoy?")

    features = [
        (
            "✍️",
            "Evaluación escrita",
            "Descubre tu nivel de inglés desde A1 hasta C2."
        ),
        (
            "🎙️",
            "Evaluación oral",
            "Practica tu expresión oral y mejora tu fluidez."
        ),
        (
            "💬",
            "Conversación IA",
            "Habla con un profesor inteligente personalizado."
        ),
        (
            "🎧",
            "Pronunciación",
            "Identifica tus dificultades y practica nuevos sonidos."
        ),
        (
            "📈",
            "Mi progreso",
            "Consulta tus resultados y evolución."
        ),
        (
            "🌍",
            "Aprendizaje personalizado",
            "Ejercicios adaptados a tu lengua materna."
        )
    ]

    columns = st.columns(3)

    for index, (icon, title, description) in enumerate(features):

        with columns[index % 3]:

            st.markdown(f"""
            <div class="feature-card">
                <div class="feature-icon">{icon}</div>
                <h3>{title}</h3>
                <p>{description}</p>
            </div>
            """, unsafe_allow_html=True)

    st.markdown("""
    <div class="offline-section">
        <h2>SIN INTERNET. SIN LÍMITES.</h2>
        <p>
            LinguaAI está diseñado para funcionar también
            mediante inteligencia artificial local.
        </p>
    </div>
    """, unsafe_allow_html=True)

elif page == "Evaluación escrita":

    show_writing()

elif page == "Evaluación oral":

    show_speaking()

elif page == "Conversación IA":

    show_conversation()

elif page == "Configuración":

    st.title("Configuración")

    st.selectbox(
        "Lengua materna",
        ["Español", "Árabe", "Darija", "Francés",
         "Alemán", "Italiano", "Otra"]
    )

    st.selectbox(
        "Pronunciación de referencia",
        ["Inglés británico", "Inglés americano", "Sin preferencia"]
    )

    st.radio(
        "Modo de funcionamiento",
        ["Automático", "Online", "Offline"]
    )

    st.caption("Preferencias de prueba. Todavía no conectadas al motor de IA.")

else:

    st.title(page)

    st.info("Esta sección está en desarrollo.")

st.markdown("""
<div class="footer">
    LinguaAI © 2026 | Learn without limits.
</div>
""", unsafe_allow_html=True)



