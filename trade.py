from pathlib import Path
import streamlit as st
import streamlit.components.v1 as components

ROOT = Path(__file__).resolve().parent.parent
EXPLORER = ROOT / "assets" / "trade" / "index.html"

html = EXPLORER.read_text(encoding="utf-8")

# Force light theme
html = html.replace('<html lang="en">', '<html lang="en" data-theme="light">', 1)

# Force-hide and remove "About the data" button and bottom section
kill_about = """
<style>
  #aboutBtn, #about, .about { display: none !important; }
</style>
<script>
  window.addEventListener('DOMContentLoaded', () => {
    document.getElementById('aboutBtn')?.remove();
    document.getElementById('about')?.remove();
    document.querySelectorAll('.about').forEach(el => el.remove());
  });
</script>
"""

# Prepend right after <head> so it always applies
if "<head>" in html:
    html = html.replace("<head>", "<head>" + kill_about, 1)
else:
    html = kill_about + html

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
