import random
from grille import Grille
from bateau import PorteAvion, Croiseur, Torpilleur, SousMarin
from story_bateau import chevauchent

def placer_flotte(g):   #g est une grille
    
    flotte = []
    types = [PorteAvion, Croiseur, Torpilleur, SousMarin]

    for unbateau in types:
        placements_possibles = []

        for ligne in range(g.nombre_lignes):
            for colonne in range(g.nombre_colonnes):
                for vertical in (False, True):
                    b = unbateau(ligne, colonne, vertical)

                    
                    ok_dans_la_grille = True
                    for (L, C) in b.positions:
                        if not (0 <= L < g.nombre_lignes and 0 <= C < g.nombre_colonnes):
                            ok_dans_la_grille = False
                            break
                    if not ok_dans_la_grille:
                        continue

                    chevauchement = False
                    for autre_bateau in flotte:
                        if chevauchent(b, autre_bateau):
                            chevauchement = True
                            break
                    if chevauchement:
                        continue

            
                    placements_possibles.append(b)

        
        bateau_choisi = random.choice(placements_possibles)
        flotte.append(bateau_choisi)
        g.ajoute(bateau_choisi)

    return flotte
    
