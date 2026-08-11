import re


COMMON_WORDS = {
    "a", "an", "the",
    "i", "you", "he", "she", "it", "we", "they",
    "am", "is", "are", "was", "were",
    "be", "been", "being",
    "have", "has", "had",
    "do", "does", "did",
    "go", "goes", "went", "going",
    "come", "comes", "came",
    "make", "makes", "made",
    "take", "takes", "took",
    "get", "gets", "got",
    "give", "gives", "gave",
    "see", "sees", "saw",
    "know", "knows", "knew",
    "think", "thinks", "thought",
    "want", "wants", "wanted",
    "need", "needs", "needed",
    "like", "likes", "liked",
    "love", "loves", "loved",

    "school", "college", "university",
    "student", "students", "teacher", "teachers",
    "class", "classroom",

    "book", "books",
    "computer", "computers",
    "science", "engineering",
    "language", "english",
    "grammar", "sentence", "sentences",
    "word", "words",
    "writing", "write", "writes", "wrote",

    "good", "bad", "better", "best",
    "beautiful", "great", "important",
    "easy", "difficult",

    "hello", "world",
    "friend", "friends",
    "today", "tomorrow", "yesterday",

    "in", "on", "at", "to", "from",
    "for", "with", "about", "of", "by",
    "as", "into", "over", "under",

    "and", "or", "but", "because",
    "if", "while", "although",

    "this", "that", "these", "those",

    "my", "your", "his", "her", "our", "their",

    "not", "very", "also", "only",
    "just", "really"
}


def levenshtein_distance(a, b):

    m = len(a)
    n = len(b)

    dp = [[0] * (n + 1) for _ in range(m + 1)]

    for i in range(m + 1):
        dp[i][0] = i

    for j in range(n + 1):
        dp[0][j] = j

    for i in range(1, m + 1):

        for j in range(1, n + 1):

            if a[i - 1].lower() == b[j - 1].lower():
                cost = 0
            else:
                cost = 1

            dp[i][j] = min(
                dp[i - 1][j] + 1,
                dp[i][j - 1] + 1,
                dp[i - 1][j - 1] + cost
            )

    return dp[m][n]


def get_closest_word(word):

    best_word = word
    best_distance = float("inf")

    for candidate in COMMON_WORDS:

        distance = levenshtein_distance(
            word.lower(),
            candidate.lower()
        )

        if distance < best_distance:
            best_distance = distance
            best_word = candidate

    return best_word, best_distance


def check_word(word, max_distance=2):

    clean_word = word.lower()

    if len(clean_word) <= 2:

        return {
            "word": word,
            "correct": True,
            "suggestion": word,
            "distance": 0
        }

    if clean_word in COMMON_WORDS:

        return {
            "word": word,
            "correct": True,
            "suggestion": word,
            "distance": 0
        }

    suggestion, distance = get_closest_word(clean_word)

    if distance <= max_distance:

        return {
            "word": word,
            "correct": False,
            "suggestion": suggestion,
            "distance": distance
        }

    return {
        "word": word,
        "correct": False,
        "suggestion": None,
        "distance": distance
    }


def check_spelling(text, max_distance=2):

    words = re.findall(r"\b[a-zA-Z]+\b", text)

    errors = []

    for word in words:

        result = check_word(
            word,
            max_distance
        )

        if not result["correct"]:
            errors.append(result)

    return errors


def correct_spelling(text, max_distance=2):

    def replace_word(match):

        word = match.group()

        result = check_word(
            word,
            max_distance
        )

        suggestion = result["suggestion"]

        if suggestion is None:
            return word

        if word[0].isupper():
            suggestion = suggestion.capitalize()

        return suggestion

    return re.sub(
        r"\b[a-zA-Z]+\b",
        replace_word,
        text
    )


if __name__ == "__main__":

    text = "He is a good studnt."

    print("Original:")
    print(text)

    print("\nSpelling Errors:")

    errors = check_spelling(text)

    for error in errors:
        print(
            error["word"],
            "->",
            error["suggestion"],
            "| distance:",
            error["distance"]
        )

    print("\nCorrected:")
    print(correct_spelling(text))