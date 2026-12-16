# Régie PUGET TV SHOW — mode d'emploi

Application **locale** (aucun Internet, aucun compte) : le PC branché en HDMI à la TV affiche le spectacle ; le téléphone sert de **télécommande** par le Wi-Fi de la maison. Pas de buzzer par téléphone (D87), pas de plan B (D88) : on teste à la répétition du 23.

## Lancer l'émission (le jour J)
1. Brancher le PC à la TV en HDMI (écran étendu ou dupliqué, son par la TV). Le PC et le téléphone sont sur le **même Wi-Fi**.
2. Double-cliquer sur **`app\lancer_regie.bat`**. Une fenêtre noire s'ouvre (la laisser ouverte) et Chrome s'ouvre en plein écran sur la page TV. Glisser cette fenêtre Chrome sur la TV si besoin (touche `Windows + Maj + flèche`).
3. Sur l'écran de lancement, l'adresse de la télécommande est écrite en bas, et dans la fenêtre noire : **`http://<adresse du PC>:8080/telecommande/`**. La taper (ou l'enregistrer en favori) dans le navigateur du téléphone.
4. **Pare-feu Windows** (première fois seulement) : si Windows demande d'autoriser Python sur le réseau, cocher « Réseau privé » et autoriser. Sans cela, le téléphone ne se connecte pas.
5. Si la bannière « Cliquez une fois sur cet écran pour activer le son » apparaît sur la TV, cliquer une fois sur la page TV.

Émission d'exemple (2 éléments par séquence) : `app\lancer_exemple.bat` (ou `--exemple`), avec son propre état sauvegardé.

Sans le lanceur : `python app\serveur.py` (options : `--port`, `--exemple`, `--repartir-de-zero`), puis ouvrir `http://localhost:8080/tv/`.

## Piloter depuis le téléphone
- **◀ Précédent / Suivant ▶** (barre du bas) : avance l'écran de la TV. Sur une question, « Suivant » révèle d'abord la réponse puis passe à la suite.
- **Panneau du haut** : ce qui est propre à l'écran en cours (chronomètre 30/60/90 s, compteur, réponse du maître du jeu, saisie des estimations, extraits musicaux, blind-test, finale X/Y…).
- **Points** : −1 / +1 / +N (N = points de la séquence), **Bonus / Malus** du maître du jeu (2 points au plus par univers et par équipe), « Annuler le dernier point ».
- **Sons** : bonne / mauvaise réponse, jingle, fanfare, applaudissements, stop. Le chrono qui tombe à zéro sonne tout seul.
- **Conducteur — aller à…** (bas de page) : sauter ou revenir à n'importe quel écran (D12). « Recharger le contenu » relit `contenu/`. « Nouvelle émission » remet **tout à zéro** (à faire entre la répétition du 23 et le soir du 24).
- Un **classement** s'affiche après chaque univers ; la **finale** (4 demi-équipes) ajoute ses points (1 point pour 1 000 €) au classement quand on appuie sur « Ajouter les points au classement » ; le **classement final** désigne le vainqueur.

## Si quelque chose se passe mal
- **La TV est rechargée / le PC redémarre** : relancer le lanceur, tout reprend où on en était (scores, position, chronos, finale sont sauvegardés dans `app/donnees/etat.json`).
- **Le téléphone ne se connecte plus** : recharger la page télécommande ; le point en haut à gauche est vert quand la liaison est établie.
- **Le contenu est refusé au démarrage** : la fenêtre noire indique le fichier, la séquence et le champ en cause (voir `contenu/README.md`).

## Le contenu
Le vrai contenu est dans `contenu/` (converti des brouillons, voir `contenu/README.md`) ; l'émission d'exemple dans `contenu/exemple/`. Images et sons absents : repère « à venir » à l'écran, liste dans `contenu/A-PRODUIRE.md`. Pour modifier les fichiers de `contenu/` (format : `contenu/README.md`), déposer images et sons dans `assets/` (`assets/sons/README.md`), puis « Recharger le contenu » ou relancer. Le code n'a pas à être touché.

## Pour les développeurs
- Serveur : `app/serveur.py` (bibliothèque standard, Python 3). Logique pure : `app/moteur.py` (actions, scores, chronos, finale, sons), `app/finale.py` (calcul de la finale), `app/contenu.py` + `app/conducteur.py` (contenu → écrans). Pages : `app/tv/` (affichage 1920×1080 mis à l'échelle), `app/telecommande/`, `app/commun/`.
- État partagé par flux en direct (SSE) ; la télécommande n'envoie que des **actions** (`POST /api/action`), la TV ne fait qu'afficher l'état. Les chronos sont calculés à partir de l'heure du serveur.
- Tests (banc, R35) : `python app/tests/banc.py n1` (logique, ~5 s), `n2 [étape]` (parcours réel Chrome + Playwright : `pip install playwright`), `n3` (tout). Le résumé est écrit dans `app/tests/resume.md`.
- Outils : `app/outils/capture.py` (captures de la TV pour des écrans donnés), `generer_*_exemples.py` (images et sons de l'émission d'exemple).
