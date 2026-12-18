from pathlib import Path
import streamlit as st
import streamlit.components.v1 as components

ROOT = Path(__file__).resolve().parent.parent
EXPLORER = ROOT / "assets" / "trade" / "index.html"

# Read the map HTML and force the built-in neutral light theme
html = EXPLORER.read_text(encoding="utf-8")
html = html.replace('<html lang="en">', '<html lang="en" data-theme="light">', 1)

# Hide only the "About the data" button and the bottom About / Method section
hide_about_css = """
<style>
  #aboutBtn,
  #about {
    display: none !important;
  }
</style>
"""
html = html.replace("</head>", hide_about_css + "</head>", 1)

st.markdown(
    """
    <style>
        .block-container { padding: 0 !important; max-width: 100% !important; }
        iframe { display: block; border: none; width: 100%; }
    </style>
    """,
    unsafe_allow_html=True,
)

components.html(html, height=1000, scrolling=True)
