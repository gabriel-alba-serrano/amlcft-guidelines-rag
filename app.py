import streamlit as st

from src.pipeline import ask_question

st.set_page_config(page_title="AML Insight Agent", layout="wide")

st.title("AML Insight Agent")
st.write("Ask questions about AML/CFT guidelines and review the retrieved evidence.")

question = st.text_input("Ask a question about the indexed AML/CFT documents")

if question:
    with st.spinner("Retrieving evidence and generating answer..."):
        output = ask_question(question)

    result = output["result"]
    retrieved_context = output["retrieved_context"]

    st.subheader("Answer")
    st.write(result["answer"])

    col1, col2, col3 = st.columns(3)
    col1.metric("Risk level", result["risk_level"])
    col2.metric("Source page", result["page"])
    col3.metric("Retrieved chunks", len(retrieved_context))

    st.subheader("Structured output")
    st.json(result)

    st.subheader("Evidence")
    if result["evidence"]:
        st.write(result["evidence"])
    else:
        st.write("No supporting evidence available.")

    st.subheader("Source")
    if result["source"]:
        st.write(f"{result['source']} — page {result['page']}")
    else:
        st.write("No source available.")

    st.subheader("Retrieved context")
    if retrieved_context:
        for i, item in enumerate(retrieved_context, start=1):
            with st.expander(
                f"Chunk {i} — {item['source']} (page {item['page']}, chunk {item['chunk_id']})",
                expanded=False,
            ):
                st.write(item["content"])
    else:
        st.write("No context retrieved.")