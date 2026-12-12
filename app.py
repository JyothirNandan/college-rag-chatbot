"""Streamlit interface for the sample College FAQ RAG chatbot."""

from pathlib import Path

import streamlit as st
from dotenv import load_dotenv

from rag_pipeline import FALLBACK_ANSWER, build_pipeline

load_dotenv()
st.set_page_config(page_title="College FAQ Chatbot", page_icon="🎓", layout="centered")

st.title("🎓 College FAQ Chatbot")
st.caption("Answers are generated only from retrieved records in a demonstration FAQ dataset.")
st.info("Sample data for demonstration only. It is not official policy for any specific university.", icon="ℹ️")

@st.cache_resource(show_spinner="Loading FAQ data and embedding model…")
def get_pipeline():
    return build_pipeline(Path(__file__).parent / "data" / "college_faq.csv")

try:
    rag = get_pipeline()
except Exception as exc:
    st.error(f"Could not load the FAQ pipeline ({type(exc).__name__}). Check the CSV and installed packages.")
    st.stop()

with st.sidebar:
    st.header("About this chatbot")
    st.write(f"Loaded **{len(rag.data)}** cleaned FAQ records.")
    st.write("Questions are matched to the three most relevant records. Low relevance returns the exact dataset fallback.")
    st.caption("Set GROQ_API_KEY in your local .env file to enable Llama answers.")

if "messages" not in st.session_state:
    st.session_state.messages = []

for message in st.session_state.messages:
    with st.chat_message(message["role"]):
        st.markdown(message["content"])
        for source in message.get("sources", []):
            with st.expander(f"Source {source.record_id}: {source.question}"):
                st.write(source.answer)
                st.caption(f"Similarity: {source.score:.3f} · {source.category}")

if prompt := st.chat_input("Ask about admissions, fees, facilities, placements…"):
    st.session_state.messages.append({"role": "user", "content": prompt})
    with st.chat_message("user"):
        st.markdown(prompt)
    with st.chat_message("assistant"):
        with st.spinner("Searching the FAQ dataset…"):
            result = rag.answer(prompt)
        if result["error"] == "missing_api_key":
            st.warning(result["answer"])
        elif result["error"]:
            st.error(f'{result["answer"]} Error type: {result["error"]}')
        else:
            st.markdown(result["answer"])
        if result["sources"]:
            with st.expander("Retrieved dataset sources"):
                for source in result["sources"]:
                    st.markdown(f"**{source.record_id} · {source.question}**")
                    st.write(source.answer)
                    st.caption(f"Similarity: {source.score:.3f} · {source.category}")
    st.session_state.messages.append({"role": "assistant", "content": result["answer"], "sources": result["sources"]})
