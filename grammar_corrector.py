import torch

from transformers import (
    T5Tokenizer,
    T5ForConditionalGeneration
)


MODEL_PATH = "models/t5-grammar-final"


device = torch.device(
    "cuda" if torch.cuda.is_available() else "cpu"
)


print("Loading grammar correction model...")

tokenizer = T5Tokenizer.from_pretrained(
    MODEL_PATH
)

model = T5ForConditionalGeneration.from_pretrained(
    MODEL_PATH
)

model.to(device)

model.eval()

print("Model loaded successfully.")


def correct_sentence(text):

    input_text = "grammar: " + text

    inputs = tokenizer(
        input_text,
        return_tensors="pt",
        max_length=128,
        truncation=True
    )

    inputs = {
        key: value.to(device)
        for key, value in inputs.items()
    }

    with torch.no_grad():

        outputs = model.generate(
            **inputs,
            max_length=128,
            num_beams=4,
            early_stopping=True
        )

    result = tokenizer.decode(
        outputs[0],
        skip_special_tokens=True
    )

    return result


if __name__ == "__main__":

    text = "He go to school everyday."

    print("\nOriginal:")
    print(text)

    corrected = correct_sentence(text)

    print("\nCorrected:")
    print(corrected)