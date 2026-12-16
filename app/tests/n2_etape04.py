"""N2 étape 4 : chronos 30/60/90, compteur, deux chronos de 4.3, vus à la TV."""
import os, sys, unittest
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from aide import serveur_de_test, navigateur, api
import serveur


def idx(url, id_):
    return [e["id"] for e in api(url)["conducteur"]].index(id_)


def ms(tv, nom):
    return int(tv.get_attribute("[data-testid=chrono-%s]" % nom, "data-ms"))


class N2Etape4(unittest.TestCase):
    def test_chrono_et_compteur(self):
        with serveur_de_test(serveur.DOSSIER_EXEMPLE) as (url, regie, _), navigateur() as b:
            tv = b.new_page(viewport={"width": 1920, "height": 1080}); tel = b.new_page(viewport={"width": 390, "height": 800})
            tv.goto(url + "/tv/"); tel.goto(url + "/telecommande/")
            api(url, {"type": "aller", "etape": idx(url, "2.1-1")})
            tv.wait_for_selector("[data-testid=chrono-principal]")
            self.assertEqual(ms(tv, "principal"), 30000)
            tel.click("[data-testid=duree-90]")
            tv.wait_for_function("+document.querySelector('[data-testid=chrono-principal]').dataset.ms===90000", timeout=1500)
            tel.click("[data-testid=duree-60]")
            tv.wait_for_function("+document.querySelector('[data-testid=chrono-principal]').dataset.ms===60000", timeout=1500)
            tel.click("[data-testid=chrono-bascule]")
            tv.wait_for_timeout(1500)
            self.assertLess(ms(tv, "principal"), 59000)
            tel.click("[data-testid=chrono-bascule]")   # arrêt
            tv.wait_for_timeout(300)
            figé = ms(tv, "principal")
            tv.wait_for_timeout(1200)
            self.assertEqual(ms(tv, "principal"), figé)
            tel.click("[data-testid=compteur-plus]"); tel.click("[data-testid=compteur-plus]"); tel.click("[data-testid=compteur-plus]"); tel.click("[data-testid=compteur-moins]")
            tv.wait_for_function("document.querySelector('[data-testid=compteur]').textContent==='2'", timeout=1500)

    def test_quiz_a_compteur_deux_chronos(self):
        with serveur_de_test(serveur.DOSSIER_EXEMPLE) as (url, regie, _), navigateur() as b:
            tv = b.new_page(viewport={"width": 1920, "height": 1080}); tel = b.new_page(viewport={"width": 390, "height": 800})
            tv.goto(url + "/tv/"); tel.goto(url + "/telecommande/")
            api(url, {"type": "aller", "etape": idx(url, "4.3-jeu")})
            tv.wait_for_selector("[data-testid=chrono-rouge]")
            self.assertEqual((ms(tv, "rouge"), ms(tv, "turquoise")), (60000, 60000))
            tel.click("[data-testid=main-rouge]")
            tv.wait_for_timeout(1300)
            self.assertLess(ms(tv, "rouge"), 59000)
            self.assertEqual(ms(tv, "turquoise"), 60000)          # seul le chrono de la main tourne
            tel.click("[data-testid=q43-valider]")                  # la main passe
            tv.wait_for_timeout(1300)
            r = ms(tv, "rouge"); self.assertLess(ms(tv, "turquoise"), 59000)
            tv.wait_for_timeout(600)
            self.assertEqual(ms(tv, "rouge"), r)                    # le rouge ne bouge plus
            self.assertIn("main", tv.get_attribute("[data-testid=duo-turquoise]", "class"))


if __name__ == "__main__":
    unittest.main()
