"""手土産マップ — 訪問先と相手の条件から、手土産の品目と買える店を地図に出す。

起動:  streamlit run temiyage/app.py
本体は temiyage/index.html（1枚のHTML。ブラウザで直接開いても動く）。
地図・店のデータはブラウザから OpenStreetMap / CARTO / Overpass / Nominatim に取りに行く。
"""
from pathlib import Path

import streamlit as st
import streamlit.components.v1 as components

st.set_page_config(page_title="手土産マップ", page_icon="🎁", layout="wide", initial_sidebar_state="collapsed")
st.markdown("""<style>
header[data-testid="stHeader"], footer, #MainMenu {display:none !important}
.block-container {padding:0 !important; max-width:100% !important}
iframe {display:block; border:0}
</style>""", unsafe_allow_html=True)

html = (Path(__file__).parent / "index.html").read_text(encoding="utf-8")
components.html(html, height=1900, scrolling=True)
