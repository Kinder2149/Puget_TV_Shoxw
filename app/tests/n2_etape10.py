"""N2 étape 10 : conducteur de la télécommande (sauter / revenir), écran de lancement, transitions."""
import os, sys, unittest
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from aide import serveur_de_test, navigateur, api
import serveur


class N2Etape10(unittest.TestCase):
    def test_conducteur_saute_et_revient(self):
        with serveur_de_test(serveur.DOSSIER_EXEMPLE) as (url, regie, _), navigateur() as b:
            tv = b.new_page(viewport={"width": 1920, "height": 1080}); tel = b.new_page(viewport={"width": 390, "height": 900})
            tv.goto(url + "/tv/"); tel.goto(url + "/telecommande/")
            tv.wait_for_selector("[data-testid=adresse]")
            self.assertRegex(tv.inner_text("[data-testid=adresse]"), r"http://[\d.]+:\d+/telecommande/")
            tel.wait_for_selector("#conducteur")
            tel.click("#conducteur summary")
            tel.click("[data-testid='aller-4.3-jeu']")
            tv.wait_for_selector("[data-etape='4.3-jeu']", timeout=1500)
            tel.click("[data-testid='aller-1.2-1']")       # retour en arrière
            tv.wait_for_selector("[data-etape='1.2-1']", timeout=1500)
            tel.click("[data-testid='aller-univers-musique']")
            tv.wait_for_selector("[data-etape='univers-musique'] [data-testid=titre]", timeout=1500)
            self.assertEqual(tv.inner_text("[data-testid=titre]"), "MUSIQUE")
            # le conducteur reste ouvert après un changement d'écran
            self.assertTrue(tel.evaluate("document.getElementById('conducteur').open"))

    def test_nouvelle_emission(self):
        with serveur_de_test(serveur.DOSSIER_EXEMPLE) as (url, regie, _), navigateur() as b:
            tel = b.new_page(viewport={"width": 390, "height": 900})
            api(url, {"type": "aller", "etape": 8}); api(url, {"type": "points", "equipe": "rouge", "delta": 5})
            tel.goto(url + "/telecommande/"); tel.wait_for_selector("[data-testid=raz]", state="attached")
            tel.once("dialog", lambda d: d.accept())
            tel.evaluate("document.querySelector('[data-testid=raz]').click()")
            tel.wait_for_function("document.getElementById('position').textContent.startsWith('1/')", timeout=2000)
            self.assertEqual(api(url)["scores"]["total"], {"rouge": 0, "turquoise": 0})


if __name__ == "__main__":
    unittest.main()
