"""Five-state DFA for the CSC 212 JSON Bouncer project."""
import argparse

INTENTS = {"I_B", "I_S"}
PRIORITIES = {"P_N", "P_H"}
CONTACTS = {"C_E", "C_P"}
ALPHABET = INTENTS | PRIORITIES | CONTACTS
Q0, Q1, Q2, Q3, QDEAD = "q0", "q1", "q2", "q3", "qdead"
STATES = {Q0, Q1, Q2, Q3, QDEAD}
ACCEPTING = {Q3}

# Complete transition table: unspecified moves go to the trap state.
TRANSITIONS = {(q, a): QDEAD for q in STATES for a in ALPHABET}
for a in INTENTS:
    TRANSITIONS[(Q0, a)] = Q1
for a in PRIORITIES:
    TRANSITIONS[(Q1, a)] = Q2
for a in CONTACTS:
    TRANSITIONS[(Q2, a)] = Q3
for a in ALPHABET:
    TRANSITIONS[(QDEAD, a)] = QDEAD

def tokenize(sequence):
    """Accept a whitespace-separated string or an iterable of symbols."""
    return sequence.split() if isinstance(sequence, str) else list(sequence)

def run_dfa(sequence):
    """Return (is_accepted, final_state). Unknown symbols are rejected."""
    state = Q0
    for symbol in tokenize(sequence):
        state = TRANSITIONS.get((state, symbol), QDEAD)
    return state in ACCEPTING, state

def is_valid(sequence):
    return run_dfa(sequence)[0]

def explain(sequence):
    accepted, state = run_dfa(sequence)
    result = "ACCEPTED" if accepted else "REJECTED"
    rendered = " ".join(tokenize(sequence))
    return f"{result}: {rendered or '<empty input>'} (final state: {state})"

if __name__ == "__main__":
    parser = argparse.ArgumentParser(description="Validate a JSON Bouncer symbol sequence.")
    parser.add_argument("symbols", nargs="*", help="Example: I_B P_N C_E")
    args = parser.parse_args()
    print(explain(args.symbols))
