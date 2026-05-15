from dotenv import load_dotenv
load_dotenv()

import streamlit as st
from translate import translate_text
from speech import text_to_speech
from config import LANGUAGE_CONFIG

st.title("Text-to-Speech Translator")

text = st.text_area("Enter English text here", height=150)
language = st.selectbox("Translate to", list(LANGUAGE_CONFIG.keys()))

if st.button("Translate & Speak"):
    if text.strip() == "":
        st.warning("Please enter some text first.")
    else:
        with st.spinner("Translating..."):
            lang_code = LANGUAGE_CONFIG[language]['code']
            voice_id = LANGUAGE_CONFIG[language]['voice']

            translated = translate_text(text, lang_code)
            audio_file = text_to_speech(translated, voice_id)

        st.success("Done!")
        st.write(f"**Translated text:** {translated}")
        st.audio(audio_file)