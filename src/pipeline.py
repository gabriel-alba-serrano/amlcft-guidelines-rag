import json
import logging
from typing import Any, Dict, List

from src.retrieve import retrieve_context
from src.llm import generate_answer
from src.schemas import RiskAnswer
from src.config import ALLOWED_RISK_LEVELS

logging.basicConfig(level=logging.INFO)
logger = logging.getLogger(__name__)


def _safe_fallback_answer(message: str = "Insufficient evidence in retrieved documents.") -> Dict[str, Any]:
    return {
        "answer": message,
        "risk_level": "unknown",
        "evidence": "",
        "source": "",
        "page": 0,
    }


def _post_validate_answer(parsed: Dict[str, Any]) -> Dict[str, Any]:
    parsed.setdefault("answer", "Insufficient evidence in retrieved documents.")
    parsed.setdefault("risk_level", "unknown")
    parsed.setdefault("evidence", "")
    parsed.setdefault("source", "")
    parsed.setdefault("page", 0)

    if parsed["risk_level"] not in ALLOWED_RISK_LEVELS:
        parsed["risk_level"] = "unknown"

    if not isinstance(parsed["page"], int):
        try:
            parsed["page"] = int(parsed["page"])
        except Exception:
            parsed["page"] = 0

    if parsed["page"] < 0:
        parsed["page"] = 0

    if parsed["risk_level"] == "unknown":
        parsed["evidence"] = ""
        parsed["source"] = ""
        parsed["page"] = 0

    if not parsed["source"]:
        parsed["page"] = 0

    return parsed


def _format_retrieved_context(retrieved: Dict[str, Any]) -> List[Dict[str, Any]]:
    documents = retrieved.get("documents", [[]])
    metadatas = retrieved.get("metadatas", [[]])

    docs = documents[0] if documents else []
    metas = metadatas[0] if metadatas else []

    formatted_context = []
    for doc, meta in zip(docs, metas):
        formatted_context.append(
            {
                "source": meta.get("source", ""),
                "page": meta.get("page", 0),
                "chunk_id": meta.get("chunk_id", -1),
                "content": doc,
            }
        )

    return formatted_context


def ask_question(query: str) -> Dict[str, Any]:
    logger.info("User question: %s", query)

    retrieved = retrieve_context(query)
    retrieved_context = _format_retrieved_context(retrieved)

    logger.info("Retrieved %s chunks", len(retrieved_context))

    if not retrieved_context:
        logger.warning("No retrieved context found")
        return {
            "result": _safe_fallback_answer(),
            "retrieved_context": [],
        }

    raw_answer = generate_answer(query, retrieved)
    logger.info("Raw model response received")

    try:
        parsed = json.loads(raw_answer)
        parsed = _post_validate_answer(parsed)
        validated = RiskAnswer(**parsed)

        return {
            "result": validated.model_dump(),
            "retrieved_context": retrieved_context,
        }

    except Exception as exc:
        logger.warning("Failed to parse/validate model response: %s", exc)

        return {
            "result": _safe_fallback_answer("Failed to parse model response safely."),
            "retrieved_context": retrieved_context,
        }