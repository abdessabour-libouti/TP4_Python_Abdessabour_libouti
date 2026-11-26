from abc import ABC, abstractmethod
import math
import unittest


class ColorMixin:
    """Mixin pour gérer une couleur et un affichage colorisé (ANSI)."""

    COULEURS_ANSI = {
        "rouge": "\033[91m",
        "vert": "\033[92m",
        "jaune": "\033[93m",
        "bleu": "\033[94m",
        "magenta": "\033[95m",
        "cyan": "\033[96m",
        "blanc": "\033[97m",
    }
    RESET_ANSI = "\033[0m"

    def __init__(self, couleur="blanc", *args, **kwargs):
        self.couleur = couleur.lower()
        super().__init__(*args, **kwargs)

    def afficher_colore(self):
        code = self.COULEURS_ANSI.get(self.couleur, "")
        texte = str(self)
        if code:
            return f"{code}{texte}{self.RESET_ANSI}"
        return f"{texte} [couleur: {self.couleur}]"


class Forme(ABC):
    @abstractmethod
    def aire(self):
        pass

    def __str__(self):
        return f"{self.__class__.__name__} – aire : {self.aire():.2f}"


class Cercle(Forme):
    def __init__(self, rayon):
        self.rayon = rayon

    def aire(self):
        return math.pi * self.rayon ** 2


class Rectangle(Forme):
    def __init__(self, largeur, hauteur):
        self.largeur = largeur
        self.hauteur = hauteur

    def aire(self):
        return self.largeur * self.hauteur


class Carre(Rectangle):
    def __init__(self, cote, largeur=None, hauteur=None):
        # Vérification de la contrainte de côtés égaux si largeur/hauteur sont fournis
        if largeur is not None and largeur != cote:
            raise ValueError("Un carré doit avoir une largeur égale à son côté.")
        if hauteur is not None and hauteur != cote:
            raise ValueError("Un carré doit avoir une hauteur égale à son côté.")
        if largeur is not None and hauteur is not None and largeur != hauteur:
            raise ValueError("Un carré doit avoir des côtés égaux.")

        self.cote = cote
        super().__init__(cote, cote)


class CercleColore(ColorMixin, Cercle):
    def __init__(self, rayon, couleur="cyan"):
        super().__init__(couleur=couleur, rayon=rayon)


class CarreColore(ColorMixin, Carre):
    def __init__(self, cote, couleur="vert"):
        super().__init__(couleur=couleur, cote=cote)


class TestAiresFormes(unittest.TestCase):
    def test_aire_cercle(self):
        c = Cercle(3)
        self.assertAlmostEqual(c.aire(), math.pi * 9, places=6)

    def test_aire_rectangle(self):
        r = Rectangle(4, 5)
        self.assertEqual(r.aire(), 20)

    def test_aire_triangle(self):
        t = Triangle(6, 2)
        self.assertEqual(t.aire(), 6.0)

    def test_aire_carre(self):
        sq = Carre(4)
        self.assertEqual(sq.aire(), 16)
        self.assertEqual(sq.largeur, sq.hauteur)

    def test_carre_cotes_differents(self):
        with self.assertRaises(ValueError):
            Carre(4, largeur=4, hauteur=5)


class Triangle(Forme):
    def __init__(self, base, hauteur):
        self.base = base
        self.hauteur = hauteur

    def aire(self):
        return 0.5 * self.base * self.hauteur


if __name__ == "__main__":
    formes = [
        Cercle(3),
        Rectangle(4, 5),
        Triangle(6, 2)
    ]

    lignes_sortie = [str(f) for f in formes]

    carre = Carre(4)
    cercle_colore = CercleColore(2, "bleu")
    carre_colore = CarreColore(5, "jaune")

    lignes_sortie.append(str(carre))
    lignes_sortie.append(cercle_colore.afficher_colore())
    lignes_sortie.append(carre_colore.afficher_colore())

    # Exécution des tests unitaires sans polluer l'affichage principal
    loader = unittest.TestLoader()
    suite = loader.loadTestsFromTestCase(TestAiresFormes)
    runner = unittest.TextTestRunner(verbosity=0, stream=open("NUL", "w") if hasattr(__import__("os"), "name") and __import__("os").name == "nt" else open("/dev/null", "w"))
    result = runner.run(suite)
    lignes_sortie.append(f"Tests unitaires : {result.testsRun - len(result.failures) - len(result.errors)}/{result.testsRun} réussis")

    # Une seule sortie globale
    print("\n".join(lignes_sortie))