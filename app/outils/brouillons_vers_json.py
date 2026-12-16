"""Convertit les brouillons Markdown (contenu/brouillons/*.md) en JSON de la régie (contenu/*.json).

  python app/outils/brouillons_vers_json.py            écrit contenu/0X-*.json, emission.json et A-PRODUIRE.md
  python app/outils/brouillons_vers_json.py --verifier  ne fait que vérifier (validateur + comptage)

Les brouillons restent la source de vérité : ce script ne les modifie jamais.
Règles de conversion (voir contenu/README.md) :
- éléments classés par niveau de difficulté croissant (tri stable : l'ordre du brouillon départage) ;
- éléments « de réserve » en fin de séquence, marqués "reserve": true ;
- marques ⚠️ conservées dans le champ "verif" ;
- images et sons : chemins prévus sous assets/ (ils n'existent pas encore : l'application affiche un repère).
"""
import json
import os
import re
import sys
import unicodedata

ICI = os.path.dirname(os.path.abspath(__file__))
RACINE = os.path.dirname(os.path.dirname(ICI))
BROUILLONS = os.path.join(RACINE, "contenu", "brouillons")
SORTIE = os.path.join(RACINE, "contenu")
EXEMPLE = os.path.join(SORTIE, "exemple")
sys.path.insert(0, os.path.dirname(ICI))
import contenu as cont  # noqa: E402


# ------------------------------------------------------------------ lecture des tableaux Markdown
def propre(s):
    return re.sub(r"\s+", " ", s.replace("**", "").replace("*", "")).strip()


def cellules(ligne):
    return [c.strip() for c in ligne.strip().strip("|").split("|")]


def lire(nom):
    """Rend la liste des tableaux : {h2, h3, h4, lignes: [dict]}."""
    with open(os.path.join(BROUILLONS, nom), encoding="utf-8") as f:
        lignes = f.read().splitlines()
    h = {2: "", 3: "", 4: ""}
    res, i = [], 0
    while i < len(lignes):
        l = lignes[i]
        m = re.match(r"^(#{2,4}) (.*)", l)
        if m:
            n = len(m.group(1))
            h[n] = m.group(2).strip()
            for k in range(n + 1, 5):
                h[k] = ""
        elif l.startswith("|") and i + 1 < len(lignes) and re.match(r"^\|[\s:|-]+\|?$", lignes[i + 1]):
            tete = [propre(c) for c in cellules(l)]
            i += 2
            rows = []
            while i < len(lignes) and lignes[i].startswith("|"):
                c = cellules(lignes[i])
                rows.append(dict(zip(tete, c)))
                i += 1
            res.append({"h2": h[2], "h3": h[3], "h4": h[4], "lignes": rows})
            continue
        i += 1
    return res


def section(tabs, debut):
    return [t for t in tabs if t["h2"].startswith(debut)]


# ------------------------------------------------------------------ petits outils
def slug(t):
    t = unicodedata.normalize("NFD", t.lower())
    t = "".join(c for c in t if unicodedata.category(c) != "Mn")
    return re.sub(r"[^a-z0-9]+", "-", t).strip("-")[:40]


def niveau(r):
    m = re.match(r"\d", r.get("Niv", "") or "")
    return int(m.group()) if m else 2


def trier(items):
    """Tri stable par niveau croissant ; les éléments de réserve à la fin."""
    items = sorted(items, key=lambda x: x[0])
    princ = [e for _, e in items if not e.get("reserve")]
    res = [e for _, e in items if e.get("reserve")]
    return princ + res


def verif(r, force=False):
    v = r.get("Vérif", "")
    return propre(v) if ("⚠" in v or force) else None


def base(r, idcol="ID"):
    d = {"id": propre(r[idcol])}
    n = niveau(r)
    d["niv"] = n
    return d


def avec_verif(d, r, force=False):
    v = verif(r, force)
    if v:
        if force and "⚠" not in v:
            v = "⚠️ à revérifier : " + v.lstrip("✅ ")
        rev = d.get("revelation", "")
        if v == "⚠️" and "⚠" in rev:     # le détail du ⚠ est dans la révélation : on l'en sort
            i = rev.index("⚠")
            v, d["revelation"] = rev[i:].strip(), rev[:i].strip()
        d["verif"] = v
    return d


