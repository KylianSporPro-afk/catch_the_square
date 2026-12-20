"""Fenêtre et écrans du jeu Attrape la cible."""
import tkinter as tk
import formes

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
        self.position_cible = (0, 0)
        self.partie_active = False
        self.identifiant_timer = None

        fenetre.title("Attrape le carré")
        fenetre.resizable(True, True)
        fenetre.minsize(560, 500)
        self.plein_ecran = False
        fenetre.bind("<F11>", self.basculer_plein_ecran)
        fenetre.bind("<Escape>", self.quitter_plein_ecran)
        self.accueil = tk.Frame(fenetre)
        self.ecran_jeu = tk.Frame(fenetre)
        self.ecran_fin = tk.Frame(fenetre)

        self.niveau = tk.StringVar(value="Moyen")
        self.duree = tk.IntVar(value=30)
        self.fond = tk.StringVar(value="Blanc")
        self.couleur = tk.StringVar(value="Rouge")
        self.forme = tk.StringVar(value="Carré")
        self.forme.trace_add("write", self.maj_couleur_active)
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
            if titre == "Couleur":
                self.menu_couleur = tk.OptionMenu(cadre, variable, *choix)
                self.menu_couleur.grid(row=1, column=colonne, padx=5)
            else:
                tk.OptionMenu(cadre, variable, *choix).grid(row=1, column=colonne, padx=5)
        self.maj_couleur_active()
        self.label_record = tk.Label(self.accueil, text="", font=("Arial", 12), fg="gray30")
        self.label_record.pack(pady=(12, 0))
        tk.Button(self.accueil, text="Jouer", font=("Arial", 14), command=self.demarrer).pack(pady=8)
        tk.Button(self.accueil, text="Plein écran (F11)", command=self.basculer_plein_ecran).pack(pady=(0, 8))

    def maj_couleur_active(self, *_):
        """Désactive la couleur personnalisée pour la cible rouge et blanche."""
        if hasattr(self, "menu_couleur"):
            self.menu_couleur.config(
                state="disabled" if self.forme.get() == "Cible" else "normal"
            )
    def _construire_jeu(self):
        self.label_infos = tk.Label(self.ecran_jeu, text="", font=("Arial", 14))
        self.label_infos.pack(pady=5)
        self.canvas = tk.Canvas(self.ecran_jeu, width=options.LARGEUR,
                                height=options.HAUTEUR, bg="white")
        self.canvas.pack(fill="both", expand=True)
        self.canvas.bind("<Button-1>", self.clic)
        self.canvas.bind("<Configure>", self.redimensionner)

    def _construire_fin(self):
        self.label_fin = tk.Label(self.ecran_fin, text="", font=("Arial", 18), justify="center")
        self.label_fin.pack(pady=20)
        tk.Button(self.ecran_fin, text="Rejouer", command=self.demarrer).pack(pady=5)
        tk.Button(self.ecran_fin, text="Menu", command=self.retour_menu).pack(pady=5)

    def afficher(self, ecran):
        for page in (self.accueil, self.ecran_jeu, self.ecran_fin):
            page.pack_forget()
        ecran.pack(padx=20, pady=20, fill="both" if ecran is self.ecran_jeu else "none",
                   expand=(ecran is self.ecran_jeu))

    def basculer_plein_ecran(self, _evenement=None):
        """Active ou quitte le plein écran; F11 fait la même action."""
        self.plein_ecran = not self.plein_ecran
        self.fenetre.attributes("-fullscreen", self.plein_ecran)
        return "break"

    def quitter_plein_ecran(self, _evenement=None):
        """Quitte le plein écran avec Échap."""
        if self.plein_ecran:
            self.plein_ecran = False
            self.fenetre.attributes("-fullscreen", False)
        return "break"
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
        self.cible = None
        self.canvas.delete("all")
        self.afficher(self.ecran_jeu)
        self.fenetre.update_idletasks()
        largeur, hauteur = self.dimensions_canvas()
        x, y = mecanique.position_aleatoire(largeur, hauteur, self.taille)
        self.position_cible = (x, y)
        nom_forme = self.forme.get()
        couleur = options.COULEURS[self.couleur.get()]
        if nom_forme == "Cible":
            self.cible = formes.cible(self.canvas, x, y, self.taille)
        elif nom_forme == "Étoile":
            self.cible = formes.etoile(self.canvas, x, y, self.taille, couleur)
        elif nom_forme == "Triangle":
            self.cible = formes.triangle(self.canvas, x, y, self.taille, couleur)
        elif nom_forme == "Losange":
            self.cible = formes.losange(self.canvas, x, y, self.taille, couleur)
        elif nom_forme == "Cœur":
            self.cible = formes.coeur(self.canvas, x, y, self.taille, couleur)
        elif nom_forme == "Rond":
            self.cible = self.canvas.create_oval(
                x, y, x + self.taille, y + self.taille, fill=couleur, outline=""
            )
        else:
            self.cible = self.canvas.create_rectangle(
                x, y, x + self.taille, y + self.taille, fill=couleur, outline=""
            )
        self.maj_infos()
        self.identifiant_timer = self.fenetre.after(1000, self.decompte)

    def dimensions_canvas(self):
        """Renvoie les dimensions réellement disponibles pour dessiner."""
        return max(1, self.canvas.winfo_width()), max(1, self.canvas.winfo_height())

    def placer_cible(self, x, y):
        """Place tous les éléments d’une cible au même endroit."""
        if isinstance(self.cible, list):
            ancien_x, ancien_y = self.position_cible
            dx, dy = x - ancien_x, y - ancien_y
            for identifiant in self.cible:
                self.canvas.move(identifiant, dx, dy)
        else:
            self.canvas.coords(self.cible, x, y, x + self.taille, y + self.taille)
        self.position_cible = (x, y)

    def redimensionner(self, evenement):
        """Garde la cible visible quand la fenêtre change de taille."""
        if not self.partie_active or self.cible is None:
            return
        x, y = self.position_cible
        x = min(x, max(0, evenement.width - self.taille))
        y = min(y, max(0, evenement.height - self.taille))
        self.placer_cible(x, y)

    def deplacer(self):
        largeur, hauteur = self.dimensions_canvas()
        x, y = mecanique.position_aleatoire(largeur, hauteur, self.taille)
        self.placer_cible(x, y)
    def clic(self, evenement):
        if isinstance(self.cible, list):
            touchee = any(
                mecanique.cible_touchee(self.canvas, identifiant, evenement.x, evenement.y)
                for identifiant in self.cible
            )
        else:
            touchee = mecanique.cible_touchee(
                self.canvas, self.cible, evenement.x, evenement.y
            )
        if self.partie_active and touchee:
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





