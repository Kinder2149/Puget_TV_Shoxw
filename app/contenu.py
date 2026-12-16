"""Chargement et vérification du contenu de l'émission (fichiers JSON de contenu/)."""
import json
import os

TYPES = {
    # type : champs obligatoires d'un élément (nom -> genre de valeur)
    "qcm": {"question": str, "reponses": list, "bonne": int},
    "ouverte": {"question": str, "reponse": str},
    "relais": {"genre": str, "element": str},
    "liste30": {"sujet": str},
    "pieges": {"question": str, "propositions": list, "reponse": str},
    "images": {"image": str, "questions": list},
    "reference": {"mode": str, "forme": str, "reponse": str},
    "mime": {"mode": str, "cartes": list},
    "estimation": {"question": str, "reponse": (int, float)},
    "plusmoins": {"question": str, "chiffre": (int, float), "reponse": str},
    "timeline": {"titre": str, "cartes": list},
    "compteur": {"question": str, "reponse": str},
    "quiz_musical": {"equipe": str, "extraits": list},
    "blindtest": {"src": str, "titre": str, "interprete": str},
    "a_definir": {},
}
# Types qu'un élément peut annoncer lui-même (séquence 4.1)
TYPES_ELEMENT = {"estimation", "plusmoins", "timeline"}


class ContenuErreur(Exception):
    def __init__(self, messages):
        self.messages = messages
        super().__init__("\n".join(messages))


def _lire(chemin, erreurs):
    try:
        with open(chemin, encoding="utf-8") as f:
            return json.load(f)
    except OSError:
        erreurs.append("%s : fichier introuvable" % os.path.basename(chemin))
    except ValueError as e:
        erreurs.append("%s : JSON invalide (%s)" % (os.path.basename(chemin), e))
    return None


def _verifier_element(type_, el, lieu, erreurs):
    if not isinstance(el, dict):
        erreurs.append("%s : l'élément doit être un objet" % lieu)
        return
    for champ, genre in TYPES.get(type_, {}).items():
        if champ not in el:
            erreurs.append("%s : champ « %s » manquant" % (lieu, champ))
        elif not isinstance(el[champ], genre) or isinstance(el[champ], bool):
            erreurs.append("%s : champ « %s » de mauvais genre" % (lieu, champ))
    if type_ == "qcm" and isinstance(el.get("reponses"), list):
        if len(el["reponses"]) != 4:
            erreurs.append("%s : un QCM a exactement 4 réponses" % lieu)
        if isinstance(el.get("bonne"), int) and not 0 <= el["bonne"] < len(el["reponses"]):
            erreurs.append("%s : « bonne » doit être entre 0 et 3" % lieu)
    if type_ == "pieges" and isinstance(el.get("propositions"), list) and len(el["propositions"]) != 3:
        erreurs.append("%s : 3 propositions attendues" % lieu)
    if type_ == "timeline" and isinstance(el.get("cartes"), list):
        if len(el["cartes"]) != 5:
            erreurs.append("%s : une timeline a exactement 5 cartes" % lieu)
        for c in el["cartes"]:
            if not (isinstance(c, dict) and "texte" in c and "annee" in c):
                erreurs.append("%s : chaque carte a « texte » et « annee »" % lieu)
                break
    if type_ == "images" and isinstance(el.get("questions"), list):
        if not el["questions"]:
            erreurs.append("%s : au moins une question" % lieu)
        for q in el["questions"]:
            if not (isinstance(q, dict) and "question" in q and "reponse" in q):
                erreurs.append("%s : chaque question a « question » et « reponse »" % lieu)
                break
    if type_ == "quiz_musical":
        if el.get("equipe") not in ("rouge", "turquoise"):
            erreurs.append("%s : « equipe » vaut rouge ou turquoise" % lieu)
        for x in el.get("extraits", []):
            if not (isinstance(x, dict) and "src" in x and "titre" in x):
                erreurs.append("%s : chaque extrait a « src » et « titre »" % lieu)
                break
    if type_ == "plusmoins" and el.get("reponse") not in ("plus", "moins"):
        erreurs.append("%s : « reponse » vaut plus ou moins" % lieu)


def charger(dossier):
    """Charge `emission.json` et les univers listés. Lève ContenuErreur si invalide."""
    erreurs = []
    emission = _lire(os.path.join(dossier, "emission.json"), erreurs)
    if emission is None:
        raise ContenuErreur(erreurs)
    emission.setdefault("titre", "PUGET TV SHOW")
    emission.setdefault("equipes", {"rouge": "Équipe rouge", "turquoise": "Équipe turquoise"})
    univers = []
    for nom in emission.get("univers", []):
        u = _lire(os.path.join(dossier, nom), erreurs)
        if u is None:
            continue
        for champ in ("id", "titre", "sequences"):
            if champ not in u:
                erreurs.append("%s : champ « %s » manquant" % (nom, champ))
        for s in u.get("sequences", []):
            lieu_s = "%s, séquence %s" % (nom, s.get("id", "?"))
            for champ in ("id", "titre", "type", "items"):
                if champ not in s:
                    erreurs.append("%s : champ « %s » manquant" % (lieu_s, champ))
            if s.get("type") not in TYPES:
                erreurs.append("%s : type « %s » inconnu" % (lieu_s, s.get("type")))
                continue
            for i, el in enumerate(s.get("items", []), 1):
                t = el.get("type", s["type"]) if isinstance(el, dict) else s["type"]
                if t not in TYPES or (t != s["type"] and t not in TYPES_ELEMENT):
                    erreurs.append("%s, élément %d : type « %s » inconnu" % (lieu_s, i, t))
                    continue
                _verifier_element(t, el, "%s, élément %d" % (lieu_s, i), erreurs)
        univers.append(u)
    if not emission.get("univers"):
        erreurs.append("emission.json : aucun univers listé")
    if erreurs:
        raise ContenuErreur(erreurs)
    return {"emission": emission, "univers": univers}


def fichiers_references(contenu):
    """Chemins (relatifs à assets/) cités par le contenu : images et sons."""
    chemins = []

    def voir(x):
        if isinstance(x, dict):
            for k, v in x.items():
                if k in ("image", "src") and isinstance(v, str):
                    chemins.append(v)
                else:
                    voir(v)
        elif isinstance(x, list):
            for v in x:
                voir(v)
    voir(contenu["univers"])
    return chemins
