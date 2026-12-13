import sys


def main():
    """Traduit le texte donné en argument en code morse."""
    NESTED_MORSE = {
        " ": "/ ",
        "A": ".- ", "a": ".- ",
        "B": "-... ", "b": "-... ",
        "C": "-.-. ", "c": "-.-. ",
        "D": "-.. ", "d": "-.. ",
        "E": ". ", "e": ". ",
        "F": "..-. ", "f": "..-. ",
        "G": "--. ", "g": "--. ",
        "H": ".... ", "h": ".... ",
        "I": ".. ", "i": ".. ",
        "J": ".--- ", "j": ".--- ",
        "K": "-.- ", "k": "-.- ",
        "L": ".-.. ", "l": ".-.. ",
        "M": "-- ", "m": "-- ",
        "N": "-. ", "n": "-. ",
        "O": "--- ", "o": "--- ",
        "P": ".--. ", "p": ".--. ",
        "Q": "--.- ", "q": "--.- ",
        "R": ".-. ", "r": ".-. ",
        "S": "... ", "s": "... ",
        "T": "- ", "t": "- ",
        "U": "..- ", "u": "..- ",
        "V": "...- ", "v": "...- ",
        "W": ".-- ", "w": ".-- ",
        "X": "-..- ", "x": "-..- ",
        "Y": "-.-- ", "y": "-.-- ",
        "Z": "--.. ", "z": "--.. ",
        "0": "----- ",
        "1": ".---- ",
        "2": "..--- ",
        "3": "...-- ",
        "4": "....- ",
        "5": "..... ",
        "6": "-.... ",
        "7": "--... ",
        "8": "---.. ",
        "9": "----. ",
    }
    try:
        nb_args = 0
        for arg in sys.argv:
            nb_args += 1
        assert nb_args == 2, "the arguments are bad"

        result = ""
        for c in sys.argv[1]:
            assert c in NESTED_MORSE, "the arguments are bad"
            result += NESTED_MORSE[c]
        print(result[:-1])
    except AssertionError as error:
        print(f"AssertionError: {error}")


if __name__ == "__main__":
    main()
