"""Point de lancement du jeu. Exécuter ce fichier pour jouer."""
import tkinter as tk

from interface import Jeu


if __name__ == "__main__":
    fenetre = tk.Tk()
    Jeu(fenetre)
    fenetre.mainloop()
