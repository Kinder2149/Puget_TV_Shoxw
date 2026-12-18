# Contenu de l'émission

Tout ce que la régie affiche vit ici, dans des fichiers texte **JSON**, modifiables sans toucher au code.
Après une modification : relancer la régie, ou appuyer sur « Recharger le contenu » dans la télécommande
(la position et les scores sont conservés ; si le contenu est invalide, l'ancien reste en place et l'erreur est affichée).

> Les fichiers de ce dossier sont la **vraie émission** (D90), convertie des brouillons `brouillons/*.md` par `python app/outils/brouillons_vers_json.py` (les brouillons restent la source de vérité ; ne pas éditer les JSON à la main sans le savoir : un nouveau passage du script les réécrit).
> L'**émission d'exemple** (2 éléments par séquence, images et sons de démonstration) est conservée dans `exemple/` : `app\lancer_exemple.bat` ou `python app/serveur.py --exemple`. Les tests s'appuient sur elle.
> Ce qui manque encore (images, extraits, photos) : `A-PRODUIRE.md`. Tant qu'un fichier est absent, la TV affiche « Image à venir » / « Extrait à venir ».

## Fichiers
- `emission.json` — titre, noms des équipes, et **ordre des univers** (liste de fichiers).
- `01-cinema.json` … `05-musique.json` — un fichier par univers.
- Images et sons : dans `assets/` (à la racine du projet) ; le contenu les cite par un chemin relatif à `assets/`, p. ex. `"image": "exemples/chargee-1.svg"`, `"src": "sons/extrait-12.mp3"` (formats : svg, png, jpg, mp3, wav, ogg).

## Un univers
```json
{ "id": "cinema", "titre": "CINÉMA", "duree_min": 15, "sequences": [ … ] }
```
Une **séquence** : `id` (ex. `"1.1"`), `titre`, `type`, `regle` (rappel court affiché au maître du jeu), `points` (points par bonne réponse, proposés par les boutons de la télécommande), `duree` (secondes, si la séquence a un chronomètre), `items` (la liste des éléments).

## Types de séquence et forme des éléments
| `type` | Séquences | Élément |
|---|---|---|
| `qcm` | 1.1 | `question`, `reponses` (exactement 4), `bonne` (0 à 3) |
| `ouverte` | 1.2, 1.3 | `question`, `reponse`, facultatifs : `epoque` (carte d'époque affichée), `pouvoir`, `image` |
| `relais` | 1.4 | `genre`, `element` (vu seulement par le maître du jeu) ; `duree` 90 |
| `liste30` | 2.1, 5.2 | `sujet` ; `duree` 30 |
| `pieges` | 2.2 | `question`, `propositions` (exactement 3), `reponse`, facultatif `bonne` (`"plusieurs"`, `"aucune"`) |
| `images` | 2.3 | `image`, `questions` : liste de `{question, reponse}` ; `duree` = secondes d'affichage (10) |
| `reference` | 3.1 | `mode` (Solo, Duo, Génération opposée), `forme` (`"image"` ou `"slogan"`), `image` ou `slogan`, `reponse`, facultatifs `epoque`, `points` |
| `mime` | 3.2 | `mode` (Mime / Dessin), `cartes` (liste de textes, pour le maître du jeu) ; `duree` 60 |
| `estimation`, `plusmoins`, `timeline` | 4.1 | un élément peut avoir son propre `type`. Estimation : `question`, `reponse` (nombre), `unite`. Plus ou moins : `question`, `chiffre`, `valeur`, `reponse` (`"plus"`/`"moins"`), `unite`. Timeline : `titre`, `cartes` (exactement 5, `{texte, annee}`, **dans l'ordre chronologique correct**) |
| `compteur` | 4.3 | tous les éléments sont des questions `{question, reponse}` d'un seul écran ; `duree` 60 |
| `quiz_musical` | 5.1 | une playlist par élément : `equipe` (`"rouge"`/`"turquoise"`), `extraits` : liste de `{src, interprete, titre}` ; `duree` 60 |
| `blindtest` | 5.3 | chansons `{src, interprete, titre}`, jouées d'affilée ; `duree_extrait` (secondes par chanson, 30 en vrai) |
| `a_definir` | aucune (4.2 sautée) | pas d'élément ; l'écran annonce « Bientôt » |

## Champs facultatifs
- Tout élément : `id` (repère du brouillon, ex. `C11-04`), `niv` (1 facile à 3 difficile ; les éléments sont classés par niveau croissant), `revelation` (petite phrase du maître du jeu), `verif` (⚠️ à lever avant de jouer), `reserve: true` (élément de réserve, placé en fin de séquence). La régie ignore ces champs : ils servent au maître du jeu et aux relectures.
- `reference` en forme `image` : `question` (texte affiché au-dessus de l'image) et `support` (ce que le maître du jeu prévoit d'afficher).
- `blindtest` : `liste_taille` (p. ex. 10) découpe les chansons en listes jouées l'une après l'autre ; une seule liste est jouée en général, l'autre sert de remplacement (écrans `5.3-jeu` et `5.3-jeu-2`).

Un champ manquant ou de mauvais genre est signalé avec le fichier, la séquence et le numéro d'élément.