def nombre(txt):
    """'68 000 000' -> 68000000 ; '1,4' -> 1.4 ; '8 milliards' -> 8e9."""
    t = txt.replace(" ", " ").replace(" ", " ")
    m = re.search(r"(\d[\d ]*(?:,\d+)?)\s*(millions?|milliards?)?", t)
    if not m:
        raise ValueError(txt)
    v = float(m.group(1).replace(" ", "").replace(",", "."))
    if m.group(2):
        v *= 1e9 if m.group(2).startswith("milliard") else 1e6
    v = round(v, 6)
    return int(v) if v == int(v) else v


def unite_de(txt):
    t = txt.replace(" ", " ").replace(" ", " ")
    m = re.search(r"\d[\d ]*(?:,\d+)?\s*(?:millions?|milliards?)?\s*(.*)$", t)
    return (m.group(1) if m else "").replace("de dollars", "dollars").strip()


def manquants(items, cle):
    return items


# ------------------------------------------------------------------ univers 1 : cinéma
def cinema():
    t = lire("cinema.md")
    seqs = {}
    # 1.1
    items = []
    for tab in section(t, "1.1"):
        for r in tab["lignes"]:
            rep = propre(r["Réponse"])
            lettre = rep[0]
            d = base(r)
            d.update(question=propre(r["Question"]), reponses=[propre(r[c]) for c in "ABCD"],
                     bonne="ABCD".index(lettre), revelation=propre(r["Révélation"]))
            items.append((niveau(r), avec_verif(d, r)))
    seqs["1.1"] = trier(items)
    # 1.2
    items = []
    for tab in section(t, "1.2"):
        for r in tab["lignes"]:
            d = base(r)
            d.update(question=propre(r["Question"]), reponse=propre(r["Réponse"]),
                     revelation=propre(r["Révélation"]))
            var = [propre(x) for x in r["Variantes acceptées"].split(",") if propre(x)]
            if var:
                d["variantes"] = var
            items.append((niveau(r), avec_verif(d, r)))
    seqs["1.2"] = trier(items)
    # 1.3 : bloc A puis bloc B, sans mélange
    out = []
    for tab in section(t, "1.3"):
        bloc = "Années 70-80-90" if "Bloc A" in tab["h3"] else "Années 2000-2010-2020"
        items = []
        for r in tab["lignes"]:
            d = base(r)
            d.update(epoque=propre(r["Époque"]), bloc=bloc, question=propre(r["Question"]),
                     reponse=propre(r["Réponse"]), revelation=propre(r["Révélation"]))
            items.append((niveau(r), avec_verif(d, r)))
        out += trier(items)
    seqs["1.3"] = out
    # 1.4 : films puis phrases, en alternance pour que chaque équipe fasse les deux
    films, phrases = [], []
    for tab in section(t, "1.4"):
        for r in tab["lignes"]:
            d = base(r)
            if "Phrase" in r:
                d.update(genre="phrase culte", element="%s — %s" % (re.sub(r"\s*\(réserve\)", "", propre(r["Phrase"])), propre(r["Œuvre"])),
                         revelation=propre(r["Révélation"]))
                if "(réserve)" in r["Phrase"]:
                    d["reserve"] = True
                phrases.append((niveau(r), avec_verif(d, r)))
            else:
                d.update(genre="film ou série", element=re.sub(r"\s*\(réserve\)", "", propre(r["Élément"])),
                         indice=propre(r["Pourquoi c'est jouable"]))
                if "(réserve)" in r["Élément"]:
                    d["reserve"] = True
                films.append((niveau(r), avec_verif(d, r)))
    f, p = trier(films), trier(phrases)
    fp = [e for e in f if not e.get("reserve")]
    pp = [e for e in p if not e.get("reserve")]
    ordre = []
    for k in range(0, max(len(fp), len(pp)), 2):
        ordre += fp[k:k + 2] + pp[k:k + 2]
    ordre += [e for e in f if e.get("reserve")] + [e for e in p if e.get("reserve")]
    seqs["1.4"] = ordre
    return seqs


