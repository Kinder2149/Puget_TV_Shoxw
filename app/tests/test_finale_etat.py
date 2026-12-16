"""N1 étape 9 : la finale dans l'état de l'émission (saisie, validation, cumul, points ajoutés au classement)."""
import os, sys, unittest
sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
import moteur, conducteur, contenu, serveur

C = conducteur.construire(contenu.charger(serveur.DOSSIER_EXEMPLE))
IDS = [x["id"] for x in C]
ap = lambda e, a, now=0: moteur.appliquer(e, a, C, now)


def saisir(e, *v):
    for d, x in zip(("rouge1", "rouge2", "turquoise1", "turquoise2"), v):
        e = ap(e, {"type": "finale_choix", "demi": d, "valeur": x})
    return e


def manche(e, *v):
    return ap(saisir(e, *v), {"type": "finale_valider"})


class TestFinaleEtat(unittest.TestCase):
    def setUp(self):
        self.e = ap(moteur.etat_initial(), {"type": "aller", "etape": IDS.index("finale-jeu")})

    def test_valider_exige_les_4_choix(self):
        e = ap(self.e, {"type": "finale_choix", "demi": "rouge1", "valeur": "X"})
        with self.assertRaises(ValueError):
            ap(e, {"type": "finale_valider"})

    def test_manche_validee_puis_cumul(self):
        e = manche(self.e, "X", "X", "X", "Y")
        v = moteur.finale_vue(e)
        self.assertEqual(v["cumul"], {"rouge1": -3000, "rouge2": -3000, "turquoise1": -3000, "turquoise2": 1000})
        self.assertEqual(v["totaux"], {"rouge": -6000, "turquoise": -2000})
        self.assertEqual(v["prochaine"], 2)
        self.assertEqual(e["finale"]["choix"], {})

    def test_multiplicateur_annonce_aux_manches_5_8_10(self):
        e = self.e
        annonces = []
        for _ in range(10):
            annonces.append(moteur.finale_vue(e)["mult"])
            e = manche(e, "Y", "Y", "Y", "Y")
        self.assertEqual(annonces, [1, 1, 1, 1, 3, 1, 1, 5, 1, 10])
        self.assertTrue(moteur.finale_vue(e)["terminee"])
        with self.assertRaises(ValueError):
            manche(e, "Y", "Y", "Y", "Y")

    def test_annuler_la_derniere_manche(self):
        e = manche(self.e, "X", "X", "X", "Y")
        e = ap(e, {"type": "finale_annuler"})
        self.assertEqual(moteur.finale_vue(e)["prochaine"], 1)
        self.assertEqual(e["finale"]["choix"]["turquoise2"], "Y")        # on retrouve la saisie pour la corriger

    def test_points_ajoutes_au_classement_1_pour_1000(self):
        e = self.e
        for _ in range(10):
            e = manche(e, "Y", "Y", "Y", "Y")      # +25 000 par demi-équipe => 50 000 € par équipe mère
        e = ap(e, {"type": "points", "equipe": "rouge", "delta": 100})       # points de manches
        e = ap(e, {"type": "finale_appliquer"})
        s = moteur.calculer_scores(e)
        self.assertEqual([j["delta"] for j in e["journal"] if j["kind"] == "finale"], [50, 50])
        self.assertEqual(s["total"], {"rouge": 150, "turquoise": 50})

    def test_appliquer_deux_fois_ne_double_pas(self):
        e = manche(self.e, "Y", "Y", "Y", "Y")      # +1000 chacun => +2 points par équipe
        e = ap(ap(e, {"type": "finale_appliquer"}), {"type": "finale_appliquer"})
        self.assertEqual(moteur.calculer_scores(e)["total"], {"rouge": 2, "turquoise": 2})

    def test_perte_en_points_negatifs(self):
        e = manche(self.e, "X", "X", "X", "Y")       # rouge -6000, turquoise -2000
        e = ap(e, {"type": "finale_appliquer"})
        self.assertEqual(moteur.calculer_scores(e)["total"], {"rouge": -6, "turquoise": -2})

    def test_modifier_la_finale_apres_application_retire_les_points(self):
        e = ap(manche(self.e, "Y", "Y", "Y", "Y"), {"type": "finale_appliquer"})
        e = manche(e, "Y", "Y", "Y", "Y")
        self.assertEqual(moteur.calculer_scores(e)["total"], {"rouge": 0, "turquoise": 0})
        self.assertFalse(e["finale"]["appliquee"])

    def test_conducteur_a_les_ecrans_de_finale(self):
        self.assertEqual(IDS[-4:], ["finale-intro", "finale-jeu", "finale-fin", "cloture"])


if __name__ == "__main__":
    unittest.main()
