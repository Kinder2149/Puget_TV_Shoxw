"""Serveur local de la régie PUGET TV SHOW (bibliothèque standard uniquement).

Lancement : `python app/serveur.py` (voir app/README.md).
- /tv/            page à afficher en plein écran sur la TV
- /telecommande/  page à ouvrir sur le téléphone (même Wi-Fi)
- /api/etat       état courant (JSON) ; /api/flux : mises à jour en direct (SSE)
- POST /api/action  envoie une action de la télécommande
"""
import argparse
import json
import mimetypes
import os
import socket
import sys
import threading
import time
from http.server import BaseHTTPRequestHandler, ThreadingHTTPServer
from urllib.parse import unquote, urlparse

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import conducteur as cond  # noqa: E402
import contenu as cont  # noqa: E402
import moteur  # noqa: E402

RACINE_APP = os.path.dirname(os.path.abspath(__file__))
RACINE_PROJET = os.path.dirname(RACINE_APP)


def maintenant_ms():
    return int(time.time() * 1000)


def adresse_reseau():
    """Adresse IP du PC sur le réseau local (celle à taper sur le téléphone)."""
    s = socket.socket(socket.AF_INET, socket.SOCK_DGRAM)
    try:
        s.connect(("10.255.255.255", 1))
        return s.getsockname()[0]
    except OSError:
        return "127.0.0.1"
    finally:
        s.close()


class Regie:
    """État partagé + diffusion aux pages connectées."""

    def __init__(self, dossier_donnees, dossier_contenu=None):
        self.dossier_donnees = dossier_donnees
        self.dossier_contenu = dossier_contenu
        self.verrou = threading.Condition()
        self.version = 0
        self.conducteur = cond.conducteur_de_base()
        self.equipes = {"rouge": "Équipe rouge", "turquoise": "Équipe turquoise"}
        if dossier_contenu:
            self._charger_contenu()
        self.fichier_etat = os.path.join(dossier_donnees, "etat.json")
        self.etat = self._charger()
        moteur.recaler(self.etat, self.conducteur)

    def _charger_contenu(self):
        """Lit contenu/*.json ; lève ContenuErreur si le contenu est invalide."""
        c = cont.charger(self.dossier_contenu)
        self.conducteur = cond.construire(c)
        self.equipes = c["emission"]["equipes"]

    def _charger(self):
        try:
            with open(self.fichier_etat, encoding="utf-8") as f:
                etat = json.load(f)
            if etat.get("version") == moteur.VERSION_ETAT:
                return etat
        except (OSError, ValueError):
            pass
        return moteur.etat_initial()

    def _sauver(self):
        os.makedirs(self.dossier_donnees, exist_ok=True)
        tmp = self.fichier_etat + ".tmp"
        with open(tmp, "w", encoding="utf-8") as f:
            json.dump(self.etat, f, ensure_ascii=False)
        os.replace(tmp, self.fichier_etat)

    def vue(self):
        """Ce que reçoivent les pages : état + conducteur + heure du serveur."""
        return {
            "etat": self.etat,
            "conducteur": self.conducteur,
            "equipes": {**self.equipes, **self.etat.get("noms", {})},
            "scores": moteur.calculer_scores(self.etat),
            "finale": moteur.finale_vue(self.etat),
            "serveur_ms": maintenant_ms(),
            "version": self.version,
        }

    def agir(self, action):
        with self.verrou:
            if action.get("type") == "recharger_contenu":
                self._charger_contenu()   # contenu invalide : l'erreur remonte, rien ne change
                moteur.recaler(self.etat, self.conducteur)
                self._sauver()
                self.version += 1
                self.verrou.notify_all()
                return self.vue()
            if action.get("type") == "renommer":   # renommer une équipe en direct (vide = nom d'origine)
                if action.get("equipe") not in ("rouge", "turquoise"):
                    raise ValueError("équipe inconnue")
                nom = str(action.get("nom", "")).strip()[:24]
                noms = dict(self.etat.get("noms", {}))
                if nom and nom != self.equipes[action["equipe"]]:
                    noms[action["equipe"]] = nom
                else:
                    noms.pop(action["equipe"], None)
                self.etat = {**self.etat, "noms": noms}
            else:
                noms = self.etat.get("noms")
                self.etat = moteur.appliquer(self.etat, action, self.conducteur, maintenant_ms())
                if noms and action.get("type") != "raz":
                    self.etat["noms"] = noms
            self._sauver()
            self.version += 1
            self.verrou.notify_all()
            return self.vue()


def fabrique_handler(regie, port):
    class Handler(BaseHTTPRequestHandler):
        protocol_version = "HTTP/1.1"

        def log_message(self, *a):
            pass

        def _json(self, obj, code=200):
            data = json.dumps(obj, ensure_ascii=False).encode("utf-8")
            self.send_response(code)
            self.send_header("Content-Type", "application/json; charset=utf-8")
            self.send_header("Content-Length", str(len(data)))
            self.send_header("Cache-Control", "no-store")
            self.end_headers()
            self.wfile.write(data)

        def _fichier(self, base, rel):
            chemin = os.path.normpath(os.path.join(base, rel))
            if not chemin.startswith(os.path.normpath(base)) or not os.path.isfile(chemin):
                self.send_error(404)
                return
            ctype = mimetypes.guess_type(chemin)[0] or "application/octet-stream"
            if ctype.startswith("text/") or ctype in ("application/javascript", "application/json"):
                ctype += "; charset=utf-8"
            with open(chemin, "rb") as f:
                data = f.read()
            self.send_response(200)
            self.send_header("Content-Type", ctype)
            self.send_header("Content-Length", str(len(data)))
            self.send_header("Cache-Control", "no-cache")
            self.end_headers()
            self.wfile.write(data)

        def do_GET(self):
            chemin = unquote(urlparse(self.path).path)
            if chemin in ("/", ""):
                self.send_response(302)
                self.send_header("Location", "/tv/")
                self.send_header("Content-Length", "0")
                self.end_headers()
            elif chemin == "/favicon.ico":
                self.send_response(204)
                self.send_header("Content-Length", "0")
                self.end_headers()
            elif chemin == "/api/etat":
                self._json(regie.vue())
            elif chemin == "/api/info":
                ip = adresse_reseau()
                self._json({"port": port, "telecommande": "http://%s:%d/telecommande/" % (ip, port)})
            elif chemin == "/api/sons":
                # fichiers déposés dans assets/sons/ : ils remplacent les sons de synthèse de même nom
                dossier = os.path.join(RACINE_PROJET, "assets", "sons")
                fichiers = sorted(os.listdir(dossier)) if os.path.isdir(dossier) else []
                self._json({os.path.splitext(f)[0]: "sons/" + f for f in fichiers if f.lower().endswith((".mp3", ".wav", ".ogg"))})
            elif chemin == "/api/flux":
                self._flux()
            elif chemin.startswith("/assets/"):
                self._fichier(os.path.join(RACINE_PROJET, "assets"), chemin[len("/assets/"):])
            elif chemin.startswith("/contenu/") and regie.dossier_contenu:
                self._fichier(regie.dossier_contenu, chemin[len("/contenu/"):])
            else:
                rel = chemin.lstrip("/")
                if rel.endswith("/") or rel == "":
                    rel += "index.html"
                if rel in ("tv", "telecommande"):
                    rel += "/index.html"
                self._fichier(RACINE_APP, rel)

        def do_POST(self):
            if urlparse(self.path).path != "/api/action":
                self.send_error(404)
                return
            n = int(self.headers.get("Content-Length") or 0)
            try:
                action = json.loads(self.rfile.read(n) or b"{}")
                self._json(regie.agir(action))
            except (ValueError, KeyError, TypeError, cont.ContenuErreur) as e:
                self._json({"erreur": str(e)}, 400)

        def _flux(self):
            self.send_response(200)
            self.send_header("Content-Type", "text/event-stream")
            self.send_header("Cache-Control", "no-store")
            self.send_header("Connection", "keep-alive")
            self.end_headers()
            vu = -1
            try:
                while True:
                    with regie.verrou:
                        if regie.version == vu:
                            regie.verrou.wait(timeout=15)
                        courant = regie.version
                        vue = regie.vue() if courant != vu else None
                    if vue is None:
                        self.wfile.write(b": ping\n\n")
                    else:
                        vu = courant
                        self.wfile.write(b"data: " + json.dumps(vue, ensure_ascii=False).encode("utf-8") + b"\n\n")
                    self.wfile.flush()
            except (BrokenPipeError, ConnectionError, OSError):
                pass

    return Handler


class Serveur(ThreadingHTTPServer):
    def handle_error(self, request, client_address):
        if not isinstance(sys.exc_info()[1], ConnectionError):   # une page fermée en cours de route n'est pas une erreur
            super().handle_error(request, client_address)


DOSSIER_CONTENU = os.path.join(RACINE_PROJET, "contenu")
DOSSIER_EXEMPLE = os.path.join(DOSSIER_CONTENU, "exemple")   # l'émission d'exemple (2 éléments par séquence)


def creer_serveur(port=8080, dossier_donnees=None, dossier_contenu=None, hote="0.0.0.0"):
    dossier_donnees = dossier_donnees or os.path.join(RACINE_APP, "donnees")
    regie = Regie(dossier_donnees, dossier_contenu)
    srv = Serveur((hote, port), fabrique_handler(regie, port))
    srv.daemon_threads = True
    return srv, regie


def main():
    if hasattr(sys.stdout, "reconfigure"):
        sys.stdout.reconfigure(encoding="utf-8", errors="replace")
    ap = argparse.ArgumentParser(description="Régie PUGET TV SHOW")
    ap.add_argument("--port", type=int, default=8080)
    ap.add_argument("--donnees", help="dossier de l'état sauvegardé")
    ap.add_argument("--contenu", help="dossier du contenu (défaut : contenu/)")
    ap.add_argument("--exemple", action="store_true", help="joue l'émission d'exemple (contenu/exemple/)")
    ap.add_argument("--repartir-de-zero", action="store_true", help="oublie l'état sauvegardé")
    a = ap.parse_args()
    try:
        srv, regie = creer_serveur(a.port, a.donnees, a.contenu or (DOSSIER_EXEMPLE if a.exemple else DOSSIER_CONTENU))
    except cont.ContenuErreur as e:
        print("Le contenu n'est pas valide :")
        for m in e.messages:
            print("  -", m)
        sys.exit(1)
    if a.repartir_de_zero:
        regie.etat = moteur.etat_initial()
        regie._sauver()
    ip = adresse_reseau()
    print("=" * 60)
    print(" PUGET TV SHOW — régie démarrée")
    print("  Sur la TV (ce PC)  : http://localhost:%d/tv/" % a.port)
    print("  Télécommande (téléphone, même Wi-Fi) :")
    print("      http://%s:%d/telecommande/" % (ip, a.port))
    print(" Ctrl+C pour arrêter.")
    print("=" * 60, flush=True)
    try:
        srv.serve_forever()
    except KeyboardInterrupt:
        pass


if __name__ == "__main__":
    main()
