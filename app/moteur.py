"""Moteur de la régie : état de l'émission et actions (logique pure, sans réseau).

L'état est un simple dictionnaire JSON. `appliquer` reçoit l'état, une action
(dictionnaire) et le conducteur (liste d'étapes), et renvoie le nouvel état.
Le temps est injecté (`maintenant_ms`) pour que tout soit testable.
"""
import copy

VERSION_ETAT = 1


def etat_initial():
    return {"version": VERSION_ETAT, "pos": {"etape": 0, "phase": 0}}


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
    elif t == "aller":
        etat["pos"] = {"etape": int(action["etape"]), "phase": int(action.get("phase", 0))}
    else:
        raise ValueError("action inconnue : %r" % t)
    _clamp_pos(etat, conducteur)
    return etat
