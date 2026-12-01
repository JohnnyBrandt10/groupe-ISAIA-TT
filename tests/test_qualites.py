import os
import sys

sys.path.insert(0, os.path.join(os.path.dirname(__file__), "..", "src"))

import unittest

from qualites import normaliser_minmax, qualites


class TestQualites(unittest.TestCase):
    def test_valeur(self):
        self.assertEqual(qualites([[4, 7], [3, 5]], "valeur"), [7.0, 5.0])

    def test_densite(self):
        q = qualites([[4, 7], [3, 5]], "densite")
        self.assertAlmostEqual(q[0], 1.75)
        self.assertAlmostEqual(q[1], 5 / 3)

    def test_qualite_6_premiers_choix(self):
        objets = [[9, 19]] + [[2, 5]] * 5
        v, d = qualites(objets, "valeur"), qualites(objets, "densite")
        self.assertEqual(v.index(max(v)), 0)          # glouton valeur -> (9, 19)
        self.assertNotEqual(d.index(max(d)), 0)       # glouton densité -> un (2, 5)

    def test_erreurs(self):
        with self.assertRaises(ValueError):
            qualites([[1, 1]], "poids")
        with self.assertRaises(ValueError):
            qualites([[0, 5]], "densite")


class TestNormalisation(unittest.TestCase):
    def test_bornes(self):
        self.assertEqual(normaliser_minmax([1.0, 2.0, 3.0]), [0.0, 0.5, 1.0])

    def test_tous_egaux(self):
        self.assertEqual(normaliser_minmax([2.0, 2.0, 2.0]), [1.0, 1.0, 1.0])

    def test_un_seul_et_vide(self):
        self.assertEqual(normaliser_minmax([7.0]), [1.0])
        self.assertEqual(normaliser_minmax([]), [])

    def test_ordre_conserve(self):
        q = [3.0, 1.0, 2.0]
        n = normaliser_minmax(q)
        self.assertEqual(sorted(range(3), key=q.__getitem__), sorted(range(3), key=n.__getitem__))


if __name__ == "__main__":
    unittest.main()
