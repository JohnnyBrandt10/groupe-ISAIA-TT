"""Protocole de mesure : lance les expériences et écrit resultats/*.csv.
Commande (depuis la racine du dépôt) : python -m src.experiences
"""
import csv
import random
from pathlib import Path

from src.qualites import qualites, normaliser_minmax
from src.solveur import charger_instance, tentative

GRAINES = (101, 202, 303)
TENTATIVES = 300
RACINE = Path(__file__).resolve().parent.parent


def reglage(nom, qualite, T):
    """qualite : None (uniforme), "valeur", "densite" ou "densite_norm"."""
    return {"nom": nom, "qualite": qualite, "T": T}


UNIFORME = reglage("uniforme", None, "")
GLOUTON_VALEUR = reglage("glouton_valeur", "valeur", 0)
GLOUTON_DENSITE = reglage("glouton_densite", "densite", 0)
SOFTMAX = [reglage(f"softmax_T{t}", "densite_norm", t)
           for t in (0.05, 0.15, 0.30, 0.70, 2)]

EXPERIENCES = {
    "cours_3": [UNIFORME],
    "impossible_3": [UNIFORME],
    "qualite_6": [UNIFORME, GLOUTON_VALEUR, GLOUTON_DENSITE],
    "compromis_10": [UNIFORME, GLOUTON_DENSITE] + SOFTMAX,
}


def calculer_scores(objets, qualite):
    if qualite is None:
        return None
    if qualite == "densite_norm":  # min-max, une fois par instance
        return normaliser_minmax(qualites(objets, "densite"))
    return qualites(objets, qualite)


def mesurer(nom_instance, reglages):
    inst = charger_instance(RACINE / "instances" / f"{nom_instance}.json")
    objets, K, V = inst["objets"], inst["capacite"], inst["cible"]
    lignes = []
    for r in reglages:
        scores = calculer_scores(objets, r["qualite"])
        T = r["T"] if r["T"] != "" else 0
        for graine in GRAINES:
            rng = random.Random(graine)  # un générateur par (réglage, graine)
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