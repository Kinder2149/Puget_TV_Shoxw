"""N1 étape 6 : estimation (la plus proche), plus ou moins, timeline."""
import os, sys, unittest
sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
import moteur, conducteur, contenu, serveur

C = conducteur.construire(contenu.charger(serveur.DOSSIER_EXEMPLE))
IDS = [x["id"] for x in C]
ap = lambda e, a, now=0: moteur.appliquer(e, a, C, now)
sur = lambda i, ph=0: ap(moteur.etat_initial(), {"type": "aller", "etape": IDS.index(i), "phase": ph})


class TestEstimation(unittest.TestCase):
    def test_la_plus_proche_gagne(self):
        self.assertEqual(moteur.gagnants_estimation(330, {"rouge": 300, "turquoise": 400}), (["rouge"], False))

    def test_exacte(self):
        self.assertEqual(moteur.gagnants_estimation(330, {"rouge": 300, "turquoise": 330}), (["turquoise"], True))

    def test_egalite_les_deux(self):
        self.assertEqual(moteur.gagnants_estimation(100, {"rouge": 90, "turquoise": 110})[0], ["rouge", "turquoise"])

    def test_saisie_puis_points_2(self):
        e = sur("4.1-1")
        e = ap(e, {"type": "estimation_saisir", "equipe": "rouge", "valeur": "300"})
        e = ap(e, {"type": "estimation_saisir", "equipe": "turquoise", "valeur": "400"})
        e = ap(e, {"type": "estimation_attribuer"})
        self.assertEqual(moteur.calculer_scores(e)["total"], {"rouge": 2, "turquoise": 0})

    def test_points_4_si_exacte(self):
        e = sur("4.1-1")
        e = ap(e, {"type": "estimation_saisir", "equipe": "rouge", "valeur": 300})
        e = ap(e, {"type": "estimation_saisir", "equipe": "turquoise", "valeur": 330})
        e = ap(e, {"type": "estimation_attribuer"})
        self.assertEqual(moteur.calculer_scores(e)["total"], {"rouge": 0, "turquoise": 4})

    def test_attribuer_exige_les_deux_reponses(self):
        e = ap(sur("4.1-1"), {"type": "estimation_saisir", "equipe": "rouge", "valeur": 5})
        with self.assertRaises(ValueError):
            ap(e, {"type": "estimation_attribuer"})

    def test_saisie_conservee_apres_navigation(self):
        e = ap(sur("4.1-1"), {"type": "estimation_saisir", "equipe": "rouge", "valeur": 5})
        e = ap(e, {"type": "suivant"})
        self.assertEqual(e["estimations"]["4.1-1"]["rouge"], 5.0)


class TestPlusMoinsTimeline(unittest.TestCase):
    def test_plusmoins_annonce_puis_revele(self):
        e = C[IDS.index("4.1-3")]
        self.assertEqual((e["kind"], e["phases"]), ("plusmoins", 2))
        self.assertIn(e["data"]["reponse"], ("plus", "moins"))
        self.assertEqual(e["data"]["reponse"], "plus" if e["data"]["valeur"] > e["data"]["chiffre"] else "moins")

    def test_timeline_cinq_cartes_revelees_une_a_une(self):
        e = C[IDS.index("4.1-5")]
        self.assertEqual((e["kind"], e["phases"]), ("timeline", 6))
        ann = [int(c["annee"]) for c in e["data"]["cartes"]]
        self.assertEqual(ann, sorted(ann))               # le contenu est dans l'ordre juste
        self.assertEqual(e["duree"], 60)
        et = sur("4.1-5")
        for k in range(1, 6):
            et = ap(et, {"type": "suivant"})
            self.assertEqual(et["pos"]["phase"], k)
        et = ap(et, {"type": "suivant"})
        self.assertEqual(et["pos"]["etape"], IDS.index("4.1-6"))


if __name__ == "__main__":
    unittest.main()
