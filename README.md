# The JSON Bouncer

A Python implementation of deterministic finite automata (DFAs) for validating structured JSON output and demonstrating constrained language-model generation.

## Project Overview

This project explores how finite automata can restrict generated text to a predefined JSON format. It includes:

1. A five-state symbolic DFA for validating structured intent, priority, and contact sequences.
2. A character-level JSON DFA that recognizes eight permitted JSON records.
3. A GPT-2 constrained-generation experiment.
4. JFLAP automata models and valid/invalid test screenshots.
5. Automated tests and a 30-event dataset evaluation.

## Symbolic DFA

The symbolic alphabet contains:

- `I_B`, `I_S`: booking or support intent.
- `P_N`, `P_H`: normal or high priority.
- `C_E`, `C_P`: email or phone contact.

The DFA accepts exactly one symbol from each group in this order:

`(I_B | I_S)(P_N | P_H)(C_E | C_P)`

It contains five states: `q0`, `q1`, `q2`, `q3`, and `qdead`.

## Character-Level JSON DFA

The JSON DFA recognizes records with the following fields and permitted values:

- Intent: `billing` or `technical`
- Priority: `normal` or `high`
- Contact: `email` or `phone`

It accepts the eight combinations in the required JSON structure and rejects incomplete records, incorrect field order, invalid values, and trailing characters.

## GPT-2 Experiment

The constrained decoder uses the JSON DFA's prefix-validation and acceptance functions to restrict generation to valid permitted outputs.

The experiment compares unconstrained and constrained generation. The implementation uses token ranking and prefix checks; it is a constrained-generation demonstration rather than a general-purpose JSON decoder.

## Running the Project

Use Python 3.10 or later.

Activate the project environment:

```bash
conda activate jsonbouncer
```

Run the symbolic DFA:

```bash
python dfa.py I_B P_N C_E
```

Run the dataset:

```bash
python run_dataset.py
```

Run the constrained decoder:

```bash
python constrained_decoder.py
```

Run the automated tests:

```bash
python -m unittest tests.test_dfa test_constrained_decoder -v
```

## Testing

The latest recorded test run passed all 30 automated tests.

The tests cover valid records, invalid values, missing fields, incorrect field order, incomplete prefixes, extra characters, and DFA transition behavior.

## Dataset Evaluation

The project includes a 30-event dataset and evaluation output files. The evaluation compares valid-output rates for unconstrained and constrained generation.

See `evaluation_summary.txt` and `evaluation_results.csv` for the recorded results.

## JFLAP Files

- `json_bouncer.jff`: symbolic DFA.
- `json_bouncer_json_dfa.jff`: character-level JSON DFA.
- `jflap_valid_test.png`: screenshot of a valid test.
- `jflap_invalid_test.png`: screenshot of an invalid test.

## Project Limitations

The JSON DFA recognizes a finite set of predefined JSON strings. It is not a general JSON parser and does not support arbitrary nested JSON objects. The constrained decoder is also limited to the predefined output language.

A general nested JSON language requires more expressive machinery than a finite automaton.

## Repository Contents

The repository includes Python implementation files, JFLAP models, automated tests, dataset files, evaluation results, screenshots, and a bug log.


