import re


def repeated_word_rule(text):

    pattern = r'\b(\w+)\s+\1\b'

    matches = re.findall(
        pattern,
        text,
        flags=re.IGNORECASE
    )

    return matches


def subject_verb_rule(text):

    corrections = []

    patterns = {
        r'\bHe go\b': 'He goes',
        r'\bShe go\b': 'She goes',
        r'\bIt go\b': 'It goes',

        r'\bHe have\b': 'He has',
        r'\bShe have\b': 'She has',
        r'\bIt have\b': 'It has',

        r'\bThey was\b': 'They were',
        r'\bWe was\b': 'We were',
        r'\bYou was\b': 'You were',

        r'\bI is\b': 'I am',
        r'\bHe are\b': 'He is',
        r'\bShe are\b': 'She is',
        r'\bIt are\b': 'It is'
    }

    for pattern, replacement in patterns.items():

        match = re.search(
            pattern,
            text,
            re.IGNORECASE
        )

        if match:

            corrections.append({
                "original": match.group(),
                "correction": replacement
            })

    return corrections


def article_rule(text):

    corrections = []

    patterns = {
        r'\ban university\b': 'a university',
        r'\ba apple\b': 'an apple',
        r'\ba orange\b': 'an orange',
        r'\ba umbrella\b': 'an umbrella'
    }

    for pattern, replacement in patterns.items():

        match = re.search(
            pattern,
            text,
            re.IGNORECASE
        )

        if match:

            corrections.append({
                "original": match.group(),
                "correction": replacement
            })

    return corrections


def punctuation_rule(text):

    corrections = []

    text = text.strip()

    if text and text[-1] not in ".!?":

        corrections.append({
            "original": text[-1],
            "correction": text[-1] + "."
        })

    return corrections


def check_grammar(text):

    return {
        "repeated_words": repeated_word_rule(text),
        "subject_verb": subject_verb_rule(text),
        "articles": article_rule(text),
        "punctuation": punctuation_rule(text)
    }


if __name__ == "__main__":

    text = "He go to school. He have a apple apple"

    print("Input:")
    print(text)

    print("\nGrammar Analysis:")

    results = check_grammar(text)

    for category, errors in results.items():

        print(f"\n{category}:")

        if errors:
            for error in errors:
                print(error)
        else:
            print("No issue detected.")