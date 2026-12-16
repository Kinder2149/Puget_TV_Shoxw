"""N2 : la VRAIE émission (contenu/) déroulée écran par écran avec la télécommande, sur la TV.
Vérifie : aucune erreur de page, aucun écran qui déborde, repères « à venir » à la place des fichiers absents,
durée annoncée des univers cohérente (≈ 90 min avec la finale)."""
import os, sys, unittest
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from aide import serveur_de_test, navigateur, api
import serveur, contenu

DEBORDE = """() => { const e = document.getElementById('ecran'), s = document.getElementById('scene');
  const r = s.getBoundingClientRect(); const k = r.width / 1920; let pire = 0;
  for (const x of e.querySelectorAll('*')) { const b = x.getBoundingClientRect(); if (!b.width) continue;
    pire = Math.max(pire, (b.bottom - r.top) / k - 1080, (b.right - r.left) / k - 1920, -(b.left - r.left) / k, -(b.top - r.top) / k); }
  return Math.round(pire); }"""


class ParcoursReel(unittest.TestCase):
    def test_vraie_emission_de_bout_en_bout(self):
        c = contenu.charger(serveur.DOSSIER_CONTENU)
        self.assertEqual(sum(u["duree_min"] for u in c["univers"]), 61)          # 15 + 12 + 10 + 12 + 12 ; + finale ≈ 90 min
        with serveur_de_test(serveur.DOSSIER_CONTENU) as (url, regie, _), navigateur() as b:
            erreurs, debordements, repères = [], [], set()
            tv = b.new_page(viewport={"width": 1920, "height": 1080}); tel = b.new_page(viewport={"width": 390, "height": 900})
            for p in (tv, tel):
                p.on("pageerror", lambda e: erreurs.append(str(e)))
                p.on("console", lambda m: erreurs.append(m.text) if m.type == "error" and "Failed to load resource" not in m.text else None)
            tv.goto(url + "/tv/"); tel.goto(url + "/telecommande/")
            tv.wait_for_selector("[data-etape='lancement']")
            v = api(url); ids = [e["id"] for e in v["conducteur"]]; kinds = {e["id"]: e["kind"] for e in v["conducteur"]}
            vus = []
            while True:
                pos = api(url)["etat"]["pos"]
                id_ = ids[pos["etape"]]
                tv.wait_for_selector("[data-etape='%s'][data-phase='%s']" % (id_, pos["phase"]), timeout=3000)
                vus.append(id_)
                if tv.locator(".a-venir").count():
                    repères.add(kinds[id_])
                d = tv.evaluate(DEBORDE)
                if d > 40:                                   # sous 40 px : simple décalage de l'animation d'entrée
                    debordements.append("%s/ph%s : %d px" % (id_, pos["phase"], d))
                if id_ == "5.1-1" and pos["phase"] == 0:
                    tel.click("[data-testid=extrait-suivant]")                   # extrait absent : repère, pas de plantage
                    tv.wait_for_selector("[data-testid=extrait-absent]", state="visible", timeout=3000)
                if kinds[id_] == "finale":
                    for _ in range(10):
                        for dm in ("rouge1", "rouge2", "turquoise1", "turquoise2"):
                            tel.click("[data-testid=choix-%s-%s]" % (dm, "Y" if dm.endswith("1") else "X"))
                        tel.click("[data-testid=finale-valider]")
                if kinds[id_] == "finale_fin" and pos["phase"] == 0:
                    tel.click("[data-testid=finale-appliquer]")
                if id_ == ids[-1]:
                    break
                tel.click("[data-testid=suivant]")
                for _ in range(100):
                    if api(url)["etat"]["pos"] != pos:
                        break
                    tel.wait_for_timeout(20)
            self.assertEqual(set(ids), set(vus))
            self.assertEqual(ids[api(url)["etat"]["pos"]["etape"]], "cloture")
            self.assertEqual(erreurs, [])
            # Les 27 images du contenu existent depuis la mission Visuels : plus aucun repère « image à venir » attendu.
            self.assertEqual(repères, set(), repères)
            print("\n%d écrans parcourus ; débordements : %s" % (len(set(vus)), debordements or "aucun"))
            self.assertEqual(debordements, [])


if __name__ == "__main__":
    unittest.main()
