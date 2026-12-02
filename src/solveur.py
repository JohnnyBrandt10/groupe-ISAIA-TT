"""Solveur de sac à dos 0-1 par tentatives aléatoires (Partie 1)."""
import json
import random

try:                                    # lancé comme `python src/solveur.py` ou depuis les tests
    from tirage import choisir as tirer
except ModuleNotFoundError:             # lancé comme `python -m src.experiences` (depuis la racine)
    from src.tirage import choisir as tirer


def charger_instance(chemin):
    """Lit un fichier JSON d'instance et retourne le dictionnaire."""
    with open(chemin, encoding="utf-8") as f:
        return json.load(f)


def valider(objets, K, V, indices):
    """Retourne True si `indices` (objets pris, x_i = 1) est un témoin :
    indices valides, sans doublon, poids <= K et valeur >= V."""
    n = len(objets)
    if len(set(indices)) != len(indices):
        return False
    if any((not isinstance(i, int)) or i < 0 or i >= n for i in indices):
        return False
    poids = sum(objets[i][0] for i in indices)
    valeur = sum(objets[i][1] for i in indices)
    return poids <= K and valeur >= V


def choisir(candidats, scores, T, rng):
    """Choisit un indice parmi `candidats` avec UN SEUL tirage rng.random().
    scores=None -> uniforme ; T=0 -> glouton ; T>0 -> softmax (voir tirage.py)."""
    return tirer(candidats, scores, T, rng)


def tentative(objets, K, V, scores, T, rng):
    """Une tentative à partir du sac vide.
    Retourne la liste des indices du témoin, ou None si échec."""
    sac = []
    poids = 0
    valeur = 0
    while True:
        if valeur >= V:
            return sac if valider(objets, K, V, sac) else None
        candidats = [j for j in range(len(objets))
                     if j not in sac and poids + objets[j][0] <= K]
        if not candidats:
            return None
        j = choisir(candidats, scores, T, rng)
        sac.append(j)
        poids += objets[j][0]
        valeur += objets[j][1]


def solveur_budget(objets, K, V, scores, T, n_tentatives, rng):
    """Enchaîne les tentatives, s'arrête au premier témoin.
    Retourne ("OUI", temoin) ou ("INCONNU", None)."""
    for _ in range(n_tentatives):
        temoin = tentative(objets, K, V, scores, T, rng)
        if temoin is not None:
            return "OUI", temoin
    return "INCONNU", None


if __name__ == "__main__":
    inst = charger_instance("instances/cours_3.json")
    rng = random.Random(101)
    print(solveur_budget(inst["objets"], inst["capacite"], inst["cible"],
                         None, 0, 300, rng))