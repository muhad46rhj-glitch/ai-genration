from collections import Counter


BOOKS = {

    "alice": """

    alice was sitting in the garden.

    alice saw a rabbit.

    the rabbit was running in the garden.

    alice followed the rabbit.

    """,

    "sherlock": """

    sherlock was a clever detective.

    sherlock solved many mysteries.

    the detective found a clue.

    sherlock followed the clue.

    """

}

def load_words(text):

    text = text.lower()

    words = "".join(
        ch if ch.isalpha() else " "
        for ch in text
    ).split()


    return words

def build_model(words):
    model = {}

    for current, following in zip(words, words[1:]):
        if current not in model:
            model[current] = Counter()

        model[current] = Counter()
    return model

def suggest(model, word, k=3):
    if words not in model:
        return[]

    counts = model[words]
    total = sum(counts.values())

    return [
        (next_words, count / total)
        for next_word, count in counts.most_common(k)
    ]


