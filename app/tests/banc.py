"""Banc d'essai de la régie (R35).

  python app/tests/banc.py n1            tests de logique, sans navigateur
  python app/tests/banc.py n2 [étape]    parcours réel ciblé (Chrome + Playwright)
  python app/tests/banc.py n3            toute la suite
Écrit un résumé d'une page dans app/tests/resume.md.
"""
import datetime
import glob
import os
import subprocess
import sys
import time
import unittest

if hasattr(sys.stdout, "reconfigure"):
    sys.stdout.reconfigure(encoding="utf-8", errors="replace")

ICI = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, ICI)
sys.path.insert(0, os.path.dirname(ICI))


def version_code():
    try:
        return subprocess.check_output(["git", "rev-parse", "--short", "HEAD"], cwd=ICI, text=True).strip()
    except Exception:
        return "?"


def lancer(niveau, filtre=None):
    motifs = []
    if niveau in ("n1", "n3"):
        motifs.append("test_*.py")
    if niveau in ("n2", "n3"):
        motifs.append("n2_*%s*.py" % (filtre or ""))
    lignes, ko, total, t_total = [], 0, 0, time.time()
    for motif in motifs:
        for chemin in sorted(glob.glob(os.path.join(ICI, motif))):
            nom = os.path.splitext(os.path.basename(chemin))[0]
            suite = unittest.defaultTestLoader.loadTestsFromName(nom)
            t0 = time.time()
            res = unittest.TextTestRunner(verbosity=0, stream=open(os.devnull, "w")).run(suite)
            total += res.testsRun
            probs = res.failures + res.errors
            ko += len(probs)
            lignes.append("| %s | %d | %s | %.1f s |" % (nom, res.testsRun, "ROUGE" if probs else "vert", time.time() - t0))
            for t, tb in probs:
                lignes.append("|  ↳ %s | | %s | |" % (t.id().split(".")[-1], tb.strip().splitlines()[-1][:160].replace("|", "/")))
                print(tb)
    resume = ["# Résumé du banc — %s" % niveau.upper(), "",
              "Date : %s · version du code : %s · %d tests · %d rouge(s) · %.1f s" % (
                  datetime.datetime.now().strftime("%Y-%m-%d %H:%M"), version_code(), total, ko, time.time() - t_total), "",
              "| Fichier | Tests | Résultat | Durée |", "|---|---|---|---|"] + lignes
    with open(os.path.join(ICI, "resume.md"), "w", encoding="utf-8") as f:
        f.write("\n".join(resume) + "\n")
    print("\n".join(resume))
    return 1 if ko else 0


if __name__ == "__main__":
    niv = sys.argv[1] if len(sys.argv) > 1 else "n1"
    sys.exit(lancer(niv, sys.argv[2] if len(sys.argv) > 2 else None))
