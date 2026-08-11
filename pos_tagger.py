import nltk
from nltk import word_tokenize, pos_tag


def get_pos_tags(text):

    words = word_tokenize(text)

    return pos_tag(words)


if __name__ == "__main__":

    text = "He goes to school every day."

    print("Input:")
    print(text)

    print("\nPOS Tags:")

    tags = get_pos_tags(text)

    for word, tag in tags:

        print(
            f"{word} -> {tag}"
        )