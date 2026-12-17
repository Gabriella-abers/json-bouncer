import csv
from dfa import Q0, QDEAD, TRANSITIONS, ACCEPTING, tokenize

def process_dataset():
    accepted_count = 0
    rejected_count = 0

    with open("dataset.csv", newline="", encoding="utf-8") as file:
        reader = csv.DictReader(file)

        for row in reader:
            event_id = row["event_id"]
            scenario = row["scenario"]
            sequence = "" if row["sequence"] == "EMPTY" else row["sequence"]
            expected = row["expected"]

            state = Q0
            trace = [state]

            for symbol in tokenize(sequence):
                state = TRANSITIONS.get((state, symbol), QDEAD)
                trace.append(state)

            actual = "ACCEPT" if state in ACCEPTING else "REJECT"

            if actual == "ACCEPT":
                accepted_count += 1
            else:
                rejected_count += 1

            print(f"Event {event_id}: {scenario}")
            print(f"  Input: {sequence or '<empty>'}")
            print(f"  State trace: {' -> '.join(trace)}")
            print(f"  Expected: {expected} | Actual: {actual}")
            print(f"  Result: {'PASS' if actual == expected else 'FAIL'}")
            print()

    print("DATASET SUMMARY")
    print(f"Accepted: {accepted_count}")
    print(f"Rejected: {rejected_count}")
    print(f"Total: {accepted_count + rejected_count}")

if __name__ == "__main__":
    process_dataset()
