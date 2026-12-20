# Attrape la cible

Petit jeu réalisé avec Python et Tkinter. Le joueur clique sur la cible avant la fin du compte à rebours. La cible change de position après chaque clic réussi.

## Lancer le jeu

Ouvre le dossier du projet dans VS Code, puis exécute `catch_the_square.py`. Tous les fichiers `.py` et `scores.json` doivent rester dans le même dossier. Le jeu utilise uniquement des modules fournis avec Python, dont Tkinter.

## Organisation des fichiers

- `catch_the_square.py` : point de départ. Il crée la fenêtre et lance la boucle Tkinter.

- `interface.py` : classe `Jeu`, écrans, menus, interactions, minuterie et déroulement d’une partie.

- `mecanique.py` : petites opérations de jeu réutilisables, comme choisir une position et vérifier un clic.

- `formes.py` : dessin de l’étoile et de la cible concentrique.

- `personnalisation.py` : dimensions, difficultés, durées, fonds, couleurs et formes proposées.

- `scores.py` : lecture et écriture des records.

- `scores.json` : données des records. Le fichier est rempli automatiquement après une partie qui établit un record.

## `catch_the_square.py`

Ce fichier démarre le programme. L’instruction `if __name__ == "__main__":` vérifie que le fichier est lancé directement. `fenetre = tk.Tk()` crée la fenêtre principale. `Jeu(fenetre)` construit le jeu, puis `fenetre.mainloop()` démarre la boucle d’événements qui maintient la fenêtre ouverte et traite les clics.

## `personnalisation.py` : réglages

- `LARGEUR`, `HAUTEUR` : largeur et hauteur de la zone de jeu, en pixels.

- `TAILLES` : taille de la cible associée à chaque difficulté. Une cible plus petite est plus difficile à cliquer.
- `DUREES` : durées proposées dans le menu, en secondes.

- `FONDS` : associe le nom affiché dans le menu à une couleur Tkinter.

- `COULEURS` : associe le nom d’une couleur de cible à sa valeur Tkinter.

- `FORMES` : noms des formes disponibles dans le menu.

Pour ajouter une couleur de fond ou une couleur de cible, ajoute une entrée au dictionnaire correspondant. Pour proposer une autre durée, ajoute sa valeur à `DUREES`.

## `mecanique.py` : règles simples

- `position_aleatoire(largeur, hauteur, taille)` choisit et renvoie `(x, y)`, le coin supérieur gauche d’une cible de cette taille, sans la faire sortir de la zone donnée.

- `cible_touchee(canvas, cible, x, y)` demande au canvas quels objets se trouvent sous le clic et renvoie `True` si l’identifiant de cible est parmi eux.

- `record_battu(score, ancien_record)` renvoie `True` si le score est supérieur à l’ancien record. Cette fonction est disponible pour exprimer cette règle; la sauvegarde actuelle compare directement les valeurs dans `scores.enregistrer`.


## `formes.py` : dessins

- `etoile(canvas, x, y, taille, couleur)` calcule les dix sommets alternés d’une étoile à cinq branches, puis la dessine sur le canvas. Elle renvoie l’identifiant de l’objet dessiné.

- `cible(canvas, x, y, taille)` dessine plusieurs cercles rouges et blancs, du plus grand au plus petit, et renvoie la liste de leurs identifiants. Dessiner le plus grand cercle d’abord permet aux cercles centraux de rester visibles.

## `scores.py` : records

- `FICHIER` : chemin de `scores.json`, calculé à partir du dossier où se trouve `scores.py`.

- `charger()` lit et décode le JSON. Si le fichier est absent, invalide ou illisible, la fonction renvoie un dictionnaire vide.

- `cle(difficulte, duree)` fabrique le nom utilisé pour enregistrer un record, par exemple `Moyen - 30 s`.

- `meilleur(difficulte, duree)` renvoie le record correspondant ou `0` s’il n’y en a pas.

- `enregistrer(difficulte, duree, score)` sauvegarde le score uniquement s’il dépasse le record existant. Renvoie `True` si un nouveau record a été sauvegardé, sinon `False`.

Dans `scores.json`, chaque entrée associe une combinaison de difficulté et de durée à un score. Par exemple :

```json
{
  "Moyen - 30 s": 24
}
```

## `interface.py` : fenêtre et partie

### Classe `Jeu`

Une classe regroupe les données et les actions d’une partie. `self` désigne l’objet `Jeu` courant : `self.score` est le score de cet objet, `self.canvas` sa zone de jeu. Python transmet automatiquement `self` lorsqu’une méthode est appelée sur l’objet.

### Variables conservées dans `self`

- `fenetre` : fenêtre Tkinter principale.

- `score` : points marqués pendant la partie.

- `temps_restant` : secondes restantes au compte à rebours.

- `duree_partie` : durée choisie au lancement de la partie.

