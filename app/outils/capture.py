"""Prend une capture de la TV pour des écrans donnés (contrôle visuel du maître d'œuvre).

  python app/outils/capture.py DOSSIER_SORTIE etape[:phase] [etape[:phase] ...]
"""
import os, sys, time
sys.path.insert(0, os.path.join(os.path.dirname(os.path.dirname(os.path.abspath(__file__))), "tests"))
from aide import serveur_de_test, navigateur, api  # noqa: E402
import serveur  # noqa: E402


def main():
    sortie, cibles = sys.argv[1], sys.argv[2:]
    os.makedirs(sortie, exist_ok=True)
    with serveur_de_test(serveur.DOSSIER_CONTENU) as (url, regie, _), navigateur() as b:
        tv = b.new_page(viewport={"width": 1920, "height": 1080})
        tv.goto(url + "/tv/")
        ids = [e["id"] for e in api(url)["conducteur"]]
        for c in cibles:
            id_, _, ph = c.partition(":")
            api(url, {"type": "aller", "etape": ids.index(id_), "phase": int(ph or 0)})
            tv.wait_for_selector("[data-etape='%s'][data-phase='%s']" % (id_, ph or 0))
            time.sleep(1.0)
            tv.screenshot(path=os.path.join(sortie, "%s_%s.png" % (id_.replace("/", "-"), ph or 0)))


if __name__ == "__main__":
    main()
