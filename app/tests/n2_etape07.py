"""N2 étape 7 : sons depuis la télécommande, extraits, enchaînement automatique du blind-test à la TV."""
import os, shutil, sys, tempfile, unittest, json
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from aide import serveur_de_test, navigateur, api
import serveur


def idx(url, id_):
    return [e["id"] for e in api(url)["conducteur"]].index(id_)


class N2Etape7(unittest.TestCase):
    def test_sons_et_extraits(self):
        with serveur_de_test(serveur.DOSSIER_EXEMPLE) as (url, regie, _), navigateur() as b:
            tv = b.new_page(viewport={"width": 1920, "height": 1080}); tel = b.new_page(viewport={"width": 390, "height": 800})
            tv.goto(url + "/tv/"); tel.goto(url + "/telecommande/")
            api(url, {"type": "aller", "etape": idx(url, "1.1-1")})
            tel.wait_for_selector("[data-testid=son-bonne]")
            tel.click("[data-testid=son-bonne]"); tel.click("[data-testid=son-mauvaise]"); tel.click("[data-testid=son-jingle]")
            tv.wait_for_function("Son.historique.length>=3", timeout=2000)
            self.assertEqual([x for x in tv.evaluate("Son.historique") if x != "fin"], ["bonne", "mauvaise", "jingle"])
            # extraits du quiz musical : le lecteur reçoit le bon fichier
            api(url, {"type": "aller", "etape": idx(url, "5.1-1")})
            tel.wait_for_selector("[data-testid=extrait-suivant]")
            tel.click("[data-testid=extrait-suivant]")
            tv.wait_for_function("document.getElementById('lecteur').src.endsWith('/assets/exemples/extrait-1.wav')", timeout=2000)
            tv.wait_for_function("!document.getElementById('lecteur').paused", timeout=2000)
            tel.click("[data-testid=extrait-suivant]")
            tv.wait_for_function("document.getElementById('lecteur').src.endsWith('/assets/exemples/extrait-2.wav')", timeout=2000)
            tel.click("[data-testid=son-stop]")
            tv.wait_for_function("document.getElementById('lecteur').paused", timeout=2000)

    def test_blind_test_enchainement_automatique_puis_correction(self):
        tmp = tempfile.mkdtemp()
        try:
            for f in os.listdir(serveur.DOSSIER_EXEMPLE):
                if f.endswith(".json"):
                    shutil.copy(os.path.join(serveur.DOSSIER_EXEMPLE, f), tmp)
            ch = os.path.join(tmp, "05-musique.json")
            d = json.load(open(ch, encoding="utf-8"))
            d["sequences"][2]["duree_extrait"] = 1          # 10 chansons de 1 s pour le test
            json.dump(d, open(ch, "w", encoding="utf-8"))
            with serveur_de_test(tmp) as (url, regie, _), navigateur() as b:
                tv = b.new_page(viewport={"width": 1920, "height": 1080}); tel = b.new_page(viewport={"width": 390, "height": 800})
                tv.goto(url + "/tv/"); tel.goto(url + "/telecommande/")
                api(url, {"type": "aller", "etape": idx(url, "5.3-jeu"), "phase": 1})
                tel.wait_for_selector("[data-testid=blind-bascule]")
                tel.click("[data-testid=blind-bascule]")
                pistes = []
                for _ in range(40):
                    p = tv.evaluate("document.getElementById('lecteur').dataset.piste")
                    if p is not None and (not pistes or pistes[-1] != p):
                        pistes.append(p)
                    tv.wait_for_timeout(250)
                self.assertEqual(pistes, [str(i) for i in range(10)])         # 10 chansons, dans l'ordre, sans intervention
                self.assertIn("Terminé", tv.inner_text("[data-testid=blind-etat]"))
                # correction titre par titre
                tel.click("[data-testid=suivant]")
                tv.wait_for_selector("[data-etape='5.3-jeu'][data-phase='2']")
                self.assertEqual(tv.locator("[data-testid=corr-vue]").count(), 1)
                tel.click("[data-testid=suivant]")
                tv.wait_for_selector("[data-etape='5.3-jeu'][data-phase='3']")
                self.assertEqual(tv.locator("[data-testid=corr-vue]").count(), 2)
                # rechargement en pleine écoute : l'enchaînement reprend
                api(url, {"type": "aller", "etape": idx(url, "5.3-jeu"), "phase": 1})
                tel.click("[data-testid=blind-bascule]")
                tv.wait_for_timeout(2300)
                tv.reload()
                tv.wait_for_function("document.getElementById('lecteur').dataset.piste!==undefined", timeout=3000)
        finally:
            shutil.rmtree(tmp, True)


if __name__ == "__main__":
    unittest.main()
