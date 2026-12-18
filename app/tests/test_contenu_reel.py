"""Le vrai contenu (contenu/*.json, converti des brouillons) : valide, complet, dans l'ordre, et ses fichiers manquants sont listés."""
import os, sys, unittest
sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
import contenu, conducteur, serveur

RACINE = serveur.RACINE_PROJET
# éléments préparés par séquence (brouillons + docs/sequences/) ; 4.1 : 15 estimations + 28 plus/moins + 9 timelines
ATTENDU = {"1.1": 16, "1.2": 12, "1.3": 24, "1.4": 12, "2.1": 10, "2.2": 24, "2.3": 8, "3.1": 30, "3.2": 4,
           "4.1": 52, "4.3": 60, "5.1": 4, "5.2": 10, "5.3": 20}


class TestContenuReel(unittest.TestCase):
    def setUp(self):
        self.c = contenu.charger(serveur.DOSSIER_CONTENU)
        self.seqs = {s["id"]: s for u in self.c["univers"] for s in u["sequences"]}

    def test_valide_et_pas_l_exemple(self):
        self.assertFalse(self.c["emission"].get("exemple"))
        self.assertEqual([u["id"] for u in self.c["univers"]], ["cinema", "burger", "references", "culture", "musique"])

    def test_nombre_d_elements_par_sequence(self):
        self.assertEqual({k: len(s["items"]) for k, s in self.seqs.items()}, ATTENDU)

    def test_contenus_internes(self):
        self.assertEqual(sum(len(p["extraits"]) for p in self.seqs["5.1"]["items"]), 32)
        self.assertEqual(sum(len(i["cartes"]) for i in self.seqs["3.2"]["items"]), 40)
        self.assertEqual(sum(len(i["questions"]) for i in self.seqs["2.3"]["items"]), 24)

    def test_4_2_sautee(self):
        seqs = [e["data"]["id"] for e in conducteur.construire(self.c) if e["kind"] == "sequence"]
        self.assertNotIn("4.2", seqs)
        self.assertEqual(seqs[seqs.index("4.1") + 1], "4.3")

    def test_ordre_de_difficulte_croissante(self):
        for sid in ("1.1", "1.2", "2.2", "2.3", "4.3"):
            niv = [i["niv"] for i in self.seqs[sid]["items"]]
            self.assertEqual(niv, sorted(niv), sid)
        c13 = [i["niv"] for i in self.seqs["1.3"]["items"]]
        self.assertEqual(c13[:12], sorted(c13[:12]))            # bloc A puis bloc B, sans mélange
        self.assertEqual([i["bloc"] for i in self.seqs["1.3"]["items"]], ["Années 70-80-90"] * 12 + ["Années 2000-2010-2020"] * 12)
        for sid in ("1.1", "2.1", "5.2", "1.4"):               # réserves en fin
            res = [bool(i.get("reserve")) for i in self.seqs[sid]["items"]] if sid != "1.1" else []
            self.assertEqual(res, sorted(res), sid)

    def test_aucune_marque_a_verifier_restante(self):
        ids = {i.get("id") for s in self.seqs.values() for i in s["items"] if "verif" in i}
        self.assertEqual(ids, set())

    def test_conducteur_complet(self):
        cond = conducteur.construire(self.c)
        ids = [e["id"] for e in cond]
        self.assertEqual(len(ids), len(set(ids)))
        self.assertIn("5.3-jeu", ids)
        self.assertIn("5.3-jeu-2", ids)                         # blind-test : 2 listes de 10
        bt = [e for e in cond if e["kind"] == "blindtest"]
        self.assertEqual([len(e["data"]["chansons"]) for e in bt], [10, 10])
        self.assertEqual(sum(1 for e in cond if e["kind"] == "univers"), 5)

    def test_fichiers_absents_listes_dans_a_produire(self):
        with open(os.path.join(serveur.DOSSIER_CONTENU, "A-PRODUIRE.md"), encoding="utf-8") as f:
            liste = f.read()
        for rel in contenu.fichiers_references(self.c):
            if not os.path.isfile(os.path.join(RACINE, "assets", rel)):
                self.assertIn(rel, liste, rel)

    def test_l_exemple_reste_complet(self):
        e = contenu.charger(serveur.DOSSIER_EXEMPLE)
        self.assertTrue(e["emission"].get("exemple"))
        for rel in contenu.fichiers_references(e):
            self.assertTrue(os.path.isfile(os.path.join(RACINE, "assets", rel)), rel)


if __name__ == "__main__":
    unittest.main()
