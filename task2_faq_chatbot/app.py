from pathlib import Path

import streamlit as st

from faq_matcher import FAQMatcher

FAQ_PATH = Path(__file__).parent / "data" / "college_faqs.json"

EXAMPLE_QUESTIONS = [
    "What is the last date to apply for admission?",
    "How much is the hostel fee?",
    "What is the attendance requirement?",
    "Which companies visit for campus placement?",
    "How do I apply for a scholarship?",
]


@st.cache_resource
def load_matcher():
    return FAQMatcher(FAQ_PATH)


st.set_page_config(page_title="College FAQ Chatbot", page_icon="💬")
st.title("College FAQ Chatbot")

matcher = load_matcher()

with st.sidebar:
    st.header("Try asking")
    for q in EXAMPLE_QUESTIONS:
        if st.button(q, key=f"ex_{q[:20]}"):
            st.session_state["pending_question"] = q

if "messages" not in st.session_state:
    st.session_state.messages = [
        {
            "role": "assistant",
            "content": "Hi! Ask me anything about college admissions, fees, hostel, exams, or placements.",
        }
    ]

for msg in st.session_state.messages:
    with st.chat_message(msg["role"]):
        st.write(msg["content"])

if "pending_question" in st.session_state:
    user_input = st.session_state.pop("pending_question")
else:
    user_input = st.chat_input("Type your question...")

if user_input:
    st.session_state.messages.append({"role": "user", "content": user_input})

    answer, _, _ = matcher.get_answer(user_input)

    st.session_state.messages.append(
        {"role": "assistant", "content": answer}
    )
    st.rerun()