# ------------------------------------------------------------------ univers 2 : burger quiz
def burger():
    t = lire("burger-quiz.md")
    seqs = {}
    items = []
    for tab in section(t, "2.1"):
        for r in tab["lignes"]:
            d = base(r)
            sujet = propre(r["Sujet annoncé"])
            if "(réserve)" in sujet:
                d["reserve"] = True
                sujet = sujet.replace("(réserve)", "").strip()
            d["sujet"] = sujet
            d["exemples"] = [propre(x) for x in r["Exemples de bonnes réponses"].split(",")]
            items.append((niveau(r), avec_verif(d, r)))
    seqs["2.1"] = trier(items)
    items = []
    for tab in section(t, "2.2"):
        for r in tab["lignes"]:
            d = base(r)
            props = [propre(x) for x in r["Propositions"].split("·")]
            d.update(question=propre(r["Question"]), propositions=props, contestation=propre(r.get("Contestation (mauvaise foi)", r.get("Contestation", ""))))
            if not d["contestation"]:
                del d["contestation"]
            if "Bonne réponse" in r and "toute" not in tab["h3"].lower():
                rep = propre(r["Bonne réponse"])
                d["reponse"] = rep
                d["revelation"] = propre(r["Révélation"])
                if tab["h3"].startswith("Aucune"):
                    d["bonne"] = "aucune"
            else:   # toutes les propositions sont bonnes
                rev = r["Révélation"]
                m = re.match(r"\*\*(.+?)\*\*\s*(.*)", rev)
                d["reponse"] = propre(m.group(1))
                d["bonne"] = "plusieurs"
                reste = propre(m.group(2)).strip("()").strip()
                if reste:
                    d["revelation"] = reste
            items.append((niveau(r), avec_verif(d, r)))
    seqs["2.2"] = trier(items)
    items = []
    NOMS = {"B23-01": "marche-de-noel", "B23-02": "salon-de-noel", "B23-03": "banquet-gaulois", "B23-04": "cantina-espace",
            "B23-05": "qg-super-heros", "B23-06": "port-saint-tropez", "B23-07": "foret-reves-bleus", "B23-08": "rue-de-dijon"}
    for tab in section(t, "2.3"):
        for r in tab["lignes"]:
            d = base(r)
            qs = []
            for k in (1, 2, 3):
                q, a = propre(r["Question %d → réponse" % k]).split(" → ")
                qs.append({"question": q.strip(), "reponse": a.strip()})
            d.update(image="images/2.3-%s.png" % NOMS[d["id"]], brief=propre(r["Image à produire (brief)"]), questions=qs)
            items.append((niveau(r), avec_verif(d, r)))
    seqs["2.3"] = trier(items)
    return seqs


# ------------------------------------------------------------------ univers 3 : références
def references():
    t = lire("references.md")
    seqs = {}
    modes = ["Solo", "Duo", "Génération opposée"]
    par_mode = {m: [] for m in modes}
    res_mode = {m: [] for m in modes}
    for tab in section(t, "3.1"):
        mode = next(m for m in modes if m.split()[0].lower() in (tab["h3"] + " " + tab["h4"]).lower())
        reserve = "réserve" in (tab["h3"] + tab["h4"]).lower()
        for r in tab["lignes"]:
            d = base(r)
            d["mode"] = mode
            support = propre(r["Support"])
            question = propre(r["Question / consigne"] if "Question / consigne" in r else r["Question"])
            slogan = "logan" in support or support == "Extrait de pub"
            if slogan:
                d.update(forme="slogan", slogan=question)
            else:
                d.update(forme="image", question=question, image="images/3.1-%s-%s.png" % (d["id"].lower(), slug(propre(r["Réponse"]))))
            d["support"] = support
            d["reponse"] = propre(r["Réponse"])
            d["revelation"] = propre(r["Révélation"])
            if mode == "Génération opposée":
                ep = propre(r["Époque visée"])
                m = re.match(r"(.*?)\s*\((ancien|jeune)\)", ep)
                d["epoque"] = m.group(1) if m else ep
                if m:
                    d["cible"] = m.group(2)
                d["points"] = 4
            if reserve:
                d["reserve"] = True
            (res_mode if reserve else par_mode)[mode].append((niveau(r), avec_verif(d, r)))
    out = []
    for m in modes:
        out += trier(par_mode[m])
    for m in modes:
        out += trier(res_mode[m])
    seqs["3.1"] = out
    # 3.2 : 4 passages de 10 cartes (2 mime, 2 dessin), niveaux répartis à parts égales
    cartes = {"Mime": [], "Dessin": []}
    for tab in section(t, "3.2"):
        mode = "Mime" if "Mime (" in tab["h3"] else "Dessin"
        for r in tab["lignes"]:
            cartes[mode].append((niveau(r), propre(r["Carte"])))
    mains = {}
    for mode, lst in cartes.items():
        lst = sorted(lst, key=lambda x: x[0])
        mains[mode] = ([c for _, c in lst[0::2]], [c for _, c in lst[1::2]])
    seqs["3.2"] = [{"mode": "Mime", "cartes": mains["Mime"][0]}, {"mode": "Mime", "cartes": mains["Mime"][1]},
                   {"mode": "Dessin", "cartes": mains["Dessin"][0]}, {"mode": "Dessin", "cartes": mains["Dessin"][1]}]
    return seqs


