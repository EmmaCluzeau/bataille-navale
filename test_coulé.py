
from grille import Grille
from bateau import Bateau


def test_bateau_coulé_vrai():
    g = Grille(5, 5)
    b = Bateau(1, 1, 3)  
    g.ajoute(b)
    g.tirer(1, 1)
    g.tirer(1, 2)
    g.tirer(1, 3)
    assert b.coulé(g) == True


def test_bateau_coulé_faux():
    g = Grille(5, 5)
    b = Bateau(2, 0, 3, True)  
    g.ajoute(b)
    g.tirer(2, 0)
    g.tirer(3, 0)   #(4,0) n'a pas été touché donc False
    assert b.coulé(g) == False

if __name__ == "__main__":
    test_bateau_coulé_vrai()
    test_bateau_coulé_faux()
    print("Tests réussis")
