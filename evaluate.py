
import csv
import io
import random
from contextlib import redirect_stdout

from constrained_decoder import (
    load_model,
    constrained_generate,
    unconstrained_generate,
    is_complete
)

NUM_TRIALS = 20


def is_valid_json_record(text):
    """Check whether the output contains an allowed JSON record."""
    import json

    # Look for a JSON object in the generated text.
    start = text.find("{")
    end = text.find("}", start + 1)

    if start == -1 or end == -1:
        return False

    candidate = text[start:end + 1]

    try:
        record = json.loads(candidate)
    except json.JSONDecodeError:
        return False

    return (
        set(record.keys()) == {"intent", "priority", "contact"}
        and record["intent"] in ["billing", "technical"]
        and record["priority"] in ["normal", "high"]
        and record["contact"] in ["email", "phone"]
    )


def main():
    print("Loading model...")
    tokenizer, model = load_model()

    results = []

    for trial in range(1, NUM_TRIALS + 1):
        print(f"Running trial {trial}/{NUM_TRIALS}")

        # Unconstrained generation
        random.seed(trial)
        with redirect_stdout(io.StringIO()):
            ordinary = unconstrained_generate(tokenizer, model)

        ordinary_valid = is_valid_json_record(ordinary)

        # Constrained generation
        with redirect_stdout(io.StringIO()):
            constrained = constrained_generate(tokenizer, model)

        constrained_valid = is_complete(constrained)

        results.append({
            "trial": trial,
            "unconstrained_valid": ordinary_valid,
            "constrained_valid": constrained_valid,
            "unconstrained_output": ordinary,
            "constrained_output": constrained
        })

    with open("evaluation_results.csv", "w", newline="", encoding="utf-8") as file:
        writer = csv.DictWriter(file, fieldnames=results[0].keys())
        writer.writeheader()
        writer.writerows(results)

    ordinary_count = sum(r["unconstrained_valid"] for r in results)
    constrained_count = sum(r["constrained_valid"] for r in results)

    print("\n===== EVALUATION SUMMARY =====")
    print(f"Trials: {NUM_TRIALS}")
    print(
        f"Unconstrained valid: {ordinary_count}/{NUM_TRIALS} "
        f"({ordinary_count / NUM_TRIALS * 100:.1f}%)"
    )
    print(
        f"Constrained valid: {constrained_count}/{NUM_TRIALS} "
        f"({constrained_count / NUM_TRIALS * 100:.1f}%)"
    )
    print("Detailed results saved to evaluation_results.csv")


if __name__ == "__main__":
    main()
