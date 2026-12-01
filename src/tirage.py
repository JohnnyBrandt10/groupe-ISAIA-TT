"""Tirage d'un objet parmi les candidats : uniforme, glouton ou softmax.

``choisir`` consomme **un seul** tirage ``u`` du générateur par choix, ce qui
garde les expériences reproductibles à graine égale, quelle que soit la règle.
"""
from __future__ import annotations

import math
from typing import Protocol, Sequence


class Generateur(Protocol):
    def random(self) -> float: ...


def probabilites(candidats: Sequence[int],
                 scores: Sequence[float] | None = None,
                 T: float = 0.0) -> list[float]:
    """Distribution de tirage sur ``candidats`` (dans le même ordre).

    * ``scores is None``  : loi uniforme ;
    * ``T == 0``          : glouton, uniforme parmi les scores maximaux ;
    * ``T > 0``           : softmax  P_i = exp((q_i - m) / T) / Σ_j exp((q_j - m) / T),
                            avec m = max des scores des candidats. Retrancher m
                            évite tout débordement de l'exponentielle.
    """
    if not candidats:
        raise ValueError("aucun candidat : rien à tirer")
    if T < 0:
        raise ValueError("la température doit être positive ou nulle")
    k = len(candidats)
    if scores is None:
        return [1.0 / k] * k

    q = [scores[j] for j in candidats]
    m = max(q)
    if T == 0:
        maximaux = [math.isclose(x, m, rel_tol=1e-12, abs_tol=1e-12) for x in q]
        n_max = sum(maximaux)
        return [1.0 / n_max if est_max else 0.0 for est_max in maximaux]

    a = [math.exp((x - m) / T) for x in q]
    somme = sum(a)
    return [x / somme for x in a]


def choisir(candidats: Sequence[int],
            scores: Sequence[float] | None,
            T: float,
            rng: Generateur) -> int:
    """Tire un indice parmi ``candidats`` avec UN SEUL tirage ``rng.random()``.

    Même signature que ``solveur.choisir`` :

    * ``scores is None`` : tirage uniforme ;
    * ``T == 0``         : glouton (uniforme parmi les scores maximaux) ;
    * ``T > 0``          : softmax.

    On tire u dans [0, 1[ puis on parcourt les probabilités cumulées : on
    renvoie le premier candidat dont le cumul dépasse **strictement** u. Si les
    arrondis empêchent tout dépassement, on renvoie le dernier candidat.
    """
    p = probabilites(candidats, scores, T)
    u = rng.random()
    if scores is None:                       # uniforme : même formule que la Partie 1
        return candidats[min(int(u * len(candidats)), len(candidats) - 1)]
    cumul = 0.0
    for j, pj in zip(candidats, p):
        cumul += pj
        if cumul > u:
            return j
    return candidats[-1]
