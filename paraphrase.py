import torch

from transformers import (
    AutoTokenizer,
    AutoModelForSeq2SeqLM
)


MODEL_NAME = "Vamsi/T5_Paraphrase_Paws"


device = torch.device(
    "cuda" if torch.cuda.is_available() else "cpu"
)


print("Loading paraphrasing model...")

tokenizer = AutoTokenizer.from_pretrained(
    MODEL_NAME
)

model = AutoModelForSeq2SeqLM.from_pretrained(
    MODEL_NAME
)

model.to(device)

model.eval()

print("Paraphrasing model loaded.")


def paraphrase(text):

    input_text = "paraphrase: " + text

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
            num_beams=5,
            num_return_sequences=1
        )

    result = tokenizer.decode(
        outputs[0],
        skip_special_tokens=True
    )

    return result


if __name__ == "__main__":

    text = "I like studying computer science."

    print("\nOriginal:")
    print(text)

    print("\nParaphrased:")

    print(
        paraphrase(text)
    )