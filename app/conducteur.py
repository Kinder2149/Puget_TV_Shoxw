"""Conducteur : la liste ordonnée des écrans de l'émission."""


def conducteur_de_base():
    """Conducteur minimal (étape 1) ; remplacé par celui du contenu à l'étape 2."""
    return [
        {"id": "lancement", "kind": "lancement", "titre": "Lancement", "phases": 1},
        {"id": "essai-1", "kind": "essai", "titre": "Écran d'essai 1", "phases": 1},
        {"id": "essai-2", "kind": "essai", "titre": "Écran d'essai 2", "phases": 1},
        {"id": "essai-3", "kind": "essai", "titre": "Écran d'essai 3", "phases": 1},
    ]
