import sys


def to_number(text):
    """Transforme un texte comme "42" en nombre 42."""
    digits = {"0": 0, "1": 1, "2": 2, "3": 3, "4": 4,
              "5": 5, "6": 6, "7": 7, "8": 8, "9": 9}
    assert text != "", "the arguments are bad"
    n = 0
    for c in text:
        assert c in digits, "the arguments are bad"
        n = n * 10 + digits[c]
    return n


def cut_words(text):
    """Coupe le texte en une liste de mots."""
    words = []
    word = ""
    for c in text:
        if c != " ":
            word += c
        elif word != "":
            words += [word]
            word = ""
    if word != "":
        words += [word]
    return words


def keep_words(words, test):
    """Garde seulement les mots pour lesquels test(mot) est vrai."""
    return [word for word in words if test(word)]


def main():
    """Affiche les mots de S qui ont plus de N lettres."""
    try:
        nb_args = 0
        for arg in sys.argv:
            nb_args += 1
        assert nb_args == 3, "the arguments are bad"

        words = cut_words(sys.argv[1])
        n = to_number(sys.argv[2])
        print(keep_words(words, lambda word: word[n:] != ""))
    except AssertionError as error:
        print(f"AssertionError: {error}")


if __name__ == "__main__":
    main()
