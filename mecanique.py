"""Petites fonctions de mécanique indépendantes de l'interface Tkinter."""
import random


def position_aleatoire(largeur, hauteur, taille):
    """Renvoie le coin supérieur gauche d'une cible qui reste dans la zone."""
    max_x = max(0, largeur - taille)
    max_y = max(0, hauteur - taille)
    return random.randint(0, max_x), random.randint(0, max_y)


def cible_touchee(canvas, cible, x, y):
    """Indique si le clic touche la cible affichée sur le canvas."""
    return cible in canvas.find_overlapping(x, y, x, y)


def record_battu(score, ancien_record):
    return score > ancien_record

