import os
import sys

sys.path.insert(0, os.path.join(os.path.dirname(__file__), "..", "src"))

import math
import random
import unittest
from collections import Counter

from tirage import choisir, probabilites

DENS = [7 / 4, 5 / 3, 5 / 3]          # cours_3 : A, B, C (densités brutes)


class FauxGenerateur:
    """Renvoie des u imposés et compte les tirages consommés."""

    def __init__(self, *valeurs):
        self.valeurs, self.appels = list(valeurs), 0

    def random(self):
        self.appels += 1
        return self.valeurs[(self.appels - 1) % len(self.valeurs)]


class TestProbabilites(unittest.TestCase):
    def test_question_5(self):
        p = probabilites([0, 1, 2], DENS, 0.10)
        self.assertAlmostEqual(sum(p), 1.0, places=12)
        self.assertAlmostEqual(p[0], 0.5350, places=3)
        self.assertAlmostEqual(p[1], 0.2325, places=3)
        self.assertAlmostEqual(p[1], p[2], places=12)

    def test_uniforme(self):
        self.assertEqual(probabilites([4, 7, 9]), [1 / 3] * 3)

    def test_glouton_egalites(self):
        self.assertEqual(probabilites([0, 1, 2], [0, 1, 1], 0.0), [0.0, 0.5, 0.5])

    def test_sous_ensemble_de_candidats(self):
        # seuls les scores des candidats comptent pour le maximum
        p = probabilites([1, 2], [9.0, 1.0, 1.0], 0.0)
        self.assertEqual(p, [0.5, 0.5])

    def test_temperature_extremes_sans_debordement(self):
        p = probabilites([0, 1, 2], DENS, 1e-4)
        self.assertAlmostEqual(sum(p), 1.0)
        self.assertTrue(all(math.isfinite(x) for x in p))
        grand = probabilites([0, 1, 2], DENS, 1e6)
        for x in grand:
            self.assertAlmostEqual(x, 1 / 3, places=4)

    def test_erreurs(self):
        with self.assertRaises(ValueError):
            probabilites([], DENS, 0.1)
        with self.assertRaises(ValueError):
            probabilites([0], DENS, -1.0)


class TestChoisir(unittest.TestCase):
    def test_u_060_donne_B(self):
        self.assertEqual(choisir([0, 1, 2], DENS, 0.10, FauxGenerateur(0.60)), 1)

    def test_bornes_du_cumul_strictes(self):
        p = probabilites([0, 1, 2], DENS, 0.10)
        # u égal au cumul de A : « dépasse strictement » -> on passe à B
        self.assertEqual(choisir([0, 1, 2], DENS, 0.10, FauxGenerateur(p[0])), 1)
        self.assertEqual(choisir([0, 1, 2], DENS, 0.10, FauxGenerateur(0.0)), 0)

    def test_arrondis_dernier_candidat(self):
        self.assertEqual(choisir([0, 1, 2], DENS, 0.10, FauxGenerateur(1.0)), 2)

    def test_un_seul_tirage_par_choix(self):
        for scores, T in ((None, 0.0), (DENS, 0.0), (DENS, 0.1)):
            g = FauxGenerateur(0.3)
            choisir([0, 1, 2], scores, T, g)
            self.assertEqual(g.appels, 1)

    def test_glouton_ne_choisit_que_les_maximaux(self):
        rng = random.Random(1)
        vus = {choisir([0, 1, 2], [0, 1, 1], 0.0, rng) for _ in range(200)}
        self.assertEqual(vus, {1, 2})

    def test_reproductible(self):
        a = [choisir([0, 1, 2], DENS, 0.1, random.Random(5)) for _ in range(5)]
        b = [choisir([0, 1, 2], DENS, 0.1, random.Random(5)) for _ in range(5)]
        self.assertEqual(a, b)

    def test_frequences_contre_probabilites(self):
        """Question 6 : fréquences observées ≈ probabilités de la question 5."""
        n, rng = 200_000, random.Random(2026)
        obs = Counter(choisir([0, 1, 2], DENS, 0.10, rng) for _ in range(n))
        for j, p in enumerate(probabilites([0, 1, 2], DENS, 0.10)):
            sigma = math.sqrt(p * (1 - p) / n)
            self.assertLess(abs(obs[j] / n - p), 4 * sigma)


if __name__ == "__main__":
    unittest.main()
