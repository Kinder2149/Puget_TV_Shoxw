import os, sys, unittest
sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
import moteur, conducteur, contenu, serveur

C = conducteur.construire(contenu.charger(serveur.DOSSIER_CONTENU))
IDS = [x["id"] for x in C]


def sur(id_, e=None):
    e = e or moteur.etat_initial()
    return moteur.appliquer(e, {"type": "aller", "etape": IDS.index(id_)}, C, 0)


def ap(e, a, now=0):
    return moteur.appliquer(e, a, C, now)


def reste(e, id_, nom, now):
    return moteur.restant_ms(e["chronos"][id_ + "/" + nom], now)


class TestChronos(unittest.TestCase):
    def test_duree_par_defaut_et_choix_30_60_90(self):
        e = sur("2.1-1")
        e = ap(e, {"type": "chrono_regler", "duree_s": 90})
        self.assertEqual(reste(e, "2.1-1", "principal", 0), 90000)
        e = ap(e, {"type": "chrono_regler", "duree_s": 30})
        self.assertEqual(reste(e, "2.1-1", "principal", 0), 30000)
        self.assertEqual(sur("2.1-1")["pos"]["etape"], IDS.index("2.1-1"))
        self.assertEqual(C[IDS.index("2.1-1")]["duree"], 30)

    def test_demarrer_arreter_reprendre(self):
        e = sur("2.1-1")
        e = ap(e, {"type": "chrono_demarrer"}, 1000)
        self.assertEqual(reste(e, "2.1-1", "principal", 11000), 20000)   # 10 s écoulées
        e = ap(e, {"type": "chrono_arreter"}, 11000)
        self.assertEqual(reste(e, "2.1-1", "principal", 99999), 20000)   # arrêté : ne bouge plus
        e = ap(e, {"type": "chrono_demarrer"}, 20000)
        self.assertEqual(reste(e, "2.1-1", "principal", 25000), 15000)

    def test_double_demarrage_sans_effet_et_plancher_zero(self):
        e = sur("2.1-1")
        e = ap(e, {"type": "chrono_demarrer"}, 0)
        e = ap(e, {"type": "chrono_demarrer"}, 5000)
        self.assertEqual(reste(e, "2.1-1", "principal", 10000), 20000)
        self.assertEqual(reste(e, "2.1-1", "principal", 100000), 0)

    def test_remise_a_zero(self):
        e = sur("2.1-1")
        e = ap(e, {"type": "chrono_demarrer"}, 0)
        e = ap(e, {"type": "chrono_arreter"}, 7000)
        e = ap(e, {"type": "chrono_raz"}, 7000)
        self.assertEqual(reste(e, "2.1-1", "principal", 7000), 30000)

    def test_quitter_l_ecran_arrete_le_chrono(self):
        e = sur("2.1-1")
        e = ap(e, {"type": "chrono_demarrer"}, 0)
        e = ap(e, {"type": "suivant"}, 4000)
        self.assertIsNone(e["chronos"]["2.1-1/principal"]["depuis"])
        self.assertEqual(reste(e, "2.1-1", "principal", 50000), 26000)

    def test_compteur_plus_moins_sans_negatif(self):
        e = sur("2.1-1")
        for d in (1, 1, 1, -1):
            e = ap(e, {"type": "compteur", "delta": d})
        self.assertEqual(e["compteurs"]["2.1-1"], 2)
        e = ap(ap(ap(e, {"type": "compteur", "delta": -1}), {"type": "compteur", "delta": -1}), {"type": "compteur", "delta": -1})
        self.assertEqual(e["compteurs"]["2.1-1"], 0)


class TestDeuxChronos43(unittest.TestCase):
    def setUp(self):
        self.id = "4.3-jeu"
        self.e = sur(self.id)

    def vals(self, e, now):
        return {eq: reste(e, self.id, eq, now) for eq in ("rouge", "turquoise")}

    def test_seul_celui_de_l_equipe_qui_a_la_main_tourne(self):
        e = ap(self.e, {"type": "q43_main", "equipe": "rouge"}, 0)
        self.assertEqual(self.vals(e, 10000), {"rouge": 50000, "turquoise": 60000})

    def test_la_main_passe_a_chaque_bonne_reponse(self):
        e = ap(self.e, {"type": "q43_main", "equipe": "rouge"}, 0)
        e = ap(e, {"type": "q43_valider"}, 10000)      # rouge a répondu : la main passe à turquoise
        self.assertEqual(e["q43"][self.id]["main"], "turquoise")
        self.assertEqual(self.vals(e, 25000), {"rouge": 50000, "turquoise": 45000})
        e = ap(e, {"type": "q43_valider"}, 25000)      # retour à rouge
        self.assertEqual(e["q43"][self.id]["main"], "rouge")
        self.assertEqual(self.vals(e, 30000), {"rouge": 45000, "turquoise": 45000})

    def test_passer_garde_la_main_et_change_de_question(self):
        e = ap(self.e, {"type": "q43_main", "equipe": "turquoise"}, 0)
        e = ap(e, {"type": "q43_passer"}, 3000)
        self.assertEqual(e["q43"][self.id]["main"], "turquoise")
        self.assertEqual(e["q43"][self.id]["q"], 1)
        self.assertEqual(self.vals(e, 6000), {"rouge": 60000, "turquoise": 54000})

    def test_pause_arrete_les_deux(self):
        e = ap(self.e, {"type": "q43_main", "equipe": "rouge"}, 0)
        e = ap(e, {"type": "q43_pause"}, 8000)
        self.assertEqual(self.vals(e, 90000), {"rouge": 52000, "turquoise": 60000})

    def test_chrono_a_zero_ne_redemarre_pas(self):
        e = ap(self.e, {"type": "q43_main", "equipe": "rouge"}, 0)
        e = ap(e, {"type": "q43_valider"}, 70000)      # rouge a épuisé son temps
        self.assertEqual(self.vals(e, 70000)["rouge"], 0)
        e = ap(e, {"type": "q43_main", "equipe": "rouge"}, 80000)
        self.assertEqual(self.vals(e, 99000)["rouge"], 0)


if __name__ == "__main__":
    unittest.main()
