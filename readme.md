La Bataille Navale

C'est un projet Python permettant de simuler un jeu de bataille navale en console

Pour l'installer : 

- Crée un environnement virtuel et l'installer : 
python -m venv .venv
.venv\Scripts\activate

- Installe les dépendances : 
pip install -r requirements.txt



Lance le jeu : 
python main.py

Ensuite tu joues directement dans le terminal :

Tu as une grille de 8 lignes et 10 colonnes

4 types de bateaux sont placés aléatoirement (à la verticale ou à l'horizontale):
- Porte-avion (4 cases) 🚢
- Croiseur (3 cases) ⛴
- Torpilleur (2 cases) 🚣
- Sous-marin (2 cases) 🐟

Le placement aléatoire est garanti sans chevauchement

Pour jouer, c'est assez simple, dans le terminal, "Tir :" apparait

Tu rentres les coordonnées de l'endroit où tu veux tirer sous cette forme "5 3 " avec 5 le numéro de la ligne et 3 le numéro de la colonne
Attention la numérotation commence à zéro

Tu manques, un . apparait
Tu touches, une 💣 apparait

Puis tu continues à tirer.

Le type de bateau apparaît entièrement une fois coulé avec un message spécifique selon le type de bateau coulé

Quand tu auras coulé tous les bateaux, ton nombre de tir total pour gagner sera indiqué.

Bonne partie ! 