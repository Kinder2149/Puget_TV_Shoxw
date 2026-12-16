"""N1 étape 7 : sons, extraits, enchaînement automatique du blind-test."""
import os, sys, unittest
sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
import moteur, conducteur, contenu, serveur

CT = contenu.charger(serveur.DOSSIER_EXEMPLE)
C = conducteur.construire(CT)
IDS = [x["id"] for x in C]
ap = lambda e, a, now=0: moteur.appliquer(e, a, C, now)
sur = lambda i, ph=0: ap(moteur.etat_initial(), {"type": "aller", "etape": IDS.index(i), "phase": ph})


class TestSons(unittest.TestCase):
    def test_jingle_et_bruitages(self):
        e = sur("1.1-1")
        for nom in ("jingle", "bonne", "mauvaise"):
            n0 = e.get("son", {}).get("seq", 0)
            e = ap(e, {"type": "son_jouer", "nom": nom})
            self.assertEqual((e["son"]["nom"], e["son"]["seq"]), (nom, n0 + 1))

    def test_meme_son_rejoue_change_de_seq(self):
        e = ap(sur("1.1-1"), {"type": "son_jouer", "nom": "bonne"})
        s1 = e["son"]["seq"]
        e = ap(e, {"type": "son_jouer", "nom": "bonne"})
        self.assertEqual(e["son"]["seq"], s1 + 1)

    def test_son_inconnu_refuse(self):
        with self.assertRaises(ValueError):
            ap(sur("1.1-1"), {"type": "son_jouer", "nom": "explosion"})

    def test_extraits_5_1_lancer_suivant_arreter(self):
        e = sur("5.1-1")
        ex = C[IDS.index("5.1-1")]["data"]["extraits"]
        e = ap(e, {"type": "extrait_suivant"})
        self.assertEqual((e["son"]["nom"], e["son"]["src"], e["musique"]["5.1-1"]["i"]), ("extrait", ex[0]["src"], 0))
        e = ap(e, {"type": "extrait_suivant"})
        self.assertEqual(e["son"]["src"], ex[1]["src"])
        e = ap(e, {"type": "extrait_reveler"})
        self.assertTrue(e["musique"]["5.1-1"]["revele"])
        e = ap(e, {"type": "extrait_jouer", "i": 0})
        self.assertFalse(e["musique"]["5.1-1"]["revele"])
        e = ap(e, {"type": "son_stop"})
        self.assertEqual(e["son"]["nom"], "stop")

    def test_plus_d_extrait_apres_le_dernier(self):
        e = sur("5.1-1")
        n = len(C[IDS.index("5.1-1")]["data"]["extraits"])
        for _ in range(n):
            e = ap(e, {"type": "extrait_suivant"})
        with self.assertRaises(ValueError):
            ap(e, {"type": "extrait_suivant"})

    def test_quitter_l_ecran_coupe_la_musique(self):
        e = ap(sur("5.1-1"), {"type": "extrait_suivant"})
        e = ap(e, {"type": "suivant"})
        self.assertEqual(e["son"]["nom"], "stop")


class TestBlindTest(unittest.TestCase):
    def test_dix_chansons_dans_le_contenu(self):
        self.assertEqual(len(C[IDS.index("5.3-jeu")]["data"]["chansons"]), 10)

    def test_enchainement_automatique_30s(self):
        d = 1000
        for i in range(10):
            self.assertEqual(moteur.piste_blindtest(d, d + i * 30000 + 12000, 30, 10), (i, 12.0))
        self.assertIsNone(moteur.piste_blindtest(d, d + 300000, 30, 10))   # fini après 10 x 30 s
        self.assertIsNone(moteur.piste_blindtest(None, d, 30, 10))

    def test_lancer_arreter(self):
        e = sur("5.3-jeu", 1)
        e = ap(e, {"type": "blind_lancer"}, 5000)
        self.assertEqual(e["blind"]["5.3-jeu"]["depuis"], 5000)
        e = ap(e, {"type": "blind_arreter"}, 9000)
        self.assertIsNone(e["blind"]["5.3-jeu"]["depuis"])

    def test_correction_titre_par_titre(self):
        c = C[IDS.index("5.3-jeu")]
        self.assertEqual(c["phases"], 2 + 10)       # intro, écoute, puis 10 corrections

    def test_passer_a_la_correction_arrete_la_chaine(self):
        e = ap(sur("5.3-jeu", 1), {"type": "blind_lancer"}, 0)
        e = ap(e, {"type": "suivant"}, 40000)
        self.assertIsNone(e["blind"]["5.3-jeu"]["depuis"])
        self.assertEqual(e["son"]["nom"], "stop")


class TestFichiers(unittest.TestCase):
    def test_tous_les_fichiers_cites_par_le_contenu_existent(self):
        racine = os.path.join(os.path.dirname(serveur.RACINE_APP), "assets")
        for rel in contenu.fichiers_references(CT):
            self.assertTrue(os.path.isfile(os.path.join(racine, rel)), rel)


if __name__ == "__main__":
    unittest.main()
