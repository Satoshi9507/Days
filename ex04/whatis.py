import sys


def main():
    """Dit si le nombre donné en argument est pair ou impair."""
    try:
        nb_args = 0
        for arg in sys.argv:
            nb_args += 1

        if nb_args == 1:
            return
        assert nb_args == 2, "more than one argument is provided"

        number = sys.argv[1]
        if number != "" and number[0] == "-":
            number = number[1:]
        assert number != "", "argument is not an integer"
        for c in number:
            assert c in "0123456789", "argument is not an integer"

        if number[-1] in "02468":
            print("I'm Even.")
        else:
            print("I'm Odd.")
    except AssertionError as error:
        print(f"AssertionError: {error}")


if __name__ == "__main__":
    main()
