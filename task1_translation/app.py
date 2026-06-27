import streamlit as st
from deep_translator import GoogleTranslator

LANGUAGES = {
    "English": "en",
    "Hindi": "hi",
    "Spanish": "es",
    "French": "fr",
    "German": "de",
    "Arabic": "ar",
    "Chinese (Simplified)": "zh-CN",
    "Japanese": "ja",
    "Korean": "ko",
    "Portuguese": "pt",
    "Russian": "ru",
    "Italian": "it",
    "Bengali": "bn",
    "Tamil": "ta",
    "Marathi": "mr",
}

st.set_page_config(page_title="Language Translator", page_icon="🌐")
st.title("Language Translation Tool")

user_text = st.text_area("Enter text to translate", height=120, placeholder="Type something here...")

col1, col2 = st.columns(2)
with col1:
    source_lang = st.selectbox("From", list(LANGUAGES.keys()), index=0)
with col2:
    target_lang = st.selectbox("To", list(LANGUAGES.keys()), index=1)

if st.button("Translate", type="primary"):
    if not user_text.strip():
        st.warning("Please enter some text first.")
    elif source_lang == target_lang:
        st.warning("Source and target language are the same — pick different ones.")
    else:
        try:
            src_code = LANGUAGES[source_lang]
            tgt_code = LANGUAGES[target_lang]
            translated = GoogleTranslator(source=src_code, target=tgt_code).translate(user_text)
            st.session_state["last_translation"] = translated
            st.success("Done!")
            st.subheader("Translated text")
            st.write(translated)
        except Exception as e:
            st.error(f"Translation failed. Try again in a moment.\n\n({e})")

if "last_translation" in st.session_state:
    if st.button("Copy translated text"):
        st.code(st.session_state["last_translation"])
        st.info("Select the text above and copy with Ctrl+C.")
