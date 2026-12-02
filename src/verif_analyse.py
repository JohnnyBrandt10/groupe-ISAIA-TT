"""Vérification numérique des analyses à la main (analyses.md).

Indépendant du code des autres membres : calcule les probabilités EXACTES
de succès d'une tentative, par énumération de tous les tirages possibles.
Usage : python verif_analyses.py
"""
import math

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


def main():
    print("== Q1 : cours_3 (K=6, V=10) ==")
    for nom, S in [("{A,B}", (0, 1)), ("{A}", (0,)), ("{B,C}", (1, 2))]:
        w = sum(COURS_3[i][0] for i in S)
        v = sum(COURS_3[i][1] for i in S)
        print(f"  {nom}: poids={w} valeur={v} valide={w <= 6 and v >= 10}")
    print(f"  P(succes uniforme) = {p_succes(COURS_3, 6, 10, None, None):.4f}  (attendu 2/3)")

    print("\n== Q5 : softmax T=0,10, densités brutes ==")
    q = densite(COURS_3)
    p = distribution([0, 1, 2], q, 0.10)
    print("  P(A,B,C) =", [round(x, 4) for x in p], " somme =", round(sum(p), 6))
    cumul, u = 0.0, 0.60
    for nom, x in zip("ABC", p):
        cumul += x
        if cumul > u:
            print(f"  u={u} -> {nom} (cumul {cumul:.4f})")
            break

    print("\n== impossible_3 (V=11) ==")
    print(f"  P(succes uniforme) = {p_succes(COURS_3, 6, 11, None, None):.4f}")

    print("\n== qualite_6 (K=10, V=25) ==")
    for nom, q, T in [("uniforme", None, None),
                      ("glouton valeur", valeur(QUALITE_6), 0),
                      ("glouton densité", densite(QUALITE_6), 0)]:
        print(f"  {nom:16s}: {p_succes(QUALITE_6, 10, 25, q, T):.4f}")

    print("\n== compromis_10 (K=6, V=10), densités normalisées ==")
    print(f"  {'uniforme':16s}: {p_succes(COMPROMIS_10, 6, 10, None, None):.4f}  (attendu 1/40)")
    qn = minmax(densite(COMPROMIS_10))
    print(f"  {'glouton densité':16s}: {p_succes(COMPROMIS_10, 6, 10, qn, 0):.4f}")
    for T in (0.05, 0.10, 0.15, 0.20, 0.30, 0.70, 2):
        print(f"  T={T:<4}          : {p_succes(COMPROMIS_10, 6, 10, qn, T):.4f}")


if __name__ == "__main__":
    main()