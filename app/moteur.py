"""Moteur de la régie : état de l'émission et actions (logique pure, sans réseau).

L'état est un simple dictionnaire JSON. `appliquer` reçoit l'état, une action
(dictionnaire) et le conducteur (liste d'étapes), et renvoie le nouvel état.
Le temps est injecté (`maintenant_ms`) pour que tout soit testable.
"""
import copy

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
    if t == "suivant":
        suivant(etat, conducteur)
    elif t == "precedent":
        precedent(etat, conducteur)
    elif t == "points":
        _ajouter_points(etat, conducteur, action, "points")
    elif t == "bonus":
        _ajouter_points(etat, conducteur, action, "bonus")
    elif t == "annuler_points":
        if etat["journal"]:
            etat["journal"].pop()
    elif t == "aller":
        etat["pos"] = {"etape": int(action["etape"]), "phase": int(action.get("phase", 0))}
    else:
        raise ValueError("action inconnue : %r" % t)
    _clamp_pos(etat, conducteur)
    return etat
