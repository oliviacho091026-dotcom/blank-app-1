from pathlib import Path
import streamlit as st
import streamlit.components.v1 as components

st.set_page_config(
    page_title="나의 공부 플래너",
    layout="wide",
)

html = Path(__file__).with_name("planner.html").read_text(
    encoding="utf-8"
)

components.html(html, height=1600, scrolling=True)