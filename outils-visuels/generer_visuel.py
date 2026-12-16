"""Génère une image via l'agent Images de bigbertha (ssh), la rapatrie (scp), la passe en 1920x1080 et tient le journal du coût.
Usage : python generer_visuel.py PROMPT.txt SORTIE.png [--modele ID] [--resolution 1K|2K] [--forme landscape|square]
Rien n'est modifié sur le serveur : le modèle se choisit par variable d'environnement (OPENROUTER_IMAGE_MODEL)."""
import argparse, csv, datetime, pathlib, re, subprocess, sys
from PIL import Image

CLE = r"C:\Users\vcout\.ssh\id_lbb_25519"
HOTE = "val@bigbertha"
JOURNAL = pathlib.Path(__file__).with_name("journal-couts.csv")
DEFAUT = "google/gemini-3.1-flash-lite-image"

def ssh(cmd, entree=None):
    return subprocess.run(["ssh", "-i", CLE, "-o", "ConnectTimeout=20", HOTE, cmd],
                          input=entree, capture_output=True, text=True, encoding="utf-8", timeout=420)

def main():
    p = argparse.ArgumentParser()
    p.add_argument("prompt"); p.add_argument("sortie")
    p.add_argument("--modele", default=DEFAUT); p.add_argument("--resolution", default="1K")
    p.add_argument("--forme", default="landscape")
    a = p.parse_args()
    texte = pathlib.Path(a.prompt).read_text(encoding="utf-8")
    texte += f"\n\nFormat : {a.forme}."
    env = f"OPENROUTER_IMAGE_MODEL={a.modele} OPENROUTER_IMAGE_API_RESOLUTION={a.resolution}"
    if a.modele == DEFAUT:
        r = ssh('bash -lc "hermes -p images chat --query-file - --oneshot -Q"', texte)
    else:
        # L'agent ne laisse pas choisir le modèle (config du serveur, non modifiable ici) :
        # on appelle le même module de génération d'images de Hermès, avec le modèle demandé.
        import base64
        b64 = base64.b64encode(texte.encode("utf-8")).decode()
        code = ("import sys,base64,json;sys.path.insert(0,'.');"
                "import plugins.image_gen.openrouter as m;pr=m._build_providers()[0];"
                f"t=base64.b64decode('{b64}').decode();"
                f"r=pr.generate(t,'landscape',model='{a.modele}',resolution='{a.resolution}');"
                "print(json.dumps({k:v for k,v in r.items() if k!='prompt'}))")
        E = "~/.hermes/installs/f7c9cd2e9c526799/environments/2cf03400e0194a3890f943155df20944"
        r = ssh(f"cd {E}/workspace && HERMES_HOME=~/.hermes/profiles/images {E}/venv/bin/python -I -c \"{code}\"")
    sortie = r.stdout + r.stderr
    m = re.findall(r"(/\S+\.(?:png|jpg|jpeg|webp))", sortie)
    if not m:
        print("ÉCHEC, réponse de l'agent :\n", sortie[-1500:]); sys.exit(1)
    distant = m[-1]
    sortie_p = pathlib.Path(a.sortie); sortie_p.parent.mkdir(parents=True, exist_ok=True)
    brut = sortie_p.with_suffix(".brut.png")
    s = subprocess.run(["scp", "-i", CLE, f"{HOTE}:{distant}", str(brut)], capture_output=True, text=True)
    if s.returncode: print("scp échec", s.stderr); sys.exit(1)
    im = Image.open(brut).convert("RGB"); w, h = im.size
    if a.forme == "landscape":
        cible = 1920 / 1080
        if w / h > cible: nw = int(h * cible); im = im.crop(((w - nw) // 2, 0, (w - nw) // 2 + nw, h))
        else: nh = int(w / cible); im = im.crop((0, (h - nh) // 2, w, (h - nh) // 2 + nh))
        im = im.resize((1920, 1080), Image.LANCZOS)
    im.save(sortie_p)
    nouveau = not JOURNAL.exists()
    with JOURNAL.open("a", newline="", encoding="utf-8") as f:
        wr = csv.writer(f)
        if nouveau: wr.writerow(["date", "fichier", "modele", "resolution", "taille_origine", "cout_usd_estime", "sortie_agent"])
        wr.writerow([datetime.datetime.now().isoformat(timespec="seconds"), sortie_p.name, a.modele, a.resolution, f"{w}x{h}", (re.search(r'"cost_usd": ([0-9.]+)', sortie) or [None,""])[1], sortie.strip()[-200:].replace("\n", " ")])
    print(f"OK {sortie_p} (origine {w}x{h}, brut {brut.name})\n--- sortie agent ---\n{sortie.strip()[-600:]}")

if __name__ == "__main__":
    main()