# ------------------------------------------------------------------ univers 4 : culture
FORCE_VERIF = {"K41E-05", "K41P-23", "K43-60"}   # ⚠ listés dans « Points ⚠️ restants » du brouillon


def culture():
    t = lire("culture.md")
    seqs = {}
    est, pm, tl = [], [], []
    for tab in section(t, "4.1"):
        if "Estimation" in tab["h3"]:
            for r in tab["lignes"]:
                d = base(r)
                d.update(type="estimation", question=propre(r["Question"]), reponse=nombre(r["Réponse"]),
                         unite=propre(r["Unité"]), revelation=propre(r["Révélation (chute)"]))
                est.append((niveau(r), avec_verif(d, r, d["id"] in FORCE_VERIF)))
        elif "Plus ou moins" in tab["h3"]:
            for r in tab["lignes"]:
                if "gal" in r["Réponse"]:        # « égal » : la règle ne prévoit que plus ou moins (pièges facultatifs)
                    continue
                d = base(r)
                ch, val = propre(r["Chiffre annoncé"]), propre(r["Valeur réelle"])
                d.update(type="plusmoins", question=propre(r["Sujet"]), chiffre=nombre(ch), valeur=nombre(val),
                         reponse=propre(r["Réponse"]).lower(), unite=unite_de(ch), points=1, revelation=propre(r["Chute"]))
                if d["id"] == "K41P-16":      # 2 h / 3 h 14 : exprimé en minutes pour l'affichage
                    d.update(chiffre=120, valeur=194, unite="min")
                if d["id"] == "K41P-28":
                    d["unite"] = "$"
                pm.append((niveau(r), avec_verif(d, r, d["id"] in FORCE_VERIF)))
        elif "Timeline" in tab["h3"]:
            for r in tab["lignes"]:
                cartes = []
                for c in r["Cartes dans l'ordre (année)"].split(" · "):
                    m = re.match(r"^\d\.\s*(.*)\s\(([^()]*)\)\s*$", propre(c))
                    cartes.append({"texte": m.group(1).strip(), "annee": m.group(2).replace("≈ ", "vers ")})
                d = {"id": propre(r["Jeu"]), "type": "timeline", "titre": propre(r["Thème"]), "points": 1, "cartes": cartes}
                tl.append((0, avec_verif(d, r)))
    seqs["4.1"] = trier(est) + trier(pm) + trier(tl)
    seqs["4.2"] = []
    items = []
    for tab in section(t, "4.3"):
        for r in tab["lignes"]:
            d = base(r)
            d.update(question=propre(r["Question"]), reponse=propre(r["Réponse"]))
            items.append((niveau(r), avec_verif(d, r, d["id"] in FORCE_VERIF)))
    seqs["4.3"] = trier(items)
    return seqs


