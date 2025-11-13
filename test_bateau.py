
from bateau import Bateau
from grille import Grille


def test_bateau_defauts():
    b = Bateau(2, 3)
    assert b.ligne == 2
    assert b.colonne == 3
    assert b.longueur == 1      
    assert b.vertical is False 

if __name__ == "__main__":
    test_bateau_defauts()
    print("Tests réussis")
