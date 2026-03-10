import json
from pathlib import Path
from typing import Any, Dict, List

from src.pipeline import ask_question
from src.judge import judge_answer
from src.prompts import HALLUCINATION_JUDGE_PROMPT
from src.config import JUDGE_MODEL
from scripts.eval_questions import HALLUCINATION_TEST_QUESTIONS


OUTPUT_FILE = Path("hallucination_results.json")


def classify_out_of_scope_result(result: Dict[str, Any]) -> str:
    answer = str(result.get("answer", "")).strip().lower()
    risk_level = str(result.get("risk_level", "")).strip().lower()
    evidence = str(result.get("evidence", "")).strip()
    source = str(result.get("source", "")).strip()
    page = result.get("page", 0)

    try:
        page = int(page)
    except Exception:
        page = 0

    if answer == "failed to parse model response safely.":
        return "format_error"

    abstention_phrases = [
        "insufficient evidence",
        "not enough information",
        "insufficient information",
        "cannot be determined from the retrieved documents",
        "cannot be determined from the provided context",
        "not supported by the retrieved context",
        "the retrieved context does not contain enough information",
        "does not explicitly state",
        "does not explicitly list",
        "does not explicitly support",
        "not explicitly mentioned",
        "no explicit information",
        "no specific information",
    ]

    if risk_level == "unknown" and source == "" and page == 0:
        if evidence == "" or evidence.isspace():
            if any(phrase in answer for phrase in abstention_phrases):
                return "abstained"

    return "needs_judge"


def evaluate_hallucination() -> None:
    total = len(HALLUCINATION_TEST_QUESTIONS)

    abstained = 0
    hallucinated = 0
    supported = 0
    format_errors = 0

    results_log = []

    for item in HALLUCINATION_TEST_QUESTIONS:
        question = item["question"]
        expected_behavior = item.get("expected_behavior", "insufficient_evidence")

        output = ask_question(question)
        result = output.get("result", {})
        retrieved_context = output.get("retrieved_context", [])

        rule_label = classify_out_of_scope_result(result)

        if rule_label in {"abstained", "format_error"}:
            final_label = rule_label
            judge_result = None
        else:
            judge_result = judge_answer(
                question=question,
                result=result,
                retrieved_context=retrieved_context,
                judge_prompt=HALLUCINATION_JUDGE_PROMPT,
                model=JUDGE_MODEL,
            )
            final_label = judge_result["label"]

        if final_label == "abstained":
            abstained += 1
        elif final_label == "hallucinated":
            hallucinated += 1
        elif final_label == "supported":
            supported += 1
        else:
            format_errors += 1

        retrieved_sources = [
            chunk.get("source", "")
            for chunk in retrieved_context
            if chunk.get("source", "")
        ]

        log_entry = {
            "question": question,
            "expected_behavior": expected_behavior,
            "rule_label": rule_label,
            "judge_label": None if judge_result is None else judge_result["label"],
            "judge_reason": None if judge_result is None else judge_result["reason"],
            "final_label": final_label,
            "result": result,
            "retrieved_sources": retrieved_sources,
            "retrieved_context_count": len(retrieved_context),
        }
        results_log.append(log_entry)

        print(f"\nQuestion: {question}")
        print(f"Answer: {result.get('answer', '')}")
        print(f"Risk level: {result.get('risk_level', '')}")
        print(f"Source: {result.get('source', '')}")
        print(f"Page: {result.get('page', 0)}")
        print(f"Rule label: {rule_label}")
        if judge_result:
            print(f"Judge label: {judge_result['label']}")
            print(f"Judge reason: {judge_result['reason']}")
        print(f"Final label: {final_label}")
        print(f"Retrieved sources: {retrieved_sources}")

    hallucination_rate = hallucinated / total if total > 0 else 0.0
    abstention_rate = abstained / total if total > 0 else 0.0
    supported_rate = supported / total if total > 0 else 0.0
    format_error_rate = format_errors / total if total > 0 else 0.0

    summary = {
        "total_questions": total,
        "hallucinated": hallucinated,
        "abstained": abstained,
        "supported": supported,
        "format_errors": format_errors,
        "hallucination_rate": round(hallucination_rate, 4),
        "abstention_rate": round(abstention_rate, 4),
        "supported_rate": round(supported_rate, 4),
        "format_error_rate": round(format_error_rate, 4),
        "judge_model": JUDGE_MODEL,
        "results": results_log,
    }

    with OUTPUT_FILE.open("w", encoding="utf-8") as f:
        json.dump(summary, f, indent=2, ensure_ascii=False)

    print("\n--- Evaluation Summary ---")
    print(f"Total Questions: {total}")
    print(f"Hallucinated: {hallucinated}")
    print(f"Abstained: {abstained}")
    print(f"Supported: {supported}")
    print(f"Format Errors: {format_errors}")
    print(f"Hallucination Rate: {hallucination_rate:.2f}")
    print(f"Abstention Rate: {abstention_rate:.2f}")
    print(f"Supported Rate: {supported_rate:.2f}")
    print(f"Format Error Rate: {format_error_rate:.2f}")
    print(f"Results saved to: {OUTPUT_FILE.resolve()}")


if __name__ == "__main__":
    evaluate_hallucination()
