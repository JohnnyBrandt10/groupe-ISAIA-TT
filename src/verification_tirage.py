"""Vérification du tirage pondéré sur une liste fixe (question 6).

    python src/verification_tirage.py [--tirages N] [--graine S] [--T 0.10]

Compare, pour le premier tirage de cours_3 (densités brutes), les fréquences
observées de ``choisir`` aux probabilités théoriques de la question 5.
Code de sortie 0 si chaque écart reste dans 4 écarts-types, 1 sinon.
"""
from __future__ import annotations

import argparse
import json
import math
import os
import random
import sys
from collections import Counter
from pathlib import Path

from qualites import qualites
from tirage import choisir, probabilites

INSTANCE = Path(__file__).resolve().parent.parent / "instances" / "cours_3.json"
SIGMAS = 4.0


class Style:
    """Couleurs ANSI, désactivées hors terminal ou si NO_COLOR est défini."""

    def __init__(self, actif: bool):
        self.actif = actif

    def __call__(self, code: str, texte: str) -> str:
        return f"\033[{code}m{texte}\033[0m" if self.actif else texte


def barre(x: float, largeur: int = 28) -> str:
    n = round(x * largeur)
    return "█" * n + "░" * (largeur - n)


def verifier(tirages: int, graine: int, T: float, style: Style) -> bool:
    d = json.loads(INSTANCE.read_text(encoding="utf-8"))
    noms = d.get("noms", [str(i) for i in range(len(d["objets"]))])
    dens = qualites(d["objets"], "densite")
    candidats = list(range(len(dens)))
    theorie = probabilites(candidats, dens, T)

    rng = random.Random(graine)
    obs = Counter(choisir(candidats, dens, T, rng) for _ in range(tirages))

    print(style("1", f"\nTirage pondéré — {d['nom']}, densités brutes, T = {T}"))
    detail = f"{tirages:,} tirages · graine {graine} · tolérance ±{SIGMAS:g} σ\n"
    print(style("2", detail.replace(",", " ")))
    entete = f"  {'objet':<6}{'densité':>9}{'théorie':>10}{'observé':>10}{'écart':>9}"
    print(entete + "   répartition")
    ok = True
    for j in candidats:
        p, f = theorie[j], obs[j] / tirages
        sigma = math.sqrt(p * (1 - p) / tirages)
        dans = abs(f - p) <= SIGMAS * sigma
        ok &= dans
        marque = style("32", "✓") if dans else style("31", "✗")
        print(f"  {noms[j]:<6}{dens[j]:>9.4f}{p:>10.4f}{f:>10.4f}{f - p:>+9.4f}   "
              f"{style('36', barre(f))} {marque}")
    print(f"\n  Σ P = {sum(theorie):.12f}")
    verdict = style("1;32", "CONFORME") if ok else style("1;31", "NON CONFORME")
    print(f"  Verdict : {verdict}\n")
    return ok


def main(argv=None) -> int:
    p = argparse.ArgumentParser(prog="verification_tirage", description=__doc__.split("\n")[0])
    p.add_argument("--tirages", type=int, default=1_000_000)
    p.add_argument("--graine", type=int, default=2026)
    p.add_argument("--T", type=float, default=0.10, help="température (défaut 0,10)")
    a = p.parse_args(argv)
    couleur = sys.stdout.isatty() and "NO_COLOR" not in os.environ
    return 0 if verifier(a.tirages, a.graine, a.T, Style(couleur)) else 1


if __name__ == "__main__":
    raise SystemExit(main())