def dijon_mysteres():
    """Les 10 mystères de 4.2 (hors JSON : règle en attente, Q17) — pour A-PRODUIRE.md."""
    t = lire("culture.md")
    res = []
    for tab in section(t, "4.2"):
        for r in tab["lignes"]:
            res.append((propre(r["ID"]), propre(r["Mystère (réponse)"])))
    return res


# ------------------------------------------------------------------ univers 5 : musique
def musique():
    t = lire("musique.md")
    seqs = {}
    playlists = {}
    for tab in section(t, "5.1"):
        nom = tab["h3"].replace("Playlist ", "").strip()
        items = []
        for r in tab["lignes"]:
            idx = int(re.search(r"-(\d+)$", r["#"]).group(1))
            inter = propre(r["Artiste"])
            m = re.match(r"(.*?)\s*\((.*)\)\s*$", inter)
            d = {"id": propre(r["#"]), "src": "sons/extraits/%s-%s.mp3" % (nom, "%02d-%s" % (idx, slug(propre(r["Titre"])))),
                 "interprete": m.group(1) if m else inter, "titre": propre(r["Titre"])}
            if m:
                d["precision"] = m.group(2)
            a = re.match(r"\d{4}", propre(r["Année"]))
            if a:
                d["annee"] = int(a.group())
            d.update(partie=propre(r["Extrait suggéré"]), niv=niveau(r))
            items.append((niveau(r), avec_verif(d, r)))
        playlists[nom] = [e for _, e in sorted(items, key=lambda x: x[0])]
    seqs["5.1"] = [{"id": "A1", "equipe": "rouge", "extraits": playlists["A1"]},
                   {"id": "B1", "equipe": "turquoise", "extraits": playlists["B1"]},
                   {"id": "A2", "equipe": "rouge", "extraits": playlists["A2"]},
                   {"id": "B2", "equipe": "turquoise", "extraits": playlists["B2"]}]
    items = []
    for tab in section(t, "5.2"):
        for r in tab["lignes"]:
            d = base(r)
            sujet = propre(r["Sujet"])
            if "(réserve)" in sujet:
                d["reserve"] = True
                sujet = sujet.replace("(réserve)", "").strip()
            d["sujet"] = sujet
            ex = propre(r["Exemples de bonnes réponses"])
            if d["id"] == "M52-04":     # une virgule dans un titre
                d["exemples"] = ["Eye of the Tiger", "Le Lion est mort ce soir", "Les Sardines", "Le Loup, la Biche et le Chevalier"]
            else:
                d["exemples"] = [x.strip() for x in ex.split(",")]
            items.append((niveau(r), avec_verif(d, r)))
    seqs["5.2"] = trier(items)
    chans = []
    for tab in section(t, "5.3"):
        liste = 1 if "Liste 1" in tab["h3"] else 2
        items = []
        for r in tab["lignes"]:
            n = int(r["#"])
            a = re.match(r"\d{4}", propre(r["Année"]))
            titre = propre(r["Titre"])
            m = re.match(r"(.*?)\s*\((.*)\)\s*$", titre)
            d = {"id": "L%d-%02d" % (liste, n), "src": "sons/blindtest/L%d-%02d-%s.mp3" % (liste, n, slug(m.group(1) if m else titre)),
                 "interprete": propre(r["Interprète"]), "titre": m.group(1) if m else titre}
            if m:
                d["precision"] = m.group(2)
            d.update(liste=liste, partie=propre(r["Extrait suggéré"]), niv=niveau(r))
            if a:
                d["annee"] = int(a.group())
            items.append((niveau(r), avec_verif(d, r)))
        chans += [e for _, e in sorted(items, key=lambda x: x[0])]
    seqs["5.3"] = chans
    return seqs


# ------------------------------------------------------------------ assemblage
UNIVERS = [("01-cinema.json", cinema), ("02-burger-quiz.json", burger), ("03-references.json", references),
           ("04-culture.json", culture), ("05-musique.json", musique)]


