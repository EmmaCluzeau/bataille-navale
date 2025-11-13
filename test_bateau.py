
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


if __name__ == "__main__":
    test_bateau_defauts()
    test_positions_horizontal()
    test_positions_vertical()
    print("Tests réussis")
