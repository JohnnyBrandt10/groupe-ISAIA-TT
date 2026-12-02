"""Vérification numérique des analyses à la main (Analyses.md).

Indépendant du code des autres membres : calcule les probabilités EXACTES
de succès d'une tentative, par énumération de tous les tirages possibles,
puis les compare à une simulation (graines 101, 202, 303 ; 300 tentatives
par graine, comme dans le protocole de mesure du groupe).
Usage : python verif_analyses.py
"""
import math
import random

GRAINES = (101, 202, 303)
TENTATIVES = 300

# ---------- instances ----------
COURS_3 = [(4, 7), (3, 5), (3, 5)]          # (poids, valeur)
QUALITE_6 = [(9, 19)] + [(2, 5)] * 5
COMPROMIS_10 = COURS_3 + [(3, 1)] * 7


# ---------- qualités ----------
def valeur(objets):
    return [v for _, v in objets]


def densite(objets):
    return [v / w for w, v in objets]


def minmax(q):
    lo, hi = min(q), max(q)
    return [1.0] * len(q) if hi == lo else [(x - lo) / (hi - lo) for x in q]


# ---------- distribution de choix ----------
def distribution(cands, q, T):
    """Probabilités de choisir chaque candidat (T=0 : glouton ; T=None : uniforme)."""
    if T is None:
        return [1 / len(cands)] * len(cands)
    scores = [q[j] for j in cands]
    m = max(scores)
    if T == 0:
        best = [j for j in cands if math.isclose(q[j], m)]
        return [1 / len(best) if j in best else 0.0 for j in cands]
    a = [math.exp((s - m) / T) for s in scores]
    tot = sum(a)
    return [x / tot for x in a]


# ---------- probabilité exacte de succès ----------
def p_succes(objets, K, V, q, T, pris=(), poids=0, val=0):
    if val >= V:
        return 1.0
    cands = [j for j in range(len(objets))
             if j not in pris and poids + objets[j][0] <= K]
    if not cands:
        return 0.0
    probs = distribution(cands, q, T)
    return sum(p * p_succes(objets, K, V, q, T, pris + (j,),
                            poids + objets[j][0], val + objets[j][1])
               for j, p in zip(cands, probs) if p > 0)


# ---------- simulation (même convention que le groupe) ----------
def simuler(objets, K, V, q, T, graine, n=TENTATIVES):
    """Nombre de succès sur n tentatives, avec rng = Random(graine).

    Un seul tirage u par choix ; on renvoie le premier candidat dont le
    cumul des probabilités dépasse strictement u (sinon le dernier).
    """
    rng = random.Random(graine)
    succes = 0
    for _ in range(n):
        pris, poids, val = [], 0, 0
        while val < V:
            cands = [j for j in range(len(objets))
                     if j not in pris and poids + objets[j][0] <= K]
            if not cands:
                break
            probs = distribution(cands, q, T)
            u, cumul, choix = rng.random(), 0.0, cands[-1]
            for j, p in zip(cands, probs):
                cumul += p
                if cumul > u:
                    choix = j
                    break
            pris.append(choix)
            poids += objets[choix][0]
            val += objets[choix][1]
        succes += val >= V
    return succes


def taux_simule(objets, K, V, q, T):
    total = sum(simuler(objets, K, V, q, T, g) for g in GRAINES)
    return total / (len(GRAINES) * TENTATIVES)


def ligne(nom, objets, K, V, q, T):
    """Affiche taux exact et taux simulé en pourcentage."""
    exact = p_succes(objets, K, V, q, T)
    simule = taux_simule(objets, K, V, q, T)
    print(f"  {nom:16s}: exact {100 * exact:6.2f} %   simulé {100 * simule:6.2f} %")
    return exact


def main():
    print("== Q1 : cours_3 (K=6, V=10) ==")
    for nom, S in [("{A,B}", (0, 1)), ("{A}", (0,)), ("{B,C}", (1, 2))]:
        w = sum(COURS_3[i][0] for i in S)
        v = sum(COURS_3[i][1] for i in S)
        print(f"  {nom}: poids={w} valeur={v} valide={w <= 6 and v >= 10}")
    e = ligne("uniforme", COURS_3, 6, 10, None, None)
    assert abs(e - 2 / 3) < 1e-9

    print("\n== Q5 : softmax T=0,10, densités brutes ==")
    q = densite(COURS_3)
    p = distribution([0, 1, 2], q, 0.10)
    print("  P(A,B,C) =", [round(x, 4) for x in p], " somme =", round(sum(p), 6))
    assert abs(sum(p) - 1) < 1e-9
    cumul, u = 0.0, 0.60
    for nom, x in zip("ABC", p):
        cumul += x
        if cumul > u:
            print(f"  u={u} -> {nom} (cumul {cumul:.4f})")
            assert nom == "B"
            break

    print("\n== impossible_3 (V=11) ==")
    e = ligne("uniforme", COURS_3, 6, 11, None, None)
    assert e == 0.0

    print("\n== qualite_6 (K=10, V=25) ==")
    for nom, q, T in [("uniforme", None, None),
                      ("glouton valeur", valeur(QUALITE_6), 0),
                      ("glouton densité", densite(QUALITE_6), 0)]:
        e = ligne(nom, QUALITE_6, 10, 25, q, T)
        attendu = {"uniforme": 5 / 6, "glouton valeur": 0.0, "glouton densité": 1.0}[nom]
        assert abs(e - attendu) < 1e-9

    print("\n== compromis_10 (K=6, V=10), densités normalisées ==")
    e = ligne("uniforme", COMPROMIS_10, 6, 10, None, None)
    assert abs(e - 1 / 40) < 1e-9
    qn = minmax(densite(COMPROMIS_10))
    ligne("glouton densité", COMPROMIS_10, 6, 10, qn, 0)
    for T in (0.05, 0.15, 0.30, 0.70, 2):
        ligne(f"T={T}", COMPROMIS_10, 6, 10, qn, T)

    print("\nTous les contrôles (assert) sont passés.")


if __name__ == "__main__":
    main()
