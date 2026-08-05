import streamlit as st
import streamlit.components.v1 as components
import os

# Page config
st.set_page_config(
    page_title="Anbarasu B - AI / ML Engineer",
    page_icon="robot",
    layout="wide",
    initial_sidebar_state="collapsed",
    menu_items={
        "Get Help": "mailto:anbarasu5171cc@gmail.com",
        "Report a bug": None,
        "About": "Portfolio of Anbarasu B - Aspiring AI / ML Engineer",
    },
)

# Remove ALL Streamlit chrome and force the iframe to fill the full browser viewport
st.markdown(
    """<style>
    /* Hide Streamlit UI elements */
    header, footer, #MainMenu, .stDeployButton { display: none !important; }

    /* Remove all padding/margin from the Streamlit wrapper */
    html, body { height: 100%; overflow: hidden; margin: 0; padding: 0; }
    .block-container  { padding: 0 !important; max-width: 100% !important; }
    .stMainBlockContainer { padding: 0 !important; }
    .stApp { overflow: hidden !important; }

    /* Make the iframe fill the full viewport */
    iframe {
        position: fixed !important;
        top: 0 !important;
        left: 0 !important;
        width: 100vw !important;
        height: 100vh !important;
        border: none !important;
        display: block !important;
        z-index: 9999 !important;
    }
</style>""",
    unsafe_allow_html=True,
)

# Load portfolio HTML
html_file = os.path.join(os.path.dirname(os.path.abspath(__file__)), "index.html")

if os.path.exists(html_file):
    with open(html_file, "r", encoding="utf-8") as f:
        html_content = f.read()
    # Render — height/scrolling here are overridden by the CSS above
    components.html(html_content, height=900, scrolling=True)
else:
    st.error("index.html not found. Ensure it is in the same directory as app.py.")
