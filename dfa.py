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

# --------------------------------------------------
# EXPLICIT CHARACTER-LEVEL DFA FOR THE JSON FORMAT
# --------------------------------------------------

JSON_INTENTS = ["billing", "technical"]
JSON_PRIORITIES = ["normal", "high"]
JSON_CONTACTS = ["email", "phone"]

JSON_VALID_OUTPUTS = [
    (
        '{"intent":"' + intent +
        '","priority":"' + priority +
        '","contact":"' + contact + '"}'
    )
    for intent in JSON_INTENTS
    for priority in JSON_PRIORITIES
    for contact in JSON_CONTACTS
]

JSON_DEAD = "JSON_DEAD"

# Every prefix of every permitted JSON record is a DFA state.
JSON_STATES = {""}
for output in JSON_VALID_OUTPUTS:
    for i in range(1, len(output) + 1):
        JSON_STATES.add(output[:i])

JSON_ALPHABET = set("".join(JSON_VALID_OUTPUTS))
JSON_ACCEPTING = set(JSON_VALID_OUTPUTS)

# Build the transition function.
JSON_TRANSITIONS = {}

for state in JSON_STATES:
    for symbol in JSON_ALPHABET:
        candidate = state + symbol

        if candidate in JSON_STATES:
            JSON_TRANSITIONS[(state, symbol)] = candidate
        else:
            JSON_TRANSITIONS[(state, symbol)] = JSON_DEAD

# The dead state loops to itself for every alphabet character.
for symbol in JSON_ALPHABET:
    JSON_TRANSITIONS[(JSON_DEAD, symbol)] = JSON_DEAD

JSON_STATES.add(JSON_DEAD)


def run_json_dfa(text):
    """Return (accepted, final_state) for a JSON character sequence."""
    state = ""

    for character in text:
        state = JSON_TRANSITIONS.get(
            (state, character),
            JSON_DEAD
        )

        if state == JSON_DEAD:
            return False, JSON_DEAD

    return state in JSON_ACCEPTING, state


def is_valid_json_prefix(text):
    """True when text is a prefix of at least one permitted JSON record."""
    _, state = run_json_dfa(text)
    return state != JSON_DEAD


def is_complete_json(text):
    """True only when text is one of the eight complete JSON records."""
    accepted, _ = run_json_dfa(text)
    return accepted