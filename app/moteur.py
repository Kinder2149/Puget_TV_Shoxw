"""Moteur de la régie : état de l'émission et actions (logique pure, sans réseau).

L'état est un simple dictionnaire JSON. `appliquer` reçoit l'état, une action
(dictionnaire) et le conducteur (liste d'étapes), et renvoie le nouvel état.
Le temps est injecté (`maintenant_ms`) pour que tout soit testable.
"""
import copy

import finale

VERSION_ETAT = 1


EQUIPES = ("rouge", "turquoise")
PLAFOND_BONUS = 2   # bonus ou malus du maître du jeu : 2 points au plus par univers et par équipe (D40)


def etat_initial():
    return {"version": VERSION_ETAT, "pos": {"etape": 0, "phase": 0}, "journal": []}


def calculer_scores(etat):
    """Totaux par équipe et par univers, déduits du journal des points."""
    total = {e: 0 for e in EQUIPES}
    par_univers = {}
    for j in etat.get("journal", []):
        total[j["equipe"]] += j["delta"]
        u = par_univers.setdefault(j["univers"], {e: 0 for e in EQUIPES})
        u[j["equipe"]] += j["delta"]
    return {"total": total, "par_univers": par_univers}


def _bonus_univers(etat, univers, equipe):
    return sum(j["delta"] for j in etat["journal"] if j["univers"] == univers and j["equipe"] == equipe and j["kind"] == "bonus")


def _ajouter_points(etat, conducteur, action, kind):
    equipe, delta = action["equipe"], int(action["delta"])
    if equipe not in EQUIPES:
        raise ValueError("équipe inconnue : %r" % equipe)
    if delta == 0:
        return
    e = _etape(conducteur, etat)
    univers = e.get("univers") or "lancement"
    if kind == "bonus" and abs(_bonus_univers(etat, univers, equipe) + delta) > PLAFOND_BONUS:
        raise ValueError("bonus/malus limité à %d points par univers" % PLAFOND_BONUS)
    etat["journal"].append({"univers": univers, "equipe": equipe, "delta": delta, "kind": kind, "etape": e["id"]})


def _etape(conducteur, etat):
    return conducteur[etat["pos"]["etape"]]


def _clamp_pos(etat, conducteur):
    n = len(conducteur)
    p = etat["pos"]
    p["etape"] = max(0, min(n - 1, int(p["etape"])))
    ph = conducteur[p["etape"]].get("phases", 1)
    p["phase"] = max(0, min(ph - 1, int(p["phase"])))


def recaler(etat, conducteur):
    """Remet la position dans les bornes (après un rechargement du contenu)."""
    _clamp_pos(etat, conducteur)


# ---------------------------------------------------------------- chronomètres
# etat["chronos"][clé] = {"total_ms", "restant_ms", "depuis"} ; clé = "<id d'étape>/<nom>".
# `depuis` = heure serveur (ms) du dernier démarrage, ou None si arrêté.

def _cle(etape, nom):
    return "%s/%s" % (etape["id"], nom)


def _chrono(etat, etape, nom):
    """Le chronomètre (créé à sa durée par défaut s'il n'existe pas encore)."""
    d = int(etape.get("duree", 60)) * 1000
    return etat.setdefault("chronos", {}).setdefault(_cle(etape, nom), {"total_ms": d, "restant_ms": d, "depuis": None})


def restant_ms(chrono, maintenant_ms):
    if chrono["depuis"] is None:
        return chrono["restant_ms"]
    return max(0, chrono["restant_ms"] - (maintenant_ms - chrono["depuis"]))


def _demarrer(c, now):
    if c["depuis"] is None and c["restant_ms"] > 0:
        c["depuis"] = now


def _arreter(c, now):
    c["restant_ms"] = restant_ms(c, now)
    c["depuis"] = None


def _arreter_tous(etat, now):
    for c in etat.get("chronos", {}).values():
        _arreter(c, now)


