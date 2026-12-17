import torch
from transformers import AutoTokenizer, AutoModelForCausalLM

# --------------------------------------------------
# JSON BOUNCER: TOKEN-LEVEL CONSTRAINED DECODING
# --------------------------------------------------

MODEL_NAME = "gpt2"
MAX_NEW_TOKENS = 100

# The permitted JSON records.
INTENTS = ["billing", "technical"]
PRIORITIES = ["normal", "high"]
CONTACTS = ["email", "phone"]

VALID_OUTPUTS = [
    (
        '{"intent":"' + intent +
        '","priority":"' + priority +
        '","contact":"' + contact + '"}'
    )
    for intent in INTENTS
    for priority in PRIORITIES
    for contact in CONTACTS
]


def is_valid_prefix(text):
    """Return True if text can still become a valid JSON record."""
    return any(output.startswith(text) for output in VALID_OUTPUTS)


def is_complete(text):
    """Return True if text is one of the complete permitted records."""
    return text in VALID_OUTPUTS


def load_model():
    print("Loading GPT-2...")
    tokenizer = AutoTokenizer.from_pretrained(MODEL_NAME)
    model = AutoModelForCausalLM.from_pretrained(MODEL_NAME)
    model.eval()
    return tokenizer, model


def constrained_generate(tokenizer, model, max_new_tokens=MAX_NEW_TOKENS):
    """
    Generate a JSON record while masking tokens that cannot
    continue to a permitted record.
    """
    device = next(model.parameters()).device

    # GPT-2 uses its EOS token as the initial context.
    input_ids = torch.tensor(
        [[tokenizer.eos_token_id]], device=device
    )

    generated_ids = []
    current_text = ""

    for step in range(max_new_tokens):
        with torch.no_grad():
            outputs = model(input_ids=input_ids)
            logits = outputs.logits[0, -1, :]

        # Consider tokens in descending model-score order.
        ranked_tokens = torch.argsort(logits, descending=True)

        allowed_token = None

        # Expand the search until a token preserving the
        # valid-prefix condition is found.
        for token_id in ranked_tokens.tolist():
            if token_id == tokenizer.eos_token_id:
                continue

            candidate_ids = generated_ids + [token_id]
            candidate_text = tokenizer.decode(
                candidate_ids,
                skip_special_tokens=True,
                clean_up_tokenization_spaces=False
            )

            if is_valid_prefix(candidate_text):
                allowed_token = token_id
                break

        if allowed_token is None:
            raise RuntimeError(
                "No valid next token found. Generation stopped."
            )

        generated_ids.append(allowed_token)

        input_ids = torch.cat(
            [
                input_ids,
                torch.tensor([[allowed_token]], device=device)
            ],
            dim=1
        )

        current_text = tokenizer.decode(
            generated_ids,
            skip_special_tokens=True,
            clean_up_tokenization_spaces=False
        )

        print(f"Step {step + 1}: {current_text}")

        if is_complete(current_text):
            return current_text

    raise RuntimeError("Maximum generation length reached.")


def unconstrained_generate(tokenizer, model, max_new_tokens=MAX_NEW_TOKENS):
    """Generate text without the JSON constraint."""
    prompt = "Create a customer support JSON record:"

    inputs = tokenizer(prompt, return_tensors="pt")

    with torch.no_grad():
        output_ids = model.generate(
            **inputs,
            max_new_tokens=max_new_tokens,
            do_sample=True,
            temperature=0.8,
            pad_token_id=tokenizer.eos_token_id
        )

    return tokenizer.decode(
        output_ids[0],
        skip_special_tokens=True
    )


def main():
    tokenizer, model = load_model()

    print("\n" + "=" * 55)
    print("UNCONSTRAINED GENERATION")
    print("=" * 55)

    ordinary_output = unconstrained_generate(tokenizer, model)
    print(ordinary_output)

    print("\n" + "=" * 55)
    print("CONSTRAINED GENERATION")
    print("=" * 55)

    constrained_output = constrained_generate(tokenizer, model)

    print("\n" + "=" * 55)
    print("RESULTS")
    print("=" * 55)

    print("Unconstrained output:")
    print(ordinary_output)

    print("\nConstrained output:")
    print(constrained_output)

    print("\nConstrained output valid:", is_complete(constrained_output))


if __name__ == "__main__":
    main()
