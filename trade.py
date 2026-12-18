from pathlib import Path
import streamlit as st
import streamlit.components.v1 as components

ROOT = Path(__file__).resolve().parent.parent
EXPLORER = ROOT / "assets" / "trade" / "index.html"

# Read the map HTML and force the built-in neutral light theme
html = EXPLORER.read_text(encoding="utf-8")
html = html.replace('<html lang="en">', '<html lang="en" data-theme="light">', 1)

# Clean neutral styling, hide "About the data" / Methods, and refine the flow layers
custom_css = """
<style>
  /* Hide About button and Methods section */
  #aboutBtn,
  #about {
    display: none !important;
  }

  /* Refined editorial flow-map look */
  :root[data-theme="light"] {
    --bg: #f6f6f4;
    --surface: #ffffff;
    --sea: #eaedf0;
    --land: #f4f5f6;
    --land-edge: #c9d0d6;
    --arc-rgb: 44, 62, 80; /* Muted slate-navy arcs */
  }

  /* Soften the static arcs and sharpen the moving cargo particles */
  canvas#arcs {
    opacity: 0.72;
  }
  canvas#parts {
    opacity: 0.95;
    filter: drop-shadow(0 0 2px rgba(44, 62, 80, 0.25));
  }

  /* Crisp country nodes */
  .node circle {
    stroke: #2c3e50;
    stroke-width: 1.4px;
  }
  .node.focus circle {
    fill: #2c3e50;
  }

  /* Subtle hover highlight for cleaner reading */
  .country.tracked:hover {
    filter: brightness(0.96);
  }
</style>
"""
html = html.replace("</head>", custom_css + "</head>", 1)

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
