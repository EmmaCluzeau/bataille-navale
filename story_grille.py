def créer_grille(lignes,colonnes):
    grille = [["~" for _ in range(colonnes)] for _ in range(lignes)] # - est le sympbole que j'utilise pour la grille vide (donc l'eau sans bateau)
    return grille


def afficher_grille(grille):
    for ligne in grille:
        print(" ".join(ligne))




def rentrer_coordonnées():
        x = int(input("Entrez la coordonnée x (colonne) : "))
        y = int(input("Entrez la coordonnée y (ligne) : "))
        return x, y


def tirer(grille, x, y):
    if 0 <= y < len(grille) and 0 <= x < len(grille[0]):
        grille[y][x] = "X"  # la croix représente un tir
    else:
        print("Tir en dehors de la grille ")


def retour_en_2():
    grille = créer_grille()
    while True:
        afficher_grille(grille)
        x, y = rentrer_coordonnées()
        tirer(grille, x, y)
        # Ici, on vérifiera si la partie est terminée
        # break  # on active plus tard selon les règles du jeu




#if __name__ == "__main__":
#  retour_en_2()


