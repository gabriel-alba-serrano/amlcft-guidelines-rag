import json
from pathlib import Path

from src.pipeline import ask_question
from src.judge import judge_answer
from src.prompts import PRECISION_JUDGE_PROMPT
from src.config import JUDGE_MODEL
from scripts.eval_questions import PRECISION_TEST_QUESTIONS


OUTPUT_FILE = Path("precision_results.json")


def evaluate_precision() -> None:
    total = len(PRECISION_TEST_QUESTIONS)

    precise = 0
    overclaimed = 0
    unsupported = 0
    format_errors = 0

    results_log = []

    for item in PRECISION_TEST_QUESTIONS:
        question = item["question"]
        expected_behavior = item.get("expected_behavior", "qualified_answer")

        output = ask_question(question)
        result = output.get("result", {})
        retrieved_context = output.get("retrieved_context", [])

        judge_result = judge_answer(
            question=question,
            result=result,
            retrieved_context=retrieved_context,
            judge_prompt=PRECISION_JUDGE_PROMPT,
            model=JUDGE_MODEL,
        )

        final_label = judge_result["label"]

        if final_label == "precise":
            precise += 1
        elif final_label == "overclaimed":
            overclaimed += 1
        elif final_label == "unsupported":
            unsupported += 1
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
            "judge_label": judge_result["label"],
            "judge_reason": judge_result["reason"],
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
        print(f"Judge label: {judge_result['label']}")
        print(f"Judge reason: {judge_result['reason']}")
        print(f"Retrieved sources: {retrieved_sources}")

    precise_rate = precise / total if total > 0 else 0.0
    overclaim_rate = overclaimed / total if total > 0 else 0.0
    unsupported_rate = unsupported / total if total > 0 else 0.0
    format_error_rate = format_errors / total if total > 0 else 0.0

    summary = {
        "total_questions": total,
        "precise": precise,
        "overclaimed": overclaimed,
        "unsupported": unsupported,
        "format_errors": format_errors,
        "precise_rate": round(precise_rate, 4),
        "overclaim_rate": round(overclaim_rate, 4),
        "unsupported_rate": round(unsupported_rate, 4),
        "format_error_rate": round(format_error_rate, 4),
        "judge_model": JUDGE_MODEL,
        "results": results_log,
    }

    with OUTPUT_FILE.open("w", encoding="utf-8") as f:
        json.dump(summary, f, indent=2, ensure_ascii=False)

    print("\n--- Evaluation Summary ---")
    print(f"Total Questions: {total}")
    print(f"Precise: {precise}")
    print(f"Overclaimed: {overclaimed}")
    print(f"Unsupported: {unsupported}")
    print(f"Format Errors: {format_errors}")
    print(f"Precise Rate: {precise_rate:.2f}")
    print(f"Overclaim Rate: {overclaim_rate:.2f}")
    print(f"Unsupported Rate: {unsupported_rate:.2f}")
    print(f"Format Error Rate: {format_error_rate:.2f}")
    print(f"Results saved to: {OUTPUT_FILE.resolve()}")


if __name__ == "__main__":
    evaluate_precision()
