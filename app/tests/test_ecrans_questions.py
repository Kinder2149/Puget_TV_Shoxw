"""N1 étape 5 : phases des écrans de questions et déclenchement du chrono d'image."""
import os, sys, unittest
sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
import moteur, conducteur, contenu, serveur

C = conducteur.construire(contenu.charger(serveur.DOSSIER_CONTENU))
IDS = [x["id"] for x in C]
ETAPE = lambda i: C[IDS.index(i)]


def ap(e, a, now=0):
    return moteur.appliquer(e, a, C, now)


def sur(i, ph=0):
    return ap(moteur.etat_initial(), {"type": "aller", "etape": IDS.index(i), "phase": ph})


class TestPhases(unittest.TestCase):
    def test_qcm_deux_phases_question_puis_reponse(self):
        self.assertEqual(ETAPE("1.1-1")["phases"], 2)
        e = sur("1.1-1")
        e = ap(e, {"type": "suivant"})
        self.assertEqual(e["pos"], {"etape": IDS.index("1.1-1"), "phase": 1})
        e = ap(e, {"type": "suivant"})
        self.assertEqual(e["pos"]["etape"], IDS.index("1.1-2"))

    def test_qcm_a_quatre_reponses_dont_une_bonne(self):
        for n in (1, 2):
            d = ETAPE("1.1-%d" % n)["data"]
            self.assertEqual(len(d["reponses"]), 4)
            self.assertIn(d["bonne"], range(4))

    def test_equipes_en_alternance(self):
        self.assertEqual([ETAPE("1.1-%d" % n)["data"]["equipe"] for n in (1, 2)], ["rouge", "turquoise"])

    def test_questions_ouvertes_ont_une_reponse(self):
        for i in ("1.2-1", "1.2-2", "1.3-1", "3.1-1"):
            self.assertEqual(ETAPE(i)["phases"], 2)

    def test_cartes_epoque_presentes(self):
        self.assertTrue(ETAPE("1.3-1")["data"]["epoque"])
        self.assertEqual(ETAPE("3.1-3")["data"]["epoque"], "Années 80")
        self.assertEqual(ETAPE("3.1-3")["points"], 4)    # génération opposée : 4 points

    def test_images_phases_pret_image_puis_trois_questions(self):
        e = ETAPE("2.3-1")
        self.assertEqual(e["phases"], 2 + 2 * 3)

    def test_image_affichee_10s_puis_masquee(self):
        e = sur("2.3-1")
        e = ap(e, {"type": "suivant"}, 1000)       # phase 1 : l'image part
        c = e["chronos"]["2.3-1/principal"]
        self.assertEqual(c["depuis"], 1000)
        self.assertEqual(moteur.restant_ms(c, 6000), 5000)
        self.assertEqual(moteur.restant_ms(c, 11000), 0)       # masquée à partir de 10 s
        e = ap(e, {"type": "suivant"}, 3000)       # phase 2 : question 1, chrono arrêté
        self.assertIsNone(e["chronos"]["2.3-1/principal"]["depuis"])
        e = ap(e, {"type": "precedent"}, 20000)     # retour à l'image : elle repart pour 10 s
        c = e["chronos"]["2.3-1/principal"]
        self.assertEqual(moteur.restant_ms(c, 20000), 10000)

    def test_pas_de_chrono_auto_hors_phase_image(self):
        e = sur("2.3-1")
        self.assertNotIn("2.3-1/principal", e.get("chronos", {}))


if __name__ == "__main__":
    unittest.main()
