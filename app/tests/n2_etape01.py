"""N2 étape 1 : un appui sur Suivant / Précédent de la télécommande change l'écran de la TV en moins d'une seconde."""
import os, sys, time, unittest
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from aide import serveur_de_test, navigateur, attendre


class N2Etape1(unittest.TestCase):
    def test_telecommande_pilote_la_tv(self):
        with serveur_de_test() as (url, regie, _), navigateur() as b:
            tv = b.new_page(viewport={"width": 1920, "height": 1080})
            tel = b.new_page(viewport={"width": 390, "height": 800})
            tv.goto(url + "/tv/")
            tel.goto(url + "/telecommande/")
            tv.wait_for_selector("[data-etape='lancement']")
            tel.wait_for_selector("[data-testid=suivant]")
            attendre(lambda: tel.locator("#connexion.ok").count() == 1)
            t0 = time.time()
            tel.click("[data-testid=suivant]")
            tv.wait_for_selector("[data-etape='essai-1']", timeout=1000)
            self.assertLess(time.time() - t0, 1.0)
            t0 = time.time()
            tel.click("[data-testid=precedent]")
            tv.wait_for_selector("[data-etape='lancement']", timeout=1000)
            self.assertLess(time.time() - t0, 1.0)

    def test_adresse_affichee(self):
        import subprocess
        p = subprocess.Popen([sys.executable, "-u", os.path.join(os.path.dirname(os.path.dirname(os.path.abspath(__file__))), "serveur.py"),
                              "--port", "0", "--donnees", os.path.join(os.environ.get("TEMP", "."), "puget_adr")],
                             stdout=subprocess.PIPE, text=True)
        try:
            texte = ""
            for _ in range(10):
                texte += p.stdout.readline()
                if "Ctrl+C" in texte:
                    break
            self.assertIn("/telecommande/", texte)
            self.assertRegex(texte, r"http://\d+\.\d+\.\d+\.\d+:\d+/telecommande/")
        finally:
            p.kill()


if __name__ == "__main__":
    unittest.main()
