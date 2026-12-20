"""Lecture et sauvegarde des records du jeu."""
import json
from pathlib import Path

FICHIER = Path(__file__).resolve().parent / "scores.json"


def charger():
    try:
        donnees = json.loads(FICHIER.read_text(encoding="utf-8"))
        return donnees if isinstance(donnees, dict) else {}
    except (OSError, json.JSONDecodeError):
        return {}


def cle(difficulte, duree):
    return f"{difficulte} - {duree} s"


def meilleur(difficulte, duree):
    return charger().get(cle(difficulte, duree), 0)


def enregistrer(difficulte, duree, score):
    scores = charger()
    nom = cle(difficulte, duree)
    if score <= scores.get(nom, 0):
        return False
    scores[nom] = score
    FICHIER.write_text(json.dumps(scores, indent=2, ensure_ascii=False) + "\n", encoding="utf-8")
    return True
