"""Qualité des objets : ce que le tirage cherche à favoriser.

Deux critères (énoncé, partie 2) :
  * ``valeur``  : q_i = v_i
  * ``densite`` : q_i = v_i / w_i

Les scores sont ensuite ramenés dans [0, 1] par normalisation min-max, une
seule fois par instance, pour que la température T ait la même signification
d'une instance à l'autre.
"""
from __future__ import annotations

from typing import Sequence

CRITERES = ("valeur", "densite")


def qualites(objets: Sequence[Sequence[float]], critere: str) -> list[float]:
    """Retourne la qualité q_i de chaque objet ``[poids, valeur]``.

    >>> qualites([[4, 7], [3, 5]], "valeur")
    [7.0, 5.0]
    >>> [round(q, 4) for q in qualites([[4, 7], [3, 5]], "densite")]
    [1.75, 1.6667]
    """
    if critere == "valeur":
        return [float(v) for _, v in objets]
    if critere == "densite":
        if any(w <= 0 for w, _ in objets):
            raise ValueError("la densité exige des poids strictement positifs")
        return [v / w for w, v in objets]
    raise ValueError(f"critère inconnu : {critere!r} (attendu : {', '.join(CRITERES)})")


def normaliser_minmax(scores: Sequence[float]) -> list[float]:
    """Normalisation min-max : q'_i = (q_i - min) / (max - min).

    Si tous les scores sont égaux (max == min) la division serait nulle :
    chaque objet reçoit alors la même valeur, 1.

    >>> normaliser_minmax([1.0, 2.0, 3.0])
    [0.0, 0.5, 1.0]
    >>> normaliser_minmax([2.0, 2.0])
    [1.0, 1.0]
    """
    if not scores:
        return []
    lo, hi = min(scores), max(scores)
    if hi == lo:
        return [1.0] * len(scores)
    return [(q - lo) / (hi - lo) for q in scores]
