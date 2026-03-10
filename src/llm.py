from openai import OpenAI
from src.config import LLM_MODEL, OPENAI_API_KEY
from src.prompts import SYSTEM_PROMPT

client = OpenAI(api_key=OPENAI_API_KEY)

def generate_answer(query: str, retrieved_results):
    documents = retrieved_results["documents"][0]
    metadatas = retrieved_results["metadatas"][0]

    context_parts = []
    for doc, meta in zip(documents, metadatas):
        context_parts.append(
            f"Source: {meta['source']}, page: {meta['page']}\nContent:\n{doc}"
        )

    context = "\n\n".join(context_parts)

    user_prompt = f"""
Question:
{query}

Retrieved context:
{context}
"""

    response = client.responses.create(
        model=LLM_MODEL,
        input=[
            {"role": "system", "content": SYSTEM_PROMPT},
            {"role": "user", "content": user_prompt}
        ]
    )

    return response.output_text
