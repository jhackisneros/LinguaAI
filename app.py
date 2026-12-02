from views.home import show_home
from views.progress import show_progress
from views.pronunciation import show_pronunciation
from views.voice_settings import show_voice_settings
from views.profile import show_profile
from core.mode_manager import show_connection_status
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

animations = BASE_DIR / "assets" / "animations.css"

st.markdown(
    f"<style>{animations.read_text(encoding='utf-8-sig')}</style>",
    unsafe_allow_html=True
)

modern = BASE_DIR / "assets" / "modern.css"

st.markdown(
    f"<style>{modern.read_text(encoding='utf-8-sig')}</style>",
    unsafe_allow_html=True
)

header_fix = BASE_DIR / "assets" / "header_fix.css"

st.markdown(
    f"<style>{header_fix.read_text(encoding='utf-8-sig')}</style>",
    unsafe_allow_html=True
)

home_css = BASE_DIR / "assets" / "home.css"

st.markdown(
    f"<style>{home_css.read_text(encoding='utf-8-sig')}</style>",
    unsafe_allow_html=True
)

# Responsive design
responsive_css = BASE_DIR / "assets" / "responsive.css"
st.html(
    f"<style>{responsive_css.read_text(encoding='utf-8-sig')}</style>"
)

with st.container(key="lingua_header"):
    # Cabecera
    left, right = st.columns([4, 1.5], vertical_alignment="center")
    
    with left:
        st.markdown(
            '<div class="brand">LinguaAI.</div>',
            unsafe_allow_html=True
        )
    
    with right:
        show_connection_status()
    
    # Navegacion
    page = st.segmented_control(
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
        default="Inicio",
        selection_mode="single",
        key="lingua_navigation",
        label_visibility="collapsed"
    )
    
    if page is None:
        page = "Inicio"

with st.container(key="lingua_page"):
    if page == "Inicio":

        show_home()

    elif page == "Evaluación escrita":
    
        show_writing()
    
    elif page == "Evaluación oral":
    
        show_speaking()
    
    elif page == "Conversación IA":
    
        show_conversation()
    
    elif page == "Pronunciación":
    
        show_pronunciation()
    
    elif page == "Mi progreso":
    
        show_progress()
    
    elif page == "Configuración":
    
        st.title("Configuración")
        st.caption("Personaliza tu experiencia de aprendizaje.")
    
        show_profile()
        show_voice_settings()
    
    else:
    
        st.title(page)
    
        st.info("Esta sección está en desarrollo.")

st.markdown("""
<div class="footer">
    LinguaAI © 2026 | Learn without limits.
</div>
""", unsafe_allow_html=True)






