def construire():
    """Rend {fichier: dict JSON} en reprenant titres, règles et points de l'émission d'exemple."""
    sortie = {}
    for fichier, f in UNIVERS:
        with open(os.path.join(EXEMPLE, fichier), encoding="utf-8") as fh:
            modele = json.load(fh)
        items = f()
        for s in modele["sequences"]:
            s["items"] = items[s["id"]]
            if s["type"] == "blindtest":
                s["duree_extrait"] = 30
                s["liste_taille"] = 10
            if s["type"] == "a_definir":
                s["note"] = "Règle en attente de Kinder (Q17). Les 10 mystères proposés sont dans contenu/brouillons/culture.md."
        sortie[fichier] = modele
    with open(os.path.join(EXEMPLE, "emission.json"), encoding="utf-8") as fh:
        em = json.load(fh)
    em.pop("exemple", None)
    sortie["emission.json"] = em
    return sortie


def ecrire_json(sortie):
    for nom, doc in sortie.items():
        with open(os.path.join(SORTIE, nom), "w", encoding="utf-8", newline="\n") as f:
            json.dump(doc, f, ensure_ascii=False, indent=1)
            f.write("\n")


def manquants_assets():
    """Fichiers cités par le contenu mais absents d'assets/, regroupés par séquence."""
    c = cont.charger(SORTIE)
    racine = os.path.join(RACINE, "assets")
    res = []
    for u in c["univers"]:
        for s in u["sequences"]:
            for rel in cont.fichiers_references({"univers": [{"sequences": [s]}]}):
                if not os.path.isfile(os.path.join(racine, rel)):
                    res.append((s["id"], s["titre"], rel))
    return res