def _regler(c, duree_s):
    c["total_ms"] = c["restant_ms"] = int(duree_s * 1000)
    c["depuis"] = None


def _q43(etat, etape):
    return etat.setdefault("q43", {}).setdefault(etape["id"], {"main": None, "q": 0})


def _action_chrono(etat, action, conducteur, t, now):
    e = _etape(conducteur, etat)
    nom = action.get("nom", "principal")
    if t == "chrono_regler":
        _regler(_chrono(etat, e, nom), float(action["duree_s"]))
    elif t == "chrono_demarrer":
        _demarrer(_chrono(etat, e, nom), now)
    elif t == "chrono_arreter":
        _arreter(_chrono(etat, e, nom), now)
    elif t == "chrono_raz":
        c = _chrono(etat, e, nom)
        c["restant_ms"], c["depuis"] = c["total_ms"], None
    elif t == "compteur":
        c = etat.setdefault("compteurs", {})
        c[e["id"]] = max(0, c.get(e["id"], 0) + int(action["delta"]))
    elif t in ("q43_main", "q43_valider", "q43_passer", "q43_pause"):
        q = _q43(etat, e)
        chr_ = {eq: _chrono(etat, e, eq) for eq in EQUIPES}
        if t == "q43_main":
            _donner_main(q, chr_, action["equipe"], now)
        elif t == "q43_pause":
            for c in chr_.values():
                _arreter(c, now)
        elif t == "q43_passer":
            q["q"] += 1
        else:   # bonne réponse validée : la main passe à l'autre équipe, question suivante
            q["q"] += 1
            if q["main"]:
                _donner_main(q, chr_, [x for x in EQUIPES if x != q["main"]][0], now)


def _donner_main(q, chr_, equipe, now):
    if equipe not in EQUIPES:
        raise ValueError("équipe inconnue : %r" % equipe)
    q["main"] = equipe
    for eq, c in chr_.items():
        if eq == equipe:
            _demarrer(c, now)
        else:
            _arreter(c, now)


# ---------------------------------------------------------------- estimation (4.1)

def gagnants_estimation(reponse, valeurs):
    """Équipes les plus proches de la réponse ; `exact` si une valeur tombe juste."""
    if any(valeurs.get(eq) is None for eq in EQUIPES):
        raise ValueError("les réponses des deux équipes doivent être saisies")
    ecart = {eq: abs(valeurs[eq] - reponse) for eq in EQUIPES}
    mini = min(ecart.values())
    return [eq for eq in EQUIPES if ecart[eq] == mini], mini == 0


def _action_estimation(etat, action, conducteur, t):
    e = _etape(conducteur, etat)
    if e["kind"] != "estimation":
        raise ValueError("pas une question d'estimation")
    vals = etat.setdefault("estimations", {}).setdefault(e["id"], {eq: None for eq in EQUIPES})
    if t == "estimation_saisir":
        if action["equipe"] not in EQUIPES:
            raise ValueError("équipe inconnue")
        v = action.get("valeur")
        vals[action["equipe"]] = None if v in (None, "") else float(v)
    else:   # estimation_attribuer : 2 points à la plus proche, 4 si exacte (barème D85)
        gagnants, exact = gagnants_estimation(e["data"]["reponse"], vals)
        for eq in gagnants:
            _ajouter_points(etat, conducteur, {"equipe": eq, "delta": 4 if exact else 2}, "points")


# ---------------------------------------------------------------- sons et musique (étape 7)
# etat["son"] = {"seq", "nom", "src"} : la TV joue le son quand `seq` change ("stop" = silence).
# etat["musique"][id d'étape] = {"i": extrait en cours, "revele": bool}  (5.1)
# etat["blind"][id d'étape] = {"depuis": heure serveur de lancement | None}  (5.3)
SONS = ("jingle", "fanfare", "bonne", "mauvaise", "applaudissements")


