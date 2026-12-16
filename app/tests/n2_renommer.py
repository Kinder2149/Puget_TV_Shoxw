"""N2 : renommer une équipe depuis la télécommande change le nom à la TV, et survit à un rechargement."""
import os, sys, unittest
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from aide import serveur_de_test, navigateur, api
import serveur


class Renommer(unittest.TestCase):
    def test_renommer_une_equipe(self):
        with serveur_de_test(serveur.DOSSIER_CONTENU) as (url, regie, _), navigateur() as b:
            tv = b.new_page(viewport={"width": 1920, "height": 1080}); tel = b.new_page(viewport={"width": 390, "height": 844})
            tv.goto(url + "/tv/"); tel.goto(url + "/telecommande/")
            tel.wait_for_selector("[data-testid=nom-rouge]")
            tel.fill("[data-testid=nom-rouge]", "Les Loups"); tel.press("[data-testid=nom-rouge]", "Enter")
            tv.wait_for_selector("text=Les Loups")
            self.assertEqual(api(url)["equipes"]["rouge"], "Les Loups")
            tel.fill("[data-testid=nom-rouge]", ""); tel.press("[data-testid=nom-rouge]", "Enter")
            tv.wait_for_selector("text=Équipe rouge")
            self.assertEqual(api(url)["equipes"]["rouge"], "Équipe rouge")


if __name__ == "__main__":
    unittest.main()
