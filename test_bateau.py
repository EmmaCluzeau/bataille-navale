
from bateau import Bateau
from grille import Grille


def test_bateau_defauts():
    b = Bateau(2, 3)
    assert b.ligne == 2
    assert b.colonne == 3
    assert b.longueur == 1      
    assert b.vertical is False 

def test_positions_horizontal():
    b = Bateau(2, 3, longueur=3)
    assert b.positions == [(2, 3), (2, 4), (2, 5)]


def test_positions_vertical():
    b = Bateau(2, 3, longueur=3, vertical=True)
    assert b.positions == [(2, 3), (3, 3), (4, 3)]

def test_ajoute_bateau_ok():
    g = Grille(2, 3)
    g.ajoute(Bateau(1, 0, longueur=2, vertical=False))
    assert g.matrice == [
        ["~","~","~"],
        ["⛵","⛵","~"]
    ]


def test_ajoute_bateau_inchangée():
    g = Grille(2, 3)
    g.ajoute(Bateau(1, 0, longueur=2, vertical=True))
    g.ajoute(Bateau(1, 0, longueur=4, vertical=True))
    assert g.matrice == [
        ["~","~","~"],
        ["~","~","~"]
    ]



if __name__ == "__main__":
    test_bateau_defauts()
    test_positions_horizontal()
    test_positions_vertical()
    test_ajoute_bateau_ok()
    test_ajoute_bateau_inchangée()
    print("Tests réussis")
