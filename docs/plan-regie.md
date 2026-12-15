# Plan — Mission « Application de régie »

> Phase 4, rédigé le 2026-12-15. Statut : 💡 en attente de validation de Kinder (plan + tous les critères en une fois, R6).
> Décisions appliquées : D86 à D88 (régie), règles `docs/sequences/`, finale `07-finale.md` (D54, D56 à D59), barème `11-bareme.md` (D85), charte D71 à D75 (`09-identite-visuelle.md`), profil de design Vitrine.
> Socle 3 sans IA : serveur Python local + pages HTML/CSS/JS ; contenu en fichiers JSON dans `contenu/` ; code dans `app/`.
> Preuves : N1 à chaque étape (tests de logique Python) ; N2 Playwright seulement si le critère demande deux appareils (TV + télécommande) ; N3 = banc Playwright complet à la clôture.

## Critère de fin de mission (vérifiable à l'écran, test de Kinder)
Sur la TV branchée en HDMI au PC : Kinder lance l'application d'une commande, ouvre la télécommande sur son téléphone par le Wi-Fi, et déroule l'**émission d'exemple** de bout en bout (lancement, un exemple de chaque type de séquence des 5 univers, classement après chaque univers, finale à 4 demi-équipes, classement final). Les scores, chronos, images et sons répondent à la télécommande ; après un rechargement de la page TV, tout reprend où on en était.

## Étapes

| # | Étape | Critère (ce qu'on voit) | Périmètre pressenti | Niveau | Design |
|---|---|---|---|---|---|
| 1 | **Socle : serveur, page TV, télécommande** | La commande de lancement affiche l'adresse à ouvrir sur le téléphone ; un appui sur « Suivant » / « Précédent » dans la télécommande change l'écran de la TV en moins d'une seconde. Preuve N2 (deux pages). | `app/serveur.py`, `app/tv/`, `app/telecommande/`, `app/tests/` | S | — |
| 2 | **Format du contenu et émission d'exemple** | Un fichier de contenu par univers dans `contenu/` (format documenté dans `contenu/README.md`), avec 2 exemples par séquence ; la TV affiche les titres des univers et séquences dans l'ordre du déroulé. N1. | `contenu/*.json`, `contenu/README.md`, chargement dans `app/` | H | — |
| 3 | **Scores et état sauvegardé** | Depuis la télécommande : +/− points par équipe, bonus/malus du maître du jeu ; la TV montre l'écran de classement après chaque univers ; recharger la TV ou redémarrer le serveur conserve scores et position. N1 + N2. | `app/etat.*`, écrans score | S | ✔ |
| 4 | **Chronomètres et compteur** | Chronos 30 / 60 / 90 s lancés et arrêtés depuis la télécommande, visibles en grand à la TV ; compteur de bonnes réponses (+1 / −1) ; **deux chronos de 60 s** de la séquence 4.3 : seul celui de l'équipe qui a la main tourne, la main passe d'un bouton. N1. | `app/tv/chrono.*`, télécommande | S | ✔ |
| 5 | **Écrans de questions** | QCM à 4 réponses avec révélation de la bonne (1.1, 2.2) ; question ouverte avec révélation (1.2, 3.1, 4.3) ; image affichée 10 s puis masquée, suivie de ses questions (2.3) ; référence image ou slogan (3.1) ; carte d'époque visible (1.3, 3.1 mode 3). N1. | gabarits d'écrans TV | S | ✔ |
| 6 | **Écrans Culture** | Estimation : réponses des deux équipes saisies, la plus proche mise en valeur ; Plus ou moins : chiffre annoncé puis « plus »/« moins » révélé ; Timeline : 5 cartes révélées une à une dans l'ordre. N1. | gabarits d'écrans TV | H | ✔ |
| 7 | **Sons et musique** | Depuis la télécommande : jingles et bruitages (bonne/mauvaise réponse) ; extraits musicaux lancés / arrêtés ; **enchaînement automatique de ~10 chansons de 30 s** (5.3) puis correction titre par titre à l'écran. Le son sort par la TV. N1. | `app/tv/son.*`, `assets/sons/` | S | — |
| 8 | **Calcul de la finale** | Tests N1 verts sur tous les cas du tableau des gains (4 répartitions + 4 Y), les multiplicateurs ×3 / ×5 / ×10 aux manches 5, 8, 10, la somme par équipe mère et la conversion 1 point pour 1 000 € arrondie. | `app/finale.py`, `app/tests/test_finale.py` | H | — |
| 9 | **Écran de la finale** | Télécommande : saisie X/Y des 4 demi-équipes, manche par manche ; TV : multiplicateurs annoncés, gains de la manche, cumul des 4 demi-équipes en deux nuances regroupées sous leur équipe mère, total de chaque équipe mère ; à la fin, points ajoutés au classement. N1. | écran finale, télécommande | S | ✔ |
| 10 | **Habillage et conducteur** | Charte appliquée à tous les écrans (palette D71, 16:9, lisible du canapé, Noël discret) ; écran de lancement et transitions entre univers ; la télécommande montre le conducteur et permet de sauter ou revenir à n'importe quelle séquence (D12). Une capture par écran. | styles, écran titre, télécommande | S | ✔ |
| 11 | **Clôture** | N3 (banc Playwright complet) vert ; prompt de vérification rédigé ; mode d'emploi de lancement en tête de `app/README.md`. | `app/README.md`, CHANGELOG, fiche | S | — |

**Compte par niveau** : H 3 · S 8 · O 0.

## Points d'intervention de Kinder
- Aucun pendant le chantier.
- Au test final : si Windows demande d'autoriser Python sur le réseau privé (pare-feu), c'est Kinder qui accepte.

## Hors mission
- Le vrai contenu (≈ 400 questions, extraits, cartes) : rempli ensuite dans `contenu/`, sans toucher au code.
- La Référence de Dijon (Q17) : un écran viendra quand sa règle sera fixée.
- Les visuels définitifs (logo, fonds) : posés dans `assets/` quand ils existent ; l'application prévoit leur emplacement.
- Pas de plan B (D88), pas de buzzer par téléphone (D87).
