import torch

from transformers import (
    AutoTokenizer,
    AutoModelForSeq2SeqLM
)


# =========================================================
# MODEL
# =========================================================

MODEL_NAME = "facebook/bart-large-cnn"


device = torch.device(
    "cuda" if torch.cuda.is_available() else "cpu"
)


print("Loading summarization model...")


tokenizer = AutoTokenizer.from_pretrained(
    MODEL_NAME
)


model = AutoModelForSeq2SeqLM.from_pretrained(
    MODEL_NAME
)


model.to(device)

model.eval()


print("Summarization model loaded successfully.")


# =========================================================
# SUMMARIZATION FUNCTION
# =========================================================

def summarize(text):

    # Remove unnecessary spaces
    text = " ".join(text.split())

    # Very short text does not need summarization
    words = text.split()

    if len(words) < 40:
        return text

    # Tokenize input
    inputs = tokenizer(
        text,
        return_tensors="pt",
        max_length=1024,
        truncation=True
    )

    # Move tensors to CPU/GPU
    inputs = {
        key: value.to(device)
        for key, value in inputs.items()
    }


    # Generate summary
    with torch.no_grad():

        outputs = model.generate(
            **inputs,
            max_length=80,
            min_length=20,
            num_beams=4,
            length_penalty=2.0,
            early_stopping=True
        )


    # Convert tokens back to text
    summary = tokenizer.decode(
        outputs[0],
        skip_special_tokens=True
    )


    return summary


# =========================================================
# TEST
# =========================================================

if __name__ == "__main__":

    text = """
    Artificial intelligence is becoming increasingly important
    in many areas of computer science. It is used in healthcare,
    education, transportation, finance, and many other fields.
    Machine learning allows computers to learn patterns from data
    and make predictions or decisions without being explicitly
    programmed for every situation. Deep learning is a branch of
    machine learning that uses neural networks with many layers.
    These technologies are being used to solve complex problems
    and automate many tasks.
    """

    print("\nOriginal:")
    print(text)

    print("\nGenerating summary...")

    result = summarize(text)

    print("\nSummary:")
    print(result)