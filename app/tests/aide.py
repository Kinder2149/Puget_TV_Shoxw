"""Outils communs aux tests : serveur de test, navigateur."""
import os
import shutil
import sys
import tempfile
import threading
import time
import urllib.request
import json
from contextlib import contextmanager

APP = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
sys.path.insert(0, APP)
import serveur  # noqa: E402


@contextmanager
def serveur_de_test(contenu=None, donnees=None):
    """Démarre un serveur sur un port libre ; rend (url, regie, dossier_donnees)."""
    tmp = donnees or tempfile.mkdtemp(prefix="puget_test_")
    srv, regie = serveur.creer_serveur(0, tmp, contenu, hote="127.0.0.1")
    port = srv.server_address[1]
    th = threading.Thread(target=srv.serve_forever, daemon=True)
    th.start()
    try:
        yield "http://127.0.0.1:%d" % port, regie, tmp
    finally:
        srv.shutdown()
        srv.server_close()
        if not donnees:
            shutil.rmtree(tmp, ignore_errors=True)


def api(url, action=None):
    if action is None:
        with urllib.request.urlopen(url + "/api/etat") as r:
            return json.loads(r.read())
    req = urllib.request.Request(url + "/api/action", json.dumps(action).encode(), {"Content-Type": "application/json"})
    with urllib.request.urlopen(req) as r:
        return json.loads(r.read())


@contextmanager
def navigateur():
    from playwright.sync_api import sync_playwright
    with sync_playwright() as p:
        b = p.chromium.launch(channel="chrome", args=["--autoplay-policy=no-user-gesture-required"])
        try:
            yield b
        finally:
            b.close()


def attendre(cond, delai=5.0, pas=0.02):
    """Attend qu'une condition soit vraie ; rend (vrai?, durée écoulée)."""
    t0 = time.time()
    while time.time() - t0 < delai:
        if cond():
            return True, time.time() - t0
        time.sleep(pas)
    return False, time.time() - t0
