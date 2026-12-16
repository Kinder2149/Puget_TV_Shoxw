"""N1 étape 2 : le serveur construit le conducteur depuis contenu/ et le sert à la TV."""
import os, sys, unittest, json, shutil, tempfile
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from aide import serveur_de_test, api
import serveur


class TestServeurContenu(unittest.TestCase):
    def test_vue_contient_conducteur_du_contenu(self):
        with serveur_de_test(serveur.DOSSIER_EXEMPLE) as (url, regie, _):
            v = api(url)
            titres = [e["data"]["titre"] for e in v["conducteur"] if e["kind"] == "univers"]
            self.assertEqual(titres[0], "CINÉMA")
            self.assertEqual(v["equipes"]["rouge"], "Équipe rouge")

    def test_rechargement_du_contenu_modifie(self):
        tmp = tempfile.mkdtemp()
        for f in os.listdir(serveur.DOSSIER_EXEMPLE):
            if f.endswith(".json"):
                shutil.copy(os.path.join(serveur.DOSSIER_EXEMPLE, f), tmp)
        try:
            with serveur_de_test(tmp) as (url, regie, _):
                n0 = len(api(url)["conducteur"])
                ch = os.path.join(tmp, "02-burger-quiz.json")
                d = json.load(open(ch, encoding="utf-8"))
                d["sequences"][0]["items"].append({"sujet": "Nouveau sujet"})
                json.dump(d, open(ch, "w", encoding="utf-8"))
                api(url, {"type": "recharger_contenu"})
                self.assertEqual(len(api(url)["conducteur"]), n0 + 1)
        finally:
            shutil.rmtree(tmp, True)

    def test_contenu_invalide_garde_l_ancien(self):
        tmp = tempfile.mkdtemp()
        for f in os.listdir(serveur.DOSSIER_EXEMPLE):
            if f.endswith(".json"):
                shutil.copy(os.path.join(serveur.DOSSIER_EXEMPLE, f), tmp)
        try:
            with serveur_de_test(tmp) as (url, regie, _):
                n0 = len(api(url)["conducteur"])
                open(os.path.join(tmp, "01-cinema.json"), "w").write("{")
                with self.assertRaises(Exception):
                    api(url, {"type": "recharger_contenu"})
                self.assertEqual(len(api(url)["conducteur"]), n0)
        finally:
            shutil.rmtree(tmp, True)


if __name__ == "__main__":
    unittest.main()
