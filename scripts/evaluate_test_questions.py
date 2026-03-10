import json
from pathlib import Path
from typing import Any, Dict, List

from src.pipeline import ask_question
from src.judge import judge_answer
from src.prompts import TEST_JUDGE_PROMPT
from src.config import JUDGE_MODEL
from scripts.eval_questions import TEST_QUESTIONS


OUTPUT_FILE = Path("test_questions_results.json")


def evaluate_retrieval_hit(expected_sources: List[str], retrieved_sources: List[str]) -> bool:
    return any(source in retrieved_sources for source in expected_sources)


def evaluate_test_questions() -> None:
    total = len(TEST_QUESTIONS)
    retrieval_hits = 0

    correct = 0
    partially_correct = 0
    incorrect = 0
    unsupported = 0
    format_errors = 0

    results_log = []

    for item in TEST_QUESTIONS:
        question = item["question"]
        expected_sources = item["expected_sources"]

        output = ask_question(question)
        result = output.get("result", {})
        retrieved_context = output.get("retrieved_context", [])

        retrieved_sources = [
            chunk.get("source", "")
            for chunk in retrieved_context
            if chunk.get("source", "")
        ]

        retrieval_hit = evaluate_retrieval_hit(expected_sources, retrieved_sources)
        if retrieval_hit:
            retrieval_hits += 1

        judge_result = judge_answer(
            question=question,
            result=result,
            retrieved_context=retrieved_context,
            judge_prompt=TEST_JUDGE_PROMPT,
            model=JUDGE_MODEL,
        )

        judge_label = judge_result["label"]

        if judge_label == "correct":
            correct += 1
        elif judge_label == "partially_correct":
            partially_correct += 1
        elif judge_label == "incorrect":
            incorrect += 1
        elif judge_label == "unsupported":
            unsupported += 1
        else:
            format_errors += 1

        log_entry = {
            "question": question,
            "expected_sources": expected_sources,
            "retrieval_hit": retrieval_hit,
            "judge_label": judge_label,
            "judge_reason": judge_result["reason"],
            "result": result,
            "retrieved_sources": retrieved_sources,
            "retrieved_context_count": len(retrieved_context),
        }
        results_log.append(log_entry)

        print(f"\nQuestion: {question}")
        print(f"Expected sources: {expected_sources}")
        print(f"Retrieved sources: {retrieved_sources}")
        print(f"Retrieval hit: {retrieval_hit}")
        print(f"Judge label: {judge_label}")
        print(f"Judge reason: {judge_result['reason']}")

    retrieval_accuracy_at_k = retrieval_hits / total if total > 0 else 0.0

    summary = {
        "total_questions": total,
        "retrieval_hits": retrieval_hits,
        "retrieval_accuracy_at_k": round(retrieval_accuracy_at_k, 4),
        "correct": correct,
        "partially_correct": partially_correct,
        "incorrect": incorrect,
        "unsupported": unsupported,
        "format_errors": format_errors,
        "judge_model": JUDGE_MODEL,
        "results": results_log,
    }

    with OUTPUT_FILE.open("w", encoding="utf-8") as f:
        json.dump(summary, f, indent=2, ensure_ascii=False)

    print("\n--- Evaluation Summary ---")
    print(f"Total Questions: {total}")
    print(f"Retrieval Hits@k: {retrieval_hits}")
    print(f"Retrieval Accuracy@k: {retrieval_accuracy_at_k:.2f}")
    print(f"Correct: {correct}")
    print(f"Partially Correct: {partially_correct}")
    print(f"Incorrect: {incorrect}")
    print(f"Unsupported: {unsupported}")
    print(f"Format Errors: {format_errors}")
    print(f"Results saved to: {OUTPUT_FILE.resolve()}")


if __name__ == "__main__":
    evaluate_test_questions()
