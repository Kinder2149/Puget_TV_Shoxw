"""N2 étape 9 : saisie X/Y à la télécommande, écran de la finale à la TV, points ajoutés au classement."""
import os, sys, unittest
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from aide import serveur_de_test, navigateur, api
import serveur


def idx(url, id_):
    return [e["id"] for e in api(url)["conducteur"]].index(id_)


def jouer_manche(tel, choix):
    for d, v in zip(("rouge1", "rouge2", "turquoise1", "turquoise2"), choix):
        tel.click("[data-testid=choix-%s-%s]" % (d, v))
    tel.click("[data-testid=finale-valider]")


class N2Etape9(unittest.TestCase):
    def test_finale_complete(self):
        with serveur_de_test(serveur.DOSSIER_EXEMPLE) as (url, regie, _), navigateur() as b:
            tv = b.new_page(viewport={"width": 1920, "height": 1080}); tel = b.new_page(viewport={"width": 390, "height": 900})
            tv.goto(url + "/tv/"); tel.goto(url + "/telecommande/")
            api(url, {"type": "aller", "etape": idx(url, "finale-intro")})
            tv.wait_for_selector("[data-testid=multiplicateurs]")
            txt = tv.inner_text("[data-testid=multiplicateurs]")
            self.assertTrue("×3" in txt and "×5" in txt and "×10" in txt)
            api(url, {"type": "aller", "etape": idx(url, "finale-jeu")})
            tel.wait_for_selector("[data-testid=finale-valider]")
            jouer_manche(tel, "XXXY")
            tv.wait_for_function("document.querySelector('[data-testid=manche-num]')?.textContent.includes('Manche 2')", timeout=1500)
            self.assertIn("3 000", tv.inner_text("[data-testid=cumul-rouge1]").replace("\xa0", " "))
            self.assertIn("−", tv.inner_text("[data-testid=total-rouge]"))
            for _ in range(3):
                jouer_manche(tel, "YYYY")
            tv.wait_for_selector("[data-testid=mult-annonce]")          # manche 5 : x3 annoncé
            self.assertIn("×3", tv.inner_text("[data-testid=mult-annonce]"))
            for _ in range(5):
                jouer_manche(tel, "YYYY")
            self.assertEqual(api(url)["finale"]["prochaine"], 10)
            tv.wait_for_selector("[data-testid=mult-annonce]")
            self.assertIn("×10", tv.inner_text("[data-testid=mult-annonce]"))
            jouer_manche(tel, "YYYY")
            tv.wait_for_selector("text=Finale terminée")
            # résultat et points ajoutés au classement
            api(url, {"type": "aller", "etape": idx(url, "finale-fin")})
            tel.wait_for_selector("[data-testid=finale-appliquer]")
            tel.click("[data-testid=finale-appliquer]")
            tv.wait_for_selector("text=Points ajoutés")
            v = api(url)
            pts = v["finale"]["points"]
            self.assertEqual(v["scores"]["total"], pts)
            api(url, {"type": "aller", "etape": idx(url, "cloture")})
            tv.wait_for_selector("[data-testid=vainqueur]")
            self.assertEqual(tv.inner_text("[data-testid=pts-rouge]"), str(pts["rouge"]))


if __name__ == "__main__":
    unittest.main()
