"""Conducteur : la liste ordonnée des écrans de l'émission, construite depuis le contenu."""

DUREES = {"liste30": 30, "relais": 90, "mime": 60, "quiz_musical": 60, "compteur": 60, "images": 10, "blindtest": 30, "timeline": 60}


def conducteur_de_base():
    """Conducteur minimal d'essai (tests du socle)."""
    return [
        {"id": "lancement", "kind": "lancement", "titre": "Lancement", "phases": 1},
        {"id": "essai-1", "kind": "essai", "titre": "Écran d'essai 1", "phases": 1},
        {"id": "essai-2", "kind": "essai", "titre": "Écran d'essai 2", "phases": 1},
        {"id": "essai-3", "kind": "essai", "titre": "Écran d'essai 3", "phases": 1},
    ]


ALTERNE = {"qcm", "liste30", "mime", "images", "relais"}   # équipe qui joue : une sur deux


def _phases(kind, data):
    if kind in ("qcm", "ouverte", "pieges", "reference", "relais", "estimation", "plusmoins"):
        return 2
    if kind == "images":
        return 2 + 2 * len(data["questions"])
    if kind == "timeline":
        return 1 + len(data["cartes"])
    if kind == "blindtest":
        return 2 + len(data["chansons"])
    return 1


def construire(contenu):
    emission = contenu["emission"]
    etapes = [{"id": "lancement", "kind": "lancement", "titre": "Lancement", "phases": 1,
               "data": {"titre": emission["titre"], "equipes": emission["equipes"]}}]
    for u in contenu["univers"]:
        etapes.append({"id": "univers-" + u["id"], "kind": "univers", "titre": "Univers %s" % u["titre"], "phases": 1,
                       "univers": u["id"], "data": {"titre": u["titre"], "duree_min": u.get("duree_min")}})
        for s in u["sequences"]:
            base = {"univers": u["id"], "seq": s["id"], "points": s.get("points", 1)}
            etapes.append(dict(base, id="seq-" + s["id"], kind="sequence", titre="%s %s" % (s["id"], s["titre"]), phases=1,
                               data={"id": s["id"], "titre": s["titre"], "regle": s.get("regle", ""),
                                     "a_definir": s["type"] == "a_definir"}))
            if s["type"] == "a_definir":
                continue
            items = s["items"]
            if s["type"] == "compteur":   # tout le quiz tient sur un seul écran
                etapes.append(dict(base, id=s["id"] + "-jeu", kind="compteur", titre="%s — quiz à compteur" % s["id"], phases=1,
                                   duree=s.get("duree", DUREES["compteur"]), data={"questions": items}))
                continue
            if s["type"] == "blindtest":
                taille = s.get("liste_taille") or len(items) or 1   # « liste_taille » : une écoute par liste de N chansons
                listes = [items[i:i + taille] for i in range(0, len(items), taille)] or [[]]
                for k, chansons in enumerate(listes, 1):
                    data = {"chansons": chansons, "duree_extrait": s.get("duree_extrait", DUREES["blindtest"])}
                    etapes.append(dict(base, id=s["id"] + "-jeu" + ("" if k == 1 else "-%d" % k), kind="blindtest",
                                       titre="%s — blind-test%s" % (s["id"], " (liste %d)" % k if len(listes) > 1 else ""),
                                       phases=_phases("blindtest", data), duree=data["duree_extrait"], data=data))
                continue
            for n, el in enumerate(items, 1):
                kind = el.get("type", s["type"])
                data = dict(el)
                p = dict(base)
                p["points"] = el.get("points", base["points"])
                et = dict(p, id="%s-%d" % (s["id"], n), kind=kind, phases=_phases(kind, data), data=data,
                          titre="%s — %s %d/%d" % (s["id"], kind, n, len(items)))
                if kind in DUREES:
                    et["duree"] = s.get("duree", DUREES[kind])
                if kind in ALTERNE and "equipe" not in data:
                    data["equipe"] = ("rouge", "turquoise")[(n - 1) % 2]
                etapes.append(et)
        etapes.append({"id": "classement-" + u["id"], "kind": "classement", "titre": "Classement après %s" % u["titre"],
                       "phases": 1, "univers": u["id"], "data": {"titre": u["titre"]}})
    etapes.append({"id": "finale-intro", "kind": "finale_intro", "titre": "Grande finale — présentation", "phases": 1, "univers": "finale"})
    etapes.append({"id": "finale-jeu", "kind": "finale", "titre": "Grande finale — manches", "phases": 1, "univers": "finale"})
    etapes.append({"id": "finale-fin", "kind": "finale_fin", "titre": "Grande finale — résultat", "phases": 1, "univers": "finale"})
    etapes.append({"id": "cloture", "kind": "cloture", "titre": "Classement final", "phases": 1, "univers": "finale"})
    return etapes
