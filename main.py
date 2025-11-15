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
    

def bataille_navale():
    g = Grille(8, 10)          
    solution = Grille(8, 10)   
    flotte = placer_flotte(solution)   
    nombre_tirs = 0

    print("La Bataille Navale Commence")
    print("Tape : ligne colonne (exemple : 3 5)")
    print("💣 = touché, · = raté, le type de bateau sera révélé quand il aura coulé")

    while True:
        print(g)

        
        ligne_choisie, colonne_choisie = map(int, input("Tir : ").split())
        

        if not (0 <= ligne_choisie < g.nombre_lignes and 0 <= colonne_choisie < g.nombre_colonnes):
            print("Tu es hors de la grille !")
            continue

        if g.matrice[ligne_choisie][colonne_choisie] in ("💣", "·"):
            print("Tu as déjà tiré ici.\n")
            continue

        nombre_tirs += 1

        bateau_touché = None
        for bateau in flotte:
            if (ligne_choisie, colonne_choisie) in bateau.positions:
                bateau_touché = bateau
                break

        if bateau_touché is not None:
            g.tirer(ligne_choisie, colonne_choisie, "💣")
            print("Touché !")

            
            coulé = True
            for (x, y) in bateau_touché.positions:
                if g.matrice[x][y] != "💣":
                    coulé = False
                    break

            if coulé:
                for (x, y) in bateau_touché.positions:
                    g.matrice[x][y] = bateau_touché.marque
                print(f"Touché-coulé ! Le bateau coulé est {bateau_touché.marque}")
            print()
        else:
            
            g.tirer(ligne_choisie, colonne_choisie, "·")
            print("Manqué")

        
        tous_coulés = True
        for b in flotte:
            for (x, y) in b.positions:
                if g.matrice[x][y] != b.marque:
                    tous_coulés = False
                    break
            if not tous_coulés:
                break

        if tous_coulés:
            print(g)1 0 
            print(f"Bravo ! Flotte coulée en {nombre_tirs} coups.")
            break


if __name__ == "__main__":
    bataille_navale()
