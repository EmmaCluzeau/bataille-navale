class Grille :

    def __init__(self, nombre_lignes=5, nombre_colonnes=8):
        self.vide = "~"  # caractère pour une case vide
        self.nombre_colonnes = nombre_colonnes
        self.nombre_lignes = nombre_lignes
        self.matrice = [[self.vide for _ in range(nombre_colonnes)] for _ in range(nombre_lignes)]

    def afficher(self):
        for ligne in self.matrice:
            print(" ".join(ligne))


    def tirer(self, ligne, colonne, touche="x"):
        if 0 <= ligne < len(self.matrice) and 0 <= colonne < self.nombre_colonnes:
            self.matrice[ligne][colonne] = touche
        else:
            print("Tir en dehors de la grille")

    
    def __str__(self):
        resultat = ""
        for ligne in self.matrice:
            resultat += "".join(ligne) + "\n"
        return resultat
    
    def ajoute(self, bateau):
        for (x, y) in bateau.positions:
            if x < 0 or x >= self.nombre_lignes or y < 0 or y >= self.nombre_colonnes:
                return  


        for (x, y) in bateau.positions:
            self.matrice[x][y] = "⛵"

