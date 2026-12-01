"""Protocole de mesure : lance les expériences et écrit resultats/*.csv.
Commande (depuis la racine du dépôt) : python -m src.experiences
"""
import csv
import random
from pathlib import Path

from src.solveur import charger_instance, tentative

GRAINES = (101, 202, 303)
TENTATIVES = 300
RACINE = Path(__file__).resolve().parent.parent

# Un réglage = un nom, un type de score (None = uniforme) et une température T.
UNIFORME = {"nom": "uniforme", "qualite": None, "T": ""}

EXPERIENCES = {
    "cours_3": [UNIFORME],
    "impossible_3": [UNIFORME],
}


def mesurer(nom_instance, reglages):
    inst = charger_instance(RACINE / "instances" / f"{nom_instance}.json")
    objets, K, V = inst["objets"], inst["capacite"], inst["cible"]
    lignes = []
    for r in reglages:
        scores = None  # les autres types de scores seront ajoutés plus tard
        T = r["T"] if r["T"] != "" else 0
        for graine in GRAINES:
            rng = random.Random(graine)
            succes = sum(
                tentative(objets, K, V, scores, T, rng) is not None
                for _ in range(TENTATIVES)
            )
            lignes.append([nom_instance, r["nom"], r["T"], graine, TENTATIVES, succes])
    return lignes


def main():
    (RACINE / "resultats").mkdir(exist_ok=True)
    for nom, reglages in EXPERIENCES.items():
        lignes = mesurer(nom, reglages)
        chemin = RACINE / "resultats" / f"{nom}.csv"
        with open(chemin, "w", newline="", encoding="utf-8") as f:
            w = csv.writer(f)
            w.writerow(["instance", "reglage", "T", "graine", "tentatives", "succes"])
            w.writerows(lignes)
        print(nom, "->", len(lignes), "lignes")


if __name__ == "__main__":
    main()