from grille import Grille
from main import placer_flotte
from story_bateau import chevauchent

def test_placer_flotte():
    g = Grille(8, 10)
    flotte = placer_flotte(g)

    assert len(flotte) == 4

    for b in flotte:
        for (x, y) in b.positions:
            assert 0 <= x < g.nombre_lignes
            assert 0 <= y < g.nombre_colonnes

    for i in range(len(flotte)):
        for j in range(i + 1, len(flotte)):
            assert not chevauchent(flotte[i], flotte[j])

    print("Test réussi")

if __name__ == "__main__":
    test_placer_flotte()