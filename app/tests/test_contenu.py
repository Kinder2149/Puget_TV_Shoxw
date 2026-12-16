import json, os, shutil, sys, tempfile, unittest
sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
import contenu, conducteur

DOSSIER = os.path.join(os.path.dirname(os.path.dirname(os.path.dirname(os.path.abspath(__file__)))), "contenu", "exemple")


class TestContenu(unittest.TestCase):
    def setUp(self):
        self.c = contenu.charger(DOSSIER)
        self.cond = conducteur.construire(self.c)

    def test_cinq_univers_dans_l_ordre(self):
        ids = [u["id"] for u in self.c["univers"]]
        self.assertEqual(ids, ["cinema", "burger", "references", "culture", "musique"])

    def test_titres_univers_et_sequences_dans_l_ordre_du_deroule(self):
        titres_univers = [e["data"]["titre"] for e in self.cond if e["kind"] == "univers"]
        self.assertEqual(titres_univers, ["CINÉMA", "BURGER QUIZ", "RÉFÉRENCES", "CULTURE", "MUSIQUE"])
        seqs = [e["data"]["id"] for e in self.cond if e["kind"] == "sequence"]
        self.assertEqual(seqs, ["1.1", "1.2", "1.3", "1.4", "2.1", "2.2", "2.3", "3.1", "3.2", "4.1", "4.2", "4.3", "5.1", "5.2", "5.3"])

    def test_deux_exemples_par_sequence(self):
        for u in self.c["univers"]:
            for s in u["sequences"]:
                if s["type"] in ("a_definir", "compteur"):
                    continue
                if s["type"] == "blindtest":
                    self.assertEqual(len(s["items"]), 10)
                else:
                    self.assertGreaterEqual(len(s["items"]), 2, s["id"])

    def test_un_classement_apres_chaque_univers_puis_finale(self):
        kinds = [e["kind"] for e in self.cond]
        self.assertEqual(kinds.count("classement"), 5)
        self.assertEqual(kinds[0], "lancement")
        self.assertEqual(kinds[-4:], ["finale_intro", "finale", "finale_fin", "cloture"])
        for i, e in enumerate(self.cond):
            if e["kind"] == "univers" and self.cond[i - 1]["kind"] != "lancement":
                self.assertEqual(self.cond[i - 1]["kind"], "classement")

    def test_tous_les_types_de_sequence_presents(self):
        kinds = {e["kind"] for e in self.cond}
        for k in ("qcm", "ouverte", "relais", "liste30", "pieges", "images", "reference", "mime", "estimation",
                  "plusmoins", "timeline", "compteur", "quiz_musical", "blindtest"):
            self.assertIn(k, kinds)

    def test_ids_uniques(self):
        ids = [e["id"] for e in self.cond]
        self.assertEqual(len(ids), len(set(ids)))


class TestValidation(unittest.TestCase):
    def _copie(self):
        tmp = tempfile.mkdtemp()
        for f in os.listdir(DOSSIER):
            if f.endswith(".json"):
                shutil.copy(os.path.join(DOSSIER, f), tmp)
        self.addCleanup(shutil.rmtree, tmp, True)
        return tmp

    def test_erreur_claire_sur_champ_manquant(self):
        tmp = self._copie()
        chemin = os.path.join(tmp, "01-cinema.json")
        d = json.load(open(chemin, encoding="utf-8"))
        del d["sequences"][0]["items"][0]["question"]
        json.dump(d, open(chemin, "w", encoding="utf-8"))
        with self.assertRaises(contenu.ContenuErreur) as cm:
            contenu.charger(tmp)
        self.assertIn("01-cinema.json, séquence 1.1, élément 1 : champ « question » manquant", cm.exception.messages)

    def test_qcm_a_quatre_reponses(self):
        tmp = self._copie()
        chemin = os.path.join(tmp, "01-cinema.json")
        d = json.load(open(chemin, encoding="utf-8"))
        d["sequences"][0]["items"][0]["reponses"].pop()
        json.dump(d, open(chemin, "w", encoding="utf-8"))
        with self.assertRaises(contenu.ContenuErreur):
            contenu.charger(tmp)

    def test_json_invalide(self):
        tmp = self._copie()
        open(os.path.join(tmp, "02-burger-quiz.json"), "w").write("{ pas du json")
        with self.assertRaises(contenu.ContenuErreur) as cm:
            contenu.charger(tmp)
        self.assertTrue(any("JSON invalide" in m for m in cm.exception.messages))


if __name__ == "__main__":
    unittest.main()
