import json
from typing import Any, Dict, List

from openai import OpenAI

from src.config import JUDGE_MODEL, OPENAI_API_KEY


client = OpenAI(api_key=OPENAI_API_KEY)


def build_context_text(retrieved_context: List[Dict[str, Any]]) -> str:
    parts = []

    for i, chunk in enumerate(retrieved_context, start=1):
        source = chunk.get("source", "")
        page = chunk.get("page", 0)
        chunk_id = chunk.get("chunk_id", "")
        content = chunk.get("content", "")

        parts.append(
            f"[Chunk {i}] Source: {source}, Page: {page}, Chunk ID: {chunk_id}\n{content}"
        )

    return "\n\n".join(parts)


def judge_answer(
    question: str,
    result: Dict[str, Any],
    retrieved_context: List[Dict[str, Any]],
    judge_prompt: str,
    model: str = JUDGE_MODEL,
) -> Dict[str, Any]:
    context_text = build_context_text(retrieved_context)

    user_prompt = f"""
Question:
{question}

Retrieved context:
{context_text}

System output:
{json.dumps(result, ensure_ascii=False, indent=2)}
""".strip()

    response = client.responses.create(
        model=model,
        input=[
            {"role": "system", "content": judge_prompt},
            {"role": "user", "content": user_prompt},
        ],
    )

    raw_text = response.output_text.strip()

    try:
        parsed = json.loads(raw_text)
        label = parsed.get("label")
        reason = parsed.get("reason", "No reason provided.")
    except Exception:
        return {
            "label": "format_error",
            "reason": f"Judge response could not be parsed as JSON: {raw_text[:500]}",
            "raw_response": raw_text,
        }

    if not isinstance(label, str):
        return {
            "label": "format_error",
            "reason": f"Judge returned invalid label field: {raw_text[:500]}",
            "raw_response": raw_text,
        }

    return {
        "label": label,
        "reason": reason,
        "raw_response": raw_text,
    }