def _son(etat, nom, src=None):
    etat["son"] = {"seq": etat.get("son", {}).get("seq", 0) + 1, "nom": nom, "src": src}


def piste_blindtest(depuis, maintenant_ms, duree_s, n):
    """Chanson en cours dans l'enchaînement automatique : (index, décalage en secondes), ou None si fini / pas lancé."""
    if depuis is None:
        return None
    ecoule = (maintenant_ms - depuis) / 1000.0
    i = int(ecoule // duree_s)
    if ecoule < 0 or i >= n:
        return None
    return i, ecoule - i * duree_s


def _action_son(etat, action, conducteur, t, now):
    e = _etape(conducteur, etat)
    if t == "son_jouer":
        if action["nom"] not in SONS:
            raise ValueError("son inconnu : %r" % action["nom"])
        _son(etat, action["nom"])
    elif t == "son_stop":
        _son(etat, "stop")
        etat.setdefault("blind", {}).pop(e["id"], None)
    elif t in ("extrait_jouer", "extrait_reveler", "extrait_suivant"):
        if e["kind"] != "quiz_musical":
            raise ValueError("pas un quiz musical")
        m = etat.setdefault("musique", {}).setdefault(e["id"], {"i": -1, "revele": False})
        n = len(e["data"]["extraits"])
        if t == "extrait_reveler":
            m["revele"] = not m["revele"]
            return
        i = int(action["i"]) if t == "extrait_jouer" else m["i"] + 1
        if not 0 <= i < n:
            raise ValueError("plus d'extrait")
        m["i"], m["revele"] = i, False
        _son(etat, "extrait", e["data"]["extraits"][i]["src"])
    elif t in ("blind_lancer", "blind_arreter"):
        if e["kind"] != "blindtest":
            raise ValueError("pas un blind-test")
        etat.setdefault("blind", {})[e["id"]] = {"depuis": now if t == "blind_lancer" else None}
        if t == "blind_arreter":
            _son(etat, "stop")


SON_ACTIONS = ("son_jouer", "son_stop", "extrait_jouer", "extrait_reveler", "extrait_suivant", "blind_lancer", "blind_arreter")

# ---------------------------------------------------------------- grande finale (étape 9)
# etat["finale"] = {"choix": {demi: X|Y}, "resultats": [{manche, mult, choix, gains}], "appliquee": bool}

def _finale(etat):
    return etat.setdefault("finale", {"choix": {}, "resultats": [], "appliquee": False})


def finale_vue(etat):
    """Chiffres de la finale pour l'affichage (calculés ici, jamais dans les pages)."""
    f = _finale(copy.deepcopy(etat))
    cumul = finale.cumul_demi([r["gains"] for r in f["resultats"]])
    prochaine = len(f["resultats"]) + 1
    return {"cumul": cumul, "totaux": finale.total_meres(cumul), "points": finale.points_meres(cumul),
            "prochaine": prochaine, "mult": finale.multiplicateur(prochaine), "terminee": prochaine > finale.NB_MANCHES,
            "multiplicateurs": finale.MULTIPLICATEURS}


def _retirer_points_finale(etat):
    etat["journal"] = [j for j in etat["journal"] if j["kind"] != "finale"]
    _finale(etat)["appliquee"] = False


def _action_finale(etat, action, conducteur, t):
    f = _finale(etat)
    if t == "finale_choix":
        if action["demi"] not in finale.DEMI or action["valeur"] not in ("X", "Y"):
            raise ValueError("choix invalide")
        f["choix"][action["demi"]] = action["valeur"]
    elif t == "finale_valider":
        n = len(f["resultats"]) + 1
        if n > finale.NB_MANCHES:
            raise ValueError("la finale est terminée")
        gains = finale.resultat_manche(f["choix"], n)        # lève ValueError si un choix manque
        f["resultats"].append({"manche": n, "mult": finale.multiplicateur(n), "choix": dict(f["choix"]), "gains": gains})
        f["choix"] = {}
        _retirer_points_finale(etat)
    elif t == "finale_annuler":
        if f["resultats"]:
            f["choix"] = f["resultats"].pop()["choix"]
            _retirer_points_finale(etat)
    elif t == "finale_appliquer":
        _retirer_points_finale(etat)
        pts = finale.points_meres(finale.cumul_demi([r["gains"] for r in f["resultats"]]))
        for eq in EQUIPES:
            if pts[eq]:
                etat["journal"].append({"univers": "finale", "equipe": eq, "delta": pts[eq], "kind": "finale", "etape": "finale-fin"})
        f["appliquee"] = True


FINALE_ACTIONS = ("finale_choix", "finale_valider", "finale_annuler", "finale_appliquer")

CHRONO_ACTIONS = ("chrono_regler", "chrono_demarrer", "chrono_arreter", "chrono_raz", "compteur",
                  "q43_main", "q43_valider", "q43_passer", "q43_pause")


def suivant(etat, conducteur):
    p = etat["pos"]
    e = _etape(conducteur, etat)
    if p["phase"] < e.get("phases", 1) - 1:
        p["phase"] += 1
    elif p["etape"] < len(conducteur) - 1:
        p["etape"] += 1
        p["phase"] = 0


def precedent(etat, conducteur):
    p = etat["pos"]
    if p["phase"] > 0:
        p["phase"] -= 1
    elif p["etape"] > 0:
        p["etape"] -= 1
        p["phase"] = conducteur[p["etape"]].get("phases", 1) - 1


def appliquer(etat, action, conducteur, maintenant_ms=0):
    """Renvoie un nouvel état (l'ancien n'est pas modifié)."""
    etat = copy.deepcopy(etat)
    t = action.get("type")
    avant = dict(etat["pos"])
    if t == "suivant":
        suivant(etat, conducteur)
    elif t == "precedent":
        precedent(etat, conducteur)
    elif t in FINALE_ACTIONS:
        _action_finale(etat, action, conducteur, t)
    elif t in SON_ACTIONS:
        _action_son(etat, action, conducteur, t, maintenant_ms)
    elif t in ("estimation_saisir", "estimation_attribuer"):
        _action_estimation(etat, action, conducteur, t)
    elif t in CHRONO_ACTIONS:
        _action_chrono(etat, action, conducteur, t, maintenant_ms)
    elif t == "points":
        _ajouter_points(etat, conducteur, action, "points")
    elif t == "bonus":
        _ajouter_points(etat, conducteur, action, "bonus")
    elif t == "annuler_points":
        if etat["journal"]:
            etat["journal"].pop()
    elif t == "raz":   # nouvelle émission : scores, chronos, finale, tout repart de zéro
        etat = etat_initial()
    elif t == "aller":
        etat["pos"] = {"etape": int(action["etape"]), "phase": int(action.get("phase", 0))}
    else:
        raise ValueError("action inconnue : %r" % t)
    _clamp_pos(etat, conducteur)
    if etat["pos"] != avant:
        _arreter_tous(etat, maintenant_ms)   # on quitte l'écran : plus de chrono qui court
        if etat.get("son", {}).get("nom") == "extrait" or any(b.get("depuis") is not None for b in etat.get("blind", {}).values()):
            _son(etat, "stop")                   # ... ni de musique qui continue
        for b in etat.get("blind", {}).values():
            b["depuis"] = None
        _automatismes(etat, conducteur, maintenant_ms)
    return etat


def _automatismes(etat, conducteur, now):
    """Ce qui part tout seul quand on arrive sur un écran."""
    e = _etape(conducteur, etat)
    if e["kind"] == "images" and etat["pos"]["phase"] == 1:
        # 2.3 : l'image s'affiche pendant `duree` secondes (10), le chrono part aussitôt
        c = _chrono(etat, e, "principal")
        _regler(c, e.get("duree", 10))
        _demarrer(c, now)
