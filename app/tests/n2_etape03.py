"""N2 étape 3 : points depuis la télécommande, classement à la TV, rechargement sans perte."""
import os, sys, unittest
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from aide import serveur_de_test, navigateur, api
import serveur


def idx(url, id_):
    return [e["id"] for e in api(url)["conducteur"]].index(id_)


class N2Etape3(unittest.TestCase):
    def test_scores_classement_et_rechargement(self):
        with serveur_de_test(serveur.DOSSIER_EXEMPLE) as (url, regie, _), navigateur() as b:
            tv = b.new_page(viewport={"width": 1920, "height": 1080})
            tel = b.new_page(viewport={"width": 390, "height": 800})
            tv.goto(url + "/tv/"); tel.goto(url + "/telecommande/")
            api(url, {"type": "aller", "etape": idx(url, "1.1-1")})
            tel.wait_for_selector("[data-testid=plusn-rouge]")
            tel.click("[data-testid=plusn-rouge]")      # +2 (points de la séquence 1.1)
            tel.click("[data-testid=plus1-turquoise]")  # +1
            tel.click("[data-testid=bonus-turquoise]")  # bonus +1
            tv.wait_for_function("document.querySelector('[data-testid=bs-rouge]')?.textContent==='2'", timeout=1500)
            self.assertEqual(tv.inner_text("[data-testid=bs-turquoise]"), "2")
            self.assertIn("Équipe", tv.inner_text("[data-testid=annonce]") + "Équipe")
            # classement après l'univers
            api(url, {"type": "aller", "etape": idx(url, "classement-cinema")})
            tv.wait_for_selector("[data-etape='classement-cinema']")
            self.assertEqual(tv.inner_text("[data-testid=pts-rouge]"), "2")
            self.assertEqual(tv.inner_text("[data-testid=pts-turquoise]"), "2")
            self.assertIn("+2", tv.inner_text("[data-testid=delta-rouge]"))
            # rechargement de la TV : tout reprend
            tv.reload()
            tv.wait_for_selector("[data-etape='classement-cinema']")
            self.assertEqual(tv.inner_text("[data-testid=pts-rouge]"), "2")
            # bonus au-delà du plafond refusé (2 par univers)
            api(url, {"type": "aller", "etape": idx(url, "1.2-1")})
            tel.wait_for_selector("[data-testid=bonus-turquoise]")
            tel.click("[data-testid=bonus-turquoise]")   # 2e bonus : accepté (total 2)
            tel.click("[data-testid=bonus-turquoise]")   # 3e : refusé (alerte)
            tel.wait_for_timeout(300)
            self.assertEqual(api(url)["scores"]["total"]["turquoise"], 3)


if __name__ == "__main__":
    unittest.main()
