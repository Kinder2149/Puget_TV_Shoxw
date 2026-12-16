"""N3 (clôture) : l'émission d'exemple déroulée de bout en bout avec la télécommande, sur la TV, sans erreur,
puis rechargement de la TV en cours de route (tout reprend où on en était)."""
import os, sys, unittest
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from aide import serveur_de_test, navigateur, api
import serveur


class ParcoursComplet(unittest.TestCase):
    def test_emission_exemple_de_bout_en_bout(self):
        with serveur_de_test(serveur.DOSSIER_CONTENU) as (url, regie, _), navigateur() as b:
            erreurs = []
            tv = b.new_page(viewport={"width": 1920, "height": 1080}); tel = b.new_page(viewport={"width": 390, "height": 900})
            for p in (tv, tel):
                p.on("pageerror", lambda e: erreurs.append(str(e)))
                p.on("console", lambda m: erreurs.append(m.text) if m.type == "error" else None)
            tv.goto(url + "/tv/"); tel.goto(url + "/telecommande/")
            tv.wait_for_selector("[data-etape='lancement']")
            v = api(url); ids = [e["id"] for e in v["conducteur"]]; kinds = {e["id"]: e["kind"] for e in v["conducteur"]}
            vus, rechargee = [], False
            while True:
                pos = api(url)["etat"]["pos"]
                id_ = ids[pos["etape"]]
                tv.wait_for_selector("[data-etape='%s'][data-phase='%s']" % (id_, pos["phase"]), timeout=3000)
                self.assertTrue(tv.inner_text("#ecran").strip() != "" or kinds[id_] in ("compteur",), id_)
                vus.append(id_)
                if kinds[id_] in ("qcm", "ouverte") and id_.endswith("-1") and pos["phase"] == 0:
                    tel.click("[data-testid=plus1-rouge]")                       # des points au fil de l'eau
                if id_ == "5.1-1" and pos["phase"] == 0:
                    tel.click("[data-testid=extrait-suivant]")                   # un extrait musical
                if kinds[id_] == "finale" :
                    for _ in range(10):
                        for d in ("rouge1", "rouge2", "turquoise1", "turquoise2"):
                            tel.click("[data-testid=choix-%s-%s]" % (d, "Y" if d.endswith("1") else "X"))
                        tel.click("[data-testid=finale-valider]")
                if kinds[id_] == "finale_fin" and pos["phase"] == 0:
                    tel.click("[data-testid=finale-appliquer]")
                if id_ == "2.2-1" and pos["phase"] == 1 and not rechargee:      # rechargement de la TV en pleine émission
                    rechargee = True
                    tv.reload()
                    tv.wait_for_selector("[data-etape='2.2-1'][data-phase='1']", timeout=3000)
                    self.assertEqual(api(url)["etat"]["pos"], pos)
                if id_ == ids[-1]:
                    break
                tel.click("[data-testid=suivant]")
                api_pos = None
                for _ in range(100):
                    api_pos = api(url)["etat"]["pos"]
                    if api_pos != pos:
                        break
                    tel.wait_for_timeout(20)
            self.assertTrue(rechargee)
            self.assertEqual(set(ids), set(vus))                               # tous les écrans de l'émission sont passés
            fin = api(url)
            self.assertEqual(ids[fin["etat"]["pos"]["etape"]], "cloture")
            self.assertEqual(fin["scores"]["total"]["turquoise"], fin["finale"]["points"]["turquoise"])
            self.assertTrue(tv.inner_text("[data-testid=vainqueur]"))
            self.assertEqual(erreurs, [])


if __name__ == "__main__":
    unittest.main()