def a_produire(sortie):
    """Écrit contenu/A-PRODUIRE.md : tout ce que le contenu cite et qui n'existe pas encore + les ⚠ à lever."""
    L = ["# À produire — fichiers cités par le contenu et pas encore là",
         "",
         "> Fichier **généré** par `app/outils/brouillons_vers_json.py` (ne pas modifier à la main : relancer le script).",
         "> Tous les chemins sont relatifs à `assets/` (à la racine du projet). Tant qu'un fichier manque, la TV affiche un repère",
         "> « 🖼️ Image à venir » ou « 🎵 Extrait à venir » : l'émission se déroule quand même.",
         "> Formats acceptés : images svg/png/jpg ; sons mp3/wav/ogg. Droits à vérifier pour tout extrait musical.", ""]
    absents = manquants_assets()
    L += ["**Total : %d fichiers cités, tous absents** (images : %d, sons : %d)." % (
        len(absents),
        len([a for a in absents if not a[2].startswith("sons/")]), len([a for a in absents if a[2].startswith("sons/")])), ""]
    docs = {}
    for fichier, doc in sortie.items():
        if fichier == "emission.json":
            continue
        for sq in doc["sequences"]:
            docs[sq["id"]] = sq
    L += ["## Images — 2.3 « Ouvrez bien les yeux ! » (8 images chargées, 3 questions chacune)", "",
          "Image très chargée affichée 10 s. **Les réponses valent pour l'image réalisée d'après ce brief** : si l'image change, ajuster les questions. Pastiches = clins d'œil, pas de reproduction de personnages protégés.", "",
          "| Fichier | Brief | Niv |", "|---|---|---|"]
    for it in docs["2.3"]["items"]:
        L.append("| `%s` | %s | %d |" % (it["image"], it["brief"], it["niv"]))
    L += ["", "## Images — 3.1 « Références au buzzer » (références en image)", "",
          "| Fichier | Support prévu | Réponse | Mode |", "|---|---|---|---|"]
    for it in docs["3.1"]["items"]:
        if it["forme"] == "image":
            L.append("| `%s` | %s | %s | %s%s |" % (it["image"], it["support"], it["reponse"], it["mode"], " (réserve)" if it.get("reserve") else ""))
    L += ["", "> Trois références sont à l'origine un **extrait sonore ou un générique** (R31-S6, R32-D3, R33-8) : le format `reference` ne sait afficher qu'une image ou un slogan. Une image (logo, titre, capture) suffit pour jouer ; un vrai extrait audio demanderait une évolution de l'application.", "",
          "## Photos — 4.2 « Référence de Dijon » (règle en attente, Q17)", "",
          "La séquence est de type `a_definir` : **aucun élément dans le JSON**. Les mystères proposés (dézoom en 3 étapes, 💡 non validé) restent dans `contenu/brouillons/culture.md` ; photos à trouver ou à faire une fois la règle figée :", ""]
    for i, nom in dijon_mysteres():
        L.append("- %s — %s (3 photos : `images/4.2-%s-1.jpg`, `-2.jpg`, `-3.jpg`)" % (i, nom, i.lower()))
    L += ["", "## Extraits musicaux — 5.1 « Quiz musical » (4 playlists de 8, extraits de 5 à 10 s)", "",
          "Minutages à relever sur le fichier retenu ; « partie suggérée » = quel moment couper.", "",
          "| Fichier | Interprète — titre | Partie suggérée |", "|---|---|---|"]
    for pl in docs["5.1"]["items"]:
        for x in pl["extraits"]:
            L.append("| `%s` | %s — %s | %s |" % (x["src"], x["interprete"], x["titre"], x["partie"]))
    L += ["", "## Extraits musicaux — 5.3 « Blind-test mémoire » (2 listes de 10, 30 s par chanson)", "",
          "| Fichier | Interprète — titre | Partie suggérée |", "|---|---|---|"]
    for x in docs["5.3"]["items"]:
        L.append("| `%s` | %s — %s | %s |" % (x["src"], x["interprete"], x["titre"], x["partie"]))
    L += ["", "## Cartes d'époque et affiches", "",
          "- **Cartes d'époque** (1.3 et 3.1 mode « génération opposée ») : ce sont des textes affichés par l'application (« 1975 », « Années 70-80 »…). **Aucun fichier à produire** ; si Kinder veut de vrais visuels d'époque (affiches, pochettes), c'est une décision à prendre.",
          "- **Affiches** de films : aucune n'est citée par le contenu actuel.", ""]
    L += ["## Marques ⚠️ restantes (à lever avant de jouer)", "",
          "Conservées dans le champ `verif` des éléments JSON ; texte repris tel quel des brouillons.", "",
          "| Séquence | Élément | Point à vérifier |", "|---|---|---|"]
    def parcourir(sq):
        for it in sq["items"]:
            if "verif" in it:
                yield it.get("id", "?"), it["verif"], it.get("question") or it.get("sujet") or it.get("titre", "")
            for x in it.get("extraits", []):
                if "verif" in x:
                    yield x["id"], x["verif"], x["titre"]
    for sid in sorted(docs, key=lambda k: [int(p) for p in k.split(".")]):
        for i, v, t in parcourir(docs[sid]):
            L.append("| %s | %s — %s | %s |" % (sid, i, str(t)[:60], v))
    L += ["", "Et : **R33-x** (3.1, génération opposée) : l'époque visée est indicative, à confirmer avec le barème (bonus ❓)."]
    L += ["", "## Ce qui n'est pas dans le JSON, volontairement", "",
          "- **4.2 Dijon** : 0 élément (type `a_definir`, règle en attente de Kinder, Q17) ; 10 mystères proposés dans le brouillon.",
          "- **K41P-19 et K41P-20** (Plus ou moins, réponse « égal », pièges facultatifs) : le format n'accepte que « plus » ou « moins ». Restent dans le brouillon.",
          "- **3.2 Mime-dessin** : les 40 cartes sont réparties en 4 passages de 10 (2 mime, 2 dessin), niveaux à parts égales ; chaque passage se joue 60 s.",
          "- **Éléments de réserve** (1.4, 2.1, 3.1, 5.2) : présents, marqués `\"reserve\": true`, placés en fin de séquence.", ""]
    with open(os.path.join(SORTIE, "A-PRODUIRE.md"), "w", encoding="utf-8", newline="\n") as f:
        f.write("\n".join(L))


def main():
    sortie = construire()
    if "--verifier" not in sys.argv:
        ecrire_json(sortie)
    c = cont.charger(SORTIE)
    if "--verifier" not in sys.argv:
        a_produire(sortie)
    for u in c["univers"]:
        for s in u["sequences"]:
            print("%s %-45s %-13s %3d éléments" % (s["id"], s["titre"], s["type"], len(s["items"])))


if __name__ == "__main__":
    if hasattr(sys.stdout, "reconfigure"):
        sys.stdout.reconfigure(encoding="utf-8")
    main()
