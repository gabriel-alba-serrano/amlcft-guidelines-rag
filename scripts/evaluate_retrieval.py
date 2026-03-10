from src.retrieve import retrieve_context
from scripts.eval_questions import TEST_QUESTIONS


def evaluate_retrieval():
    correct = 0
    total = len(TEST_QUESTIONS)

    for item in TEST_QUESTIONS:
        question = item["question"]
        expected_source = item["expected_source"]

        results = retrieve_context(question)
        metadatas = results.get("metadatas", [[]])[0]

        retrieved_sources = [meta.get("source", "") for meta in metadatas]

        is_correct = expected_source in retrieved_sources
        if is_correct:
            correct += 1

        print(f"\nQuestion: {question}")
        print(f"Expected source: {expected_source}")
        print(f"Retrieved sources: {retrieved_sources}")
        print(f"Correct: {is_correct}")

    accuracy = correct / total if total > 0 else 0
    print(f"\nRetrieval Accuracy@k: {accuracy:.2f}")


if __name__ == "__main__":
    evaluate_retrieval()