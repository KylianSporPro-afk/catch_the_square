"""Petites fonctions de mécanique indépendantes de l'interface Tkinter."""
import random


def position_aleatoire(largeur, hauteur, taille):
    """Renvoie le coin supérieur gauche d'une cible qui reste dans la zone."""
    return random.randint(0, largeur - taille), random.randint(0, hauteur - taille)


def cible_touchee(canvas, cible, x, y):
    """Indique si le clic touche la cible affichée sur le canvas."""
    return cible in canvas.find_overlapping(x, y, x, y)


def record_battu(score, ancien_record):
    return score > ancien_record
