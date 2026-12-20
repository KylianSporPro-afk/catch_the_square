"""Fenêtre et écrans du jeu Attrape la cible."""
import tkinter as tk

import mecanique
import personnalisation as options
import scores


class Jeu:
    def __init__(self, fenetre):
        self.fenetre = fenetre
        self.score = 0
        self.temps_restant = 0
        self.duree_partie = 30
        self.taille = options.TAILLES["Moyen"]
        self.cible = None
        self.partie_active = False
        self.identifiant_timer = None

        fenetre.title("Attrape le carré")
        fenetre.resizable(False, False)
        self.accueil = tk.Frame(fenetre)
        self.ecran_jeu = tk.Frame(fenetre)
        self.ecran_fin = tk.Frame(fenetre)

        self.niveau = tk.StringVar(value="Moyen")
        self.duree = tk.IntVar(value=30)
        self.fond = tk.StringVar(value="Blanc")
        self.couleur = tk.StringVar(value="Rouge")
        self.forme = tk.StringVar(value="Carré")
        self._construire_accueil()
        self._construire_jeu()
        self._construire_fin()
        self.maj_record()
        self.afficher(self.accueil)

    def _construire_accueil(self):
        tk.Label(self.accueil, text="Attrape la cible !", font=("Arial", 26, "bold")).pack(pady=10)
        tk.Label(self.accueil, text="Difficulté :", font=("Arial", 14)).pack()
        for nom, taille in options.TAILLES.items():
            tk.Radiobutton(
                self.accueil, text=f"{nom} (cible de {taille} px)",
                variable=self.niveau, value=nom, command=self.maj_record,
            ).pack(anchor="w", padx=80)
        tk.Label(self.accueil, text="Durée de la partie :", font=("Arial", 14)).pack(pady=(12, 0))
        tk.OptionMenu(self.accueil, self.duree, *options.DUREES,
                      command=lambda *_: self.maj_record()).pack()
        tk.Label(self.accueil, text="Apparence :", font=("Arial", 14)).pack(pady=(12, 5))
        cadre = tk.Frame(self.accueil)
        cadre.pack()
        for colonne, (titre, variable, choix) in enumerate((
            ("Fond", self.fond, options.FONDS),
            ("Couleur", self.couleur, options.COULEURS),
            ("Forme", self.forme, options.FORMES),
        )):
            tk.Label(cadre, text=titre).grid(row=0, column=colonne, padx=5)
            tk.OptionMenu(cadre, variable, *choix).grid(row=1, column=colonne, padx=5)
        self.label_record = tk.Label(self.accueil, text="", font=("Arial", 12), fg="gray30")
        self.label_record.pack(pady=(12, 0))
        tk.Button(self.accueil, text="Jouer", font=("Arial", 14), command=self.demarrer).pack(pady=12)

    def _construire_jeu(self):
        self.label_infos = tk.Label(self.ecran_jeu, text="", font=("Arial", 14))
        self.label_infos.pack(pady=5)
        self.canvas = tk.Canvas(self.ecran_jeu, width=options.LARGEUR,
                                height=options.HAUTEUR, bg="white")
        self.canvas.pack()
        self.canvas.bind("<Button-1>", self.clic)

    def _construire_fin(self):
        self.label_fin = tk.Label(self.ecran_fin, text="", font=("Arial", 18), justify="center")
        self.label_fin.pack(pady=20)
        tk.Button(self.ecran_fin, text="Rejouer", command=self.demarrer).pack(pady=5)
        tk.Button(self.ecran_fin, text="Menu", command=self.retour_menu).pack(pady=5)

    def afficher(self, ecran):
        for page in (self.accueil, self.ecran_jeu, self.ecran_fin):
            page.pack_forget()
        ecran.pack(padx=20, pady=20)

    def maj_record(self, *_):
        record = scores.meilleur(self.niveau.get(), self.duree.get())
        self.label_record.config(
            text=f"Meilleur score ({self.niveau.get()}, {self.duree.get()} s) : {record}"
        )

    def maj_infos(self):
        record = scores.meilleur(self.niveau.get(), self.duree_partie)
        self.label_infos.config(
            text=f"Score : {self.score}     Record : {record}     Temps : {self.temps_restant} s"
        )

    def demarrer(self):
        if self.identifiant_timer is not None:
            self.fenetre.after_cancel(self.identifiant_timer)
            self.identifiant_timer = None
        self.score = 0
        self.taille = options.TAILLES[self.niveau.get()]
        self.duree_partie = self.duree.get()
        self.temps_restant = self.duree_partie
        self.partie_active = True
        self.canvas.config(bg=options.FONDS[self.fond.get()])
        self.canvas.delete("all")
        dessiner = self.canvas.create_oval if self.forme.get() == "Rond" else self.canvas.create_rectangle
        self.cible = dessiner(0, 0, self.taille, self.taille,
                              fill=options.COULEURS[self.couleur.get()], outline="")
        self.deplacer()
        self.maj_infos()
        self.afficher(self.ecran_jeu)
        self.identifiant_timer = self.fenetre.after(1000, self.decompte)

    def deplacer(self):
        x, y = mecanique.position_aleatoire(options.LARGEUR, options.HAUTEUR, self.taille)
        self.canvas.coords(self.cible, x, y, x + self.taille, y + self.taille)

    def clic(self, evenement):
        if self.partie_active and mecanique.cible_touchee(
            self.canvas, self.cible, evenement.x, evenement.y
        ):
            self.score += 1
            self.maj_infos()
            self.deplacer()

    def decompte(self):
        if not self.partie_active:
            return
        self.temps_restant -= 1
        self.maj_infos()
        if self.temps_restant <= 0:
            self.terminer()
        else:
            self.identifiant_timer = self.fenetre.after(1000, self.decompte)

    def terminer(self):
        self.partie_active = False
        self.identifiant_timer = None
        try:
            nouveau_record = scores.enregistrer(
                self.niveau.get(), self.duree_partie, self.score
            )
            record = scores.meilleur(self.niveau.get(), self.duree_partie)
            texte = f"Temps écoulé !\n\nScore : {self.score}"
            texte += "\n\nNOUVEAU RECORD !" if nouveau_record else f"\nRecord : {record}"
        except OSError as erreur:
            texte = f"Temps écoulé !\n\nScore : {self.score}\n\nErreur de sauvegarde : {erreur}"
        self.label_fin.config(text=texte)
        self.afficher(self.ecran_fin)

    def retour_menu(self):
        self.maj_record()
        self.afficher(self.accueil)

