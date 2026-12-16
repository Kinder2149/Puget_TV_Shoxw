import os, sys, unittest, tempfile, shutil
sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import moteur, conducteur, contenu, serveur
from aide import serveur_de_test, api


def cond():
    return conducteur.construire(contenu.charger(serveur.DOSSIER_EXEMPLE))


class TestScores(unittest.TestCase):
    def setUp(self):
        self.c = cond()
        self.e = moteur.etat_initial()

    def aller(self, id_):
        i = [x["id"] for x in self.c].index(id_)
        self.e = moteur.appliquer(self.e, {"type": "aller", "etape": i}, self.c)

    def test_points_cumules_par_univers(self):
        self.aller("1.1-1")
        self.e = moteur.appliquer(self.e, {"type": "points", "equipe": "rouge", "delta": 2}, self.c)
        self.e = moteur.appliquer(self.e, {"type": "points", "equipe": "turquoise", "delta": 1}, self.c)
        self.aller("2.1-1")
        self.e = moteur.appliquer(self.e, {"type": "points", "equipe": "rouge", "delta": 3}, self.c)
        s = moteur.calculer_scores(self.e)
        self.assertEqual(s["total"], {"rouge": 5, "turquoise": 1})
        self.assertEqual(s["par_univers"]["cinema"], {"rouge": 2, "turquoise": 1})
        self.assertEqual(s["par_univers"]["burger"], {"rouge": 3, "turquoise": 0})

    def test_points_negatifs_et_annulation(self):
        self.aller("1.1-1")
        self.e = moteur.appliquer(self.e, {"type": "points", "equipe": "rouge", "delta": 2}, self.c)
        self.e = moteur.appliquer(self.e, {"type": "points", "equipe": "rouge", "delta": -1}, self.c)
        self.assertEqual(moteur.calculer_scores(self.e)["total"]["rouge"], 1)
        self.e = moteur.appliquer(self.e, {"type": "annuler_points"}, self.c)
        self.assertEqual(moteur.calculer_scores(self.e)["total"]["rouge"], 2)

    def test_bonus_plafonne_a_2_par_univers(self):
        self.aller("1.1-1")
        self.e = moteur.appliquer(self.e, {"type": "bonus", "equipe": "rouge", "delta": 2}, self.c)
        with self.assertRaises(ValueError):
            moteur.appliquer(self.e, {"type": "bonus", "equipe": "rouge", "delta": 1}, self.c)
        e2 = moteur.appliquer(self.e, {"type": "bonus", "equipe": "rouge", "delta": -2}, self.c)
        self.assertEqual(moteur.calculer_scores(e2)["total"]["rouge"], 0)
        self.aller("2.1-1")   # nouvel univers : le plafond repart
        self.e = moteur.appliquer(self.e, {"type": "bonus", "equipe": "rouge", "delta": 2}, self.c)

    def test_equipe_inconnue(self):
        with self.assertRaises(ValueError):
            moteur.appliquer(self.e, {"type": "points", "equipe": "vert", "delta": 1}, self.c)


class TestSauvegarde(unittest.TestCase):
    def test_redemarrage_du_serveur_conserve_scores_et_position(self):
        tmp = tempfile.mkdtemp()
        try:
            with serveur_de_test(serveur.DOSSIER_EXEMPLE, tmp) as (url, regie, _):
                api(url, {"type": "aller", "etape": 5})
                api(url, {"type": "points", "equipe": "turquoise", "delta": 4})
            with serveur_de_test(serveur.DOSSIER_EXEMPLE, tmp) as (url, regie, _):
                v = api(url)
                self.assertEqual(v["etat"]["pos"]["etape"], 5)
                self.assertEqual(v["scores"]["total"]["turquoise"], 4)
        finally:
            shutil.rmtree(tmp, True)


if __name__ == "__main__":
    unittest.main()


class TestRaz(unittest.TestCase):
    def test_nouvelle_emission_remet_tout_a_zero(self):
        c = cond()
        e = moteur.appliquer(moteur.etat_initial(), {"type": "aller", "etape": 7}, c)
        e = moteur.appliquer(e, {"type": "points", "equipe": "rouge", "delta": 3}, c)
        e = moteur.appliquer(e, {"type": "raz"}, c)
        self.assertEqual(e, moteur.etat_initial())