- `taille` : taille actuelle de la cible, déterminée par la difficulté.

- `cible` : identifiant de l’objet dessiné; une liste d’identifiants pour la cible concentrique.

- `partie_active` : indique si les clics doivent encore compter.

- `identifiant_timer` : identifiant du prochain rappel Tkinter, utile pour l’annuler avant de rejouer.

- `accueil`, `ecran_jeu`, `ecran_fin` : cadres Tkinter des trois écrans.

- `niveau`, `duree`, `fond`, `couleur`, `forme` : variables Tkinter reliées aux choix des menus.

- `label_record` : texte du record affiché dans le menu.

- `label_infos` : score, record et temps affichés pendant la partie.

- `canvas` : zone où la cible est dessinée et où les clics sont détectés.

- `label_fin` : texte récapitulatif à la fin de la partie.

- `menu_couleur`, `menu_forme` : menus conservés pour actualiser l’état du choix de couleur.

### Méthodes de `Jeu`

- `__init__(self, fenetre)` initialise les variables, crée les trois écrans, construit les menus et affiche l’accueil.

- `_construire_accueil(self)` crée le titre, les boutons de difficulté, le champ de durée et les menus d’apparence, le record et le bouton Jouer.

- `maj_couleur_active(self, *_)` désactive le menu de couleur pour la cible rouge et blanche; le réactive pour les autres formes. `*_` reçoit et ignore les arguments optionnels envoyés par Tkinter.

- `_construire_jeu(self)` crée les informations de partie et le canvas, puis associe les clics à `clic`.

- `_construire_fin(self)` crée le texte de fin et les boutons Rejouer et Menu.

- `afficher(self, ecran)` masque les trois écrans puis affiche celui passé en argument.

- `maj_record(self, *_)` lit le meilleur score correspondant aux choix actuels et met à jour son affichage dans le menu.

- `maj_infos(self)` met à jour le score, le record et le temps affichés pendant la partie.

- `demarrer(self)` annule un ancien compte à rebours s’il existe, remet les données à zéro, choisit la taille, dessine la forme sélectionnée et démarre la minuterie.

- `deplacer(self)` choisit une nouvelle position. Pour la cible, composée de plusieurs cercles, déplace chaque cercle du même décalage; pour les autres formes, replace l’objet entier.

- `clic(self, evenement)` ignore les clics hors cible ou après la fin. Pour un clic réussi, ajoute un point, rafraîchit l’affichage et déplace la cible. `evenement` contient notamment les coordonnées du clic `x` et `y`.

- `decompte(self)` retire une seconde, rafraîchit l’écran, puis programme son prochain rappel ou termine la partie si le temps est écoulé.

- `terminer(self)` arrête la partie, tente d’enregistrer le score et affiche le résultat ou un message d’erreur de sauvegarde.

- `retour_menu(self)` rafraîchit le record et revient à l’écran d’accueil.

## Ajouter une forme

1. Ajouter son nom à `FORMES` dans `personnalisation.py`.

2. Si le dessin a besoin de plusieurs objets ou de calculs, ajouter une fonction dans `formes.py`.

3. Dans `Jeu.demarrer` (`interface.py`), ajouter une branche qui dessine la forme.

4. Vérifier si `deplacer` doit déplacer un identifiant unique ou plusieurs objets, comme pour la cible concentrique.

5. Vérifier `clic` : pour une forme dessinée avec plusieurs objets, il faut reconnaître le clic sur chacun de ses identifiants.


## À propos des noms commençant par `_`

Dans `interface.py`, `_construire_accueil`, `_construire_jeu` et `_construire_fin` sont des méthodes internes à la classe. Le `_` au début signale qu’elles servent à organiser la classe et ne sont pas prévues comme commandes principales à appeler depuis le reste du programme.


## Formes de cible

Le menu propose Carré, Rond, Triangle, Losange, Étoile, Cœur et Cible. Les formes géométriques et le cœur utilisent la couleur choisie. La cible concentrique utilise son propre motif rouge et blanc; le menu Couleur se désactive automatiquement tant qu’elle est sélectionnée.

Les dessins Triangle, Losange et Cœur sont définis dans `formes.py`. Pour ajouter une autre forme, ajoute son nom à `FORMES` dans `personnalisation.py`, crée si besoin une fonction de dessin dans `formes.py`, puis ajoute son cas dans `Jeu.demarrer` de `interface.py`.

## Taille de la fenêtre

La fenêtre peut être redimensionnée normalement. Le bouton « Plein écran (F11) » ou la touche F11 active et quitte le plein écran; Échap le quitte également. La zone de jeu s’agrandit avec la fenêtre et les positions aléatoires utilisent ses dimensions actuelles. Si la fenêtre est réduite pendant une partie, la cible est replacée au besoin pour rester visible.
