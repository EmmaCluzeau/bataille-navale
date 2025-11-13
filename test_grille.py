
from grille import Grille


def test_init():
    g = Grille(5, 8)
    assert len(g.matrice) == 5
    assert len(g.matrice[0]) == 8
    for ligne in g.matrice:
        assert all(cell == g.vide for cell in ligne)


def test_tirer():
    g = Grille()
    g.tirer(1, 2)
    assert g.matrice[1][2] == "x"


if __name__ == "__main__":
    test_init()
    test_tirer()
    print("Tests réussis")


from grille import Grille
g = Grille(5, 8)
print(g)
