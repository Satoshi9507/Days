from typing import Any


def NULL_not_found(object: Any) -> int:
    """Affiche le nom, la valeur et le type d'une valeur nulle.

    Retourne 0 si la valeur est reconnue, sinon 1.
    """
    if object is None:
        print("Nothing:", object, type(object))
    elif type(object) is float and object != object:
        print("Cheese:", object, type(object))
    elif type(object) is bool and object is False:
        print("Fake:", object, type(object))
    elif type(object) is int and object == 0:
        print("Zero:", object, type(object))
    elif type(object) is str and object == "":
        print("Empty:", type(object))
    else:
        print("Type not Found")
        return 1
    return 0
