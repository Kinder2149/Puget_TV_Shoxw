import os, sys, unittest
sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
import moteur, conducteur


class TestNavigation(unittest.TestCase):
    def setUp(self):
        self.c = conducteur.conducteur_de_base()

    def test_suivant_precedent(self):
        e = moteur.etat_initial()
        e = moteur.appliquer(e, {"type": "suivant"}, self.c)
        self.assertEqual(e["pos"]["etape"], 1)
        e = moteur.appliquer(e, {"type": "precedent"}, self.c)
        self.assertEqual(e["pos"]["etape"], 0)

    def test_bornes(self):
        e = moteur.etat_initial()
        e = moteur.appliquer(e, {"type": "precedent"}, self.c)
        self.assertEqual(e["pos"], {"etape": 0, "phase": 0})
        for _ in range(20):
            e = moteur.appliquer(e, {"type": "suivant"}, self.c)
        self.assertEqual(e["pos"]["etape"], len(self.c) - 1)

    def test_etat_non_modifie(self):
        e = moteur.etat_initial()
        moteur.appliquer(e, {"type": "suivant"}, self.c)
        self.assertEqual(e["pos"]["etape"], 0)

    def test_action_inconnue(self):
        with self.assertRaises(ValueError):
            moteur.appliquer(moteur.etat_initial(), {"type": "zzz"}, self.c)


if __name__ == "__main__":
    unittest.main()
