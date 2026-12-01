"""Intégration : le tirage pondéré branché sur le solveur de la Partie 1."""
import json
import os
import random
import sys
import unittest

RACINE = os.path.join(os.path.dirname(__file__), "..")
sys.path.insert(0, os.path.join(RACINE, "src"))

from qualites import normaliser_minmax, qualites          # noqa: E402
from solveur import charger_instance, solveur_budget, tentative   # noqa: E402


def instance(nom):
    d = charger_instance(os.path.join(RACINE, "instances", f"{nom}.json"))
    return d["objets"], d["capacite"], d["cible"]


def taux(nom, scores, T, graines=(101, 202, 303), n=300):
    objets, K, V = instance(nom)
    total = 0
    for g in graines:
        rng = random.Random(g)
        total += sum(tentative(objets, K, V, scores, T, rng) is not None for _ in range(n))
    return total / (n * len(graines))


class TestIntegration(unittest.TestCase):
    def test_qualite_6_glouton_valeur_echoue_densite_reussit(self):
        objets, K, V = instance("qualite_6")
        self.assertEqual(taux("qualite_6", qualites(objets, "valeur"), 0.0), 0.0)
        self.assertEqual(taux("qualite_6", qualites(objets, "densite"), 0.0), 1.0)

    def test_compromis_10_le_glouton_bloque_le_softmax_aide(self):
        objets, K, V = instance("compromis_10")
        dens = normaliser_minmax(qualites(objets, "densite"))
        uniforme = taux("compromis_10", None, 0.0)
        glouton = taux("compromis_10", dens, 0.0)
        softmax = taux("compromis_10", dens, 0.15)
        self.assertEqual(glouton, 0.0)
        self.assertGreater(softmax, 10 * uniforme)
        self.assertGreater(softmax, 0.4)

    def test_solveur_budget_avec_softmax(self):
        objets, K, V = instance("cours_3")
        dens = qualites(objets, "densite")
        verdict, temoin = solveur_budget(objets, K, V, dens, 0.10, 50, random.Random(101))
        self.assertEqual((verdict, sorted(temoin)), ("OUI", [1, 2]))

    def test_impossible_reste_inconnu(self):
        objets, K, V = instance("impossible_3")
        dens = qualites(objets, "densite")
        self.assertEqual(solveur_budget(objets, K, V, dens, 0.10, 300, random.Random(101)),
                         ("INCONNU", None))


if __name__ == "__main__":
    unittest.main()
