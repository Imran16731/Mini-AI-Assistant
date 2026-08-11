import difflib


def highlight_changes(original, corrected):

    original_words = original.split()
    corrected_words = corrected.split()

    matcher = difflib.SequenceMatcher(
        None,
        original_words,
        corrected_words
    )

    result = []

    for tag, i1, i2, j1, j2 in matcher.get_opcodes():

        if tag == "equal":

            result.extend(
                corrected_words[j1:j2]
            )

        elif tag == "replace":

            changed = " ".join(
                corrected_words[j1:j2]
            )

            result.append(
                f"**{changed}**"
            )

        elif tag == "insert":

            changed = " ".join(
                corrected_words[j1:j2]
            )

            result.append(
                f"**{changed}**"
            )

    return " ".join(result)