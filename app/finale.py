"""Calcul de la grande finale « Qui veut gagner de l'argent en masse ? » (docs/07-finale.md, D54, D56 à D59 ; docs/11-bareme.md, D85).

Quatre demi-équipes (chaque équipe est coupée en deux) choisissent X ou Y à chaque manche ; le gain ou la perte
dépend de la répartition des choix. Les manches 5, 8 et 10 sont multipliées par 3, 5 et 10 (gains ET pertes).
Le total d'une équipe mère est la somme de ses deux demi-équipes ; il est converti à raison de 1 point pour 1 000 €.
"""
import math

DEMI = ("rouge1", "rouge2", "turquoise1", "turquoise2")
MERES = ("rouge", "turquoise")
NB_MANCHES = 10
MULTIPLICATEURS = {5: 3, 8: 5, 10: 10}
EUROS_PAR_POINT = 1000


def mere(demi):
    return demi.rstrip("12")


def multiplicateur(manche):
    """Multiplicateur de la manche (numérotée de 1 à 10)."""
    return MULTIPLICATEURS.get(manche, 1)


def gains_manche(choix):
    """Gain (+) ou perte (−) en euros de chaque demi-équipe pour une manche, avant multiplicateur.

    `choix` : {demi-équipe: "X" ou "Y"} pour les 4 demi-équipes.
    """
    if set(choix) != set(DEMI) or any(v not in ("X", "Y") for v in choix.values()):
        raise ValueError("il faut un choix X ou Y pour chacune des 4 demi-équipes")
    nb_x = sum(1 for v in choix.values() if v == "X")
    # répartition (nombre de X) -> (gain de chaque X, gain de chaque Y)
    table = {3: (-3000, 1000), 2: (-1000, 1000), 1: (3000, -1000), 4: (-1000, 0), 0: (0, 1000)}
    gain_x, gain_y = table[nb_x]
    return {d: (gain_x if v == "X" else gain_y) for d, v in choix.items()}


def resultat_manche(choix, manche):
    """Gains multipliés d'une manche (numérotée de 1 à 10)."""
    m = multiplicateur(manche)
    return {d: g * m for d, g in gains_manche(choix).items()}


def cumul_demi(resultats):
    """Cumul de chaque demi-équipe sur une liste de résultats de manche ({demi: euros})."""
    total = {d: 0 for d in DEMI}
    for r in resultats:
        for d, g in r.items():
            total[d] += g
    return total


def total_meres(cumul):
    """Total de chaque équipe mère = somme de ses deux demi-équipes (D59)."""
    return {m: sum(v for d, v in cumul.items() if mere(d) == m) for m in MERES}


def en_points(euros):
    """1 point pour 1 000 €, arrondi à l'entier le plus proche (moitiés vers l'éloignement de zéro)."""
    sens = -1 if euros < 0 else 1
    return sens * int(math.floor(abs(euros) / EUROS_PAR_POINT + 0.5))


def points_meres(cumul):
    return {m: en_points(t) for m, t in total_meres(cumul).items()}
