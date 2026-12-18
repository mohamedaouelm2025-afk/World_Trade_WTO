from pathlib import Path
import streamlit as st
import streamlit.components.v1 as components

ROOT = Path(__file__).resolve().parent.parent
EXPLORER = ROOT / "assets" / "trade" / "index.html"

# Remove Streamlit's default header, footer, and outer padding
st.markdown(
    """
    <style>
        header[data-testid="stHeader"],
        footer,
        [data-testid="stToolbar"] {
            display: none !important;
        }
        .block-container {
            padding: 0 !important;
            max-width: 100% !important;
        }
        iframe {
            display: block;
            border: none;
            width: 100vw;
            height: 100vh;
        }
    </style>
    """,
    unsafe_allow_html=True,
)

# Render only the interactive map full-screen
html = EXPLORER.read_text(encoding="utf-8")
if hasattr(st, "iframe"):
    st.iframe(EXPLORER, height=900)
else:
    components.html(html, height=900, scrolling=True)
