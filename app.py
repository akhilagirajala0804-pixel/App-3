import streamlit as st
import json
import os

# =================================================================
# UNIVERSAL PRODUCT COMPANION
# Reads content.json (created by generate.py) and lets the user
# pick any product + any language, see the instructions, and hear
# them spoken aloud.
# =================================================================

st.set_page_config(page_title="Universal Product Companion", page_icon="📦")

try:
    with open("content.json", "r", encoding="utf-8") as f:
        CONTENT = json.load(f)
except FileNotFoundError:
    st.error("content.json not found. Run generate.py first to create it.")
    st.stop()

st.title("📦 Universal Product Companion")
st.caption("Point, pick your language, and understand any product — no manual, no app.")
st.markdown("---")

st.subheader("1️⃣ Select a product")
product = st.selectbox("Which product do you have?", list(CONTENT.keys()))

st.subheader("2️⃣ Choose your language")
language = st.selectbox("Show instructions in:", list(CONTENT[product].keys()))

chosen = CONTENT[product][language]

st.markdown("---")
st.subheader("3️⃣ Your instructions")
st.info(chosen["text"])

st.subheader("4️⃣ Hear it aloud")
if os.path.exists(chosen["audio"]):
    st.audio(chosen["audio"])
else:
    st.warning("Audio file missing — re-run generate.py to create it.")

st.markdown("---")
st.caption(
    "💡 Content is written once in English, then generated in every "
    "language on demand — generation, not translation."
)
