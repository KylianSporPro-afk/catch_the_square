"""Dessins des cibles disponibles dans le jeu."""
import math


def etoile(canvas, x, y, taille, couleur):
    """Dessine une étoile à cinq branches dans le carré donné."""
    centre_x = x + taille / 2
    centre_y = y + taille / 2
    rayon_exterieur = taille / 2
    rayon_interieur = rayon_exterieur * 0.42
    points = []
    for i in range(10):
        angle = -math.pi / 2 + i * math.pi / 5
        rayon = rayon_exterieur if i % 2 == 0 else rayon_interieur
        points.extend((centre_x + rayon * math.cos(angle), centre_y + rayon * math.sin(angle)))
    return canvas.create_polygon(points, fill=couleur, outline="")


def cible(canvas, x, y, taille):
    """Dessine une cible rouge et blanche, du bord vers le centre."""
    identifiants = []
    anneaux = (("red", 1.0), ("white", 0.76), ("red", 0.52), ("white", 0.28), ("red", 0.12))
    for couleur, proportion in anneaux:
        marge = (taille - taille * proportion) / 2
        identifiants.append(canvas.create_oval(
            x + marge, y + marge,
            x + taille - marge, y + taille - marge,
            fill=couleur, outline=couleur,
        ))
    return identifiants

def logo(canvas):
    """Dessine le petit logo du jeu dans un canvas Tkinter."""
    canvas.create_rectangle(0, 0, 84, 84, fill="#253b80", outline="")
    canvas.create_oval(9, 9, 75, 75, fill="#f04452", outline="white", width=2)
    canvas.create_oval(18, 18, 66, 66, fill="#fffaf0", outline="white", width=1)
    canvas.create_oval(27, 27, 57, 57, fill="#f04452", outline="")
    canvas.create_oval(36, 36, 48, 48, fill="#ffd166", outline="")
    canvas.create_polygon(57, 56, 76, 75, 67, 76, 64, 83, 53, 61,
                          fill="#fffaf0", outline="#253b80", width=2)

