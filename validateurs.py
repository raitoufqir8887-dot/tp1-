"""Exercice 10 : décorateur de validation."""
import functools


def valider_positif(*indices: int):
    """Vérifie que les arguments positionnels aux indices donnés sont positifs.

    L'index 0 correspond à self.
    """
    def decorator(func):
        @functools.wraps(func)
        def wrapper(*args, **kwargs):
            for idx in indices:
                if idx < len(args):
                    valeur = args[idx]
                    if not isinstance(valeur, (int, float)) or valeur <= 0:
                        raise ValueError(f"L'argument à l'index {idx} doit être un nombre positif.")
            return func(*args, **kwargs)
        return wrapper
    return decorator


class Rectangle:
    @valider_positif(1, 2)  # largeur et hauteur
    def __init__(self, largeur: float, hauteur: float):
        self.largeur = largeur
        self.hauteur = hauteur

    @valider_positif(1)  # facteur
    def aire(self, facteur: float = 1.0) -> float:
        return self.largeur * self.hauteur * facteur


if __name__ == "__main__":
    rect = Rectangle(5, 10)
    print(rect.aire())  # 50.0
    try:
        rect.aire(-1)
    except ValueError as e:
        print(e)
    try:
        Rectangle(-5, 10)
    except ValueError as e:
        print(e)
