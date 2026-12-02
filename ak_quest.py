
from kandinsky import *
import ion
import time

# AK QUEST - Prototype 1
# Deplacement et exploration

TAILLE = 16
LARGEUR = 20
HAUTEUR = 15

VERT = (65, 155, 75)
VERT_FONCE = (35, 105, 50)
EAU = (45, 125, 210)
PIERRE = (100, 100, 110)
BOIS = (125, 75, 35)
OR = (245, 190, 45)

# Creation du monde
monde = [["." for x in range(LARGEUR)]
         for y in range(HAUTEUR)]

# Murs autour de la carte
for x in range(LARGEUR):
    monde[0][x] = "#"
    monde[HAUTEUR - 1][x] = "#"

for y in range(HAUTEUR):
    monde[y][0] = "#"
    monde[y][LARGEUR - 1] = "#"

# Riviere
for y in range(2, 13):
    monde[y][12] = "~"

# Pont
for x in range(11, 14):
    monde[7][x] = "="

# Arbres
arbres = [
    (4, 3), (5, 3), (7, 2), (8, 4),
    (3, 6), (5, 8), (7, 9), (9, 11),
    (15, 2), (16, 3), (17, 6),
    (15, 9), (16, 10), (18, 11),
    (3, 12), (5, 12)
]

for x, y in arbres:
    monde[y][x] = "T"

# Coffre
monde[4][16] = "C"

# Position du joueur
joueur_x = 2
joueur_y = 2


def dessiner_case(x, y):
    case = monde[y][x]
    px = x * TAILLE
    py = y * TAILLE

    if case == ".":
        fill_rect(px, py, TAILLE, TAILLE, VERT)

    elif case == "#":
        fill_rect(px, py, TAILLE, TAILLE, PIERRE)

    elif case == "~":
        fill_rect(px, py, TAILLE, TAILLE, EAU)

    elif case == "=":
        fill_rect(px, py, TAILLE, TAILLE, BOIS)

    elif case == "T":
        fill_rect(px, py, TAILLE, TAILLE, VERT)
        fill_rect(px + 5, py + 9, 6, 7, BOIS)
        fill_rect(px + 2, py + 2, 12, 9, VERT_FONCE)
        fill_rect(px + 4, py, 8, 12, (45, 125, 55))

    elif case == "C":
        fill_rect(px, py, TAILLE, TAILLE, VERT)
        fill_rect(px + 3, py + 5, 10, 8, BOIS)
        fill_rect(px + 3, py + 4, 10, 3, OR)
        fill_rect(px + 7, py + 7, 3, 3, OR)


def dessiner_joueur():
    px = joueur_x * TAILLE
    py = joueur_y * TAILLE

    # Petit personnage pixel art
    fill_rect(px + 4, py + 2, 8, 10, (35, 65, 180))
    fill_rect(px + 5, py + 1, 6, 5, (245, 205, 155))
    fill_rect(px + 5, py + 11, 3, 4, (40, 40, 60))
    fill_rect(px + 9, py + 11, 3, 4, (40, 40, 60))


def dessiner_monde():
    for y in range(HAUTEUR):
        for x in range(LARGEUR):
            dessiner_case(x, y)

    dessiner_joueur()

    draw_string("AK QUEST - DEMO", 5, 225,
                (255, 255, 255), (30, 60, 100))


# Affichage initial
dessiner_monde()

# Boucle du jeu
while True:

    if ion.keydown(ion.KEY_BACK):
        break

    dx = 0
    dy = 0

    if ion.keydown(ion.KEY_LEFT):
        dx = -1
    elif ion.keydown(ion.KEY_RIGHT):
        dx = 1
    elif ion.keydown(ion.KEY_UP):
        dy = -1
    elif ion.keydown(ion.KEY_DOWN):
        dy = 1

    if dx != 0 or dy != 0:

        nouveau_x = joueur_x + dx
        nouveau_y = joueur_y + dy

        case = monde[nouveau_y][nouveau_x]

        # Les murs, arbres et l'eau bloquent
        if case not in ["#", "T", "~"]:

            dessiner_case(joueur_x, joueur_y)

            joueur_x = nouveau_x
            joueur_y = nouveau_y

            dessiner_joueur()

    time.sleep(0.12)
