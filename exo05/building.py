import sys


def count(text, chars):
    """Compte combien de caractères de text se trouvent dans chars."""
    nb = 0
    for c in text:
        if c in chars:
            nb += 1
    return nb


def main():
    """Compte les majuscules, minuscules, ponctuations, espaces et chiffres."""
    try:
        nb_args = 0
        for arg in sys.argv:
            nb_args += 1
        assert nb_args <= 2, "more than one argument is provided"

        if nb_args == 2 and sys.argv[1] != "":
            text = sys.argv[1]
        else:
            print("What is the text to count?")
            text = ""
            for line in sys.stdin:
                text = line
                break

        total = 0
        for c in text:
            total += 1

        upper = count(text, "ABCDEFGHIJKLMNOPQRSTUVWXYZ")
        lower = count(text, "abcdefghijklmnopqrstuvwxyz")
        punct = count(text, "!\"#$%&'()*+,-./:;<=>?@[\\]^_`{|}~")
        spaces = count(text, " \t\n\r")
        digits = count(text, "0123456789")

        print(f"The text contains {total} characters:")
        print(f"{upper} upper letters")
        print(f"{lower} lower letters")
        print(f"{punct} punctuation marks")
        print(f"{spaces} spaces")
        print(f"{digits} digits")
    except AssertionError as error:
        print(f"AssertionError: {error}")
    except KeyboardInterrupt:
        print("")


if __name__ == "__main__":
    main()
