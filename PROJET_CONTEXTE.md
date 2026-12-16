# PROJET_CONTEXTE — PUGET TV SHOW

> Source de vérité absolue. Lire EN ENTIER avant toute action.
> Toute décision qui contredit ce fichier est interdite.
> Si une demande sort de ce cadre : poser UNE question avant d'agir.

**Famille** : Proche-petit groupe
**Dernière mise à jour** : 2026-12-16

---

## STATUT — fait foi pour les statuts (lu par Pilotage)

```
STATUT DU PROJET : Actif
MISSION : Application de régie — Vérifiée par une autre session (8 critères sur 8, 2026-12-16) ; reste le test de Kinder
CAPTURE : lancer app\lancer_regie.bat sur le PC branché à la TV, ouvrir la télécommande sur le téléphone, dérouler l'émission d'exemple — regarder : écrans, scores, chronos, sons, finale, classement final, reprise après rechargement de la TV
PHASE : Clôture
Étape : 11/11 — Clôture — Close (implémentation) — critère : banc N3 vert, prompt de vérification rédigé, mode d'emploi en tête de app/README.md
REPRISE
  Fait : conception complète ; application de régie construite (11 étapes, banc N3 vert : 100 tests) ; code poussé sur main
  Reste : test de Kinder (HDMI, téléphone, pare-feu, son), vérification des réponses ⚠ des brouillons de contenu puis conversion en JSON, trancher les points de docs/animation/README.md, répétition du 23
  En attente de l'agent « Hermès Image » (serveur bigbertha, injoignable depuis le PC portable : clé à ajouter au serveur depuis le PC fixe) : visuels (propositions de base à faire valider par Kinder, puis production par l'agent), image des gains de la finale, logo
  Prochaine action : test de Kinder sur la TV ; Q17 (Dijon) en attente de Kinder
  Branche : main — Kinder2149/Puget_TV_Shoxw
  Date : 2026-12-16
SERVICES : section 2
IDÉES PARQUÉES :
  - buzzers et réponses sur les téléphones des équipes (non retenu, D87)
  - noms définitifs des équipes et des demi-équipes (Q20/Q43) : pour l'instant « Équipe rouge / turquoise », demi-équipes A et B
  - écran de la Référence de Dijon (4.2) quand sa règle sera fixée (Q17)
```

---

## 1. IDENTITÉ

| Champ | Valeur |
|---|---|
| Nom | PUGET TV SHOW |
| Famille | Proche-petit groupe |
| Type | Web (application locale de régie, D86) |
| Profil de design | Vitrine (usage principal : le spectacle à la TV) ; charte : D71 à D75, `docs/09-identite-visuelle.md` |
| Objectif (1 phrase) | Faire vivre en famille, le soir de Noël, une vraie émission de jeux télévisés : compétition entre 2 équipes intergénérationnelles et spectacle sur la TV. |
| Statut | Voir le bloc STATUT en tête de fichier |
| Utilisateurs | Un présentateur (maître du jeu) et 7 à 14 joueurs de 10 à 80 ans |
| Échéance | Diffusion le 24-25 décembre 2026 ; répétition générale le 23 |
| Dernière mise à jour | 2026-12-15 |

---

## 2. STACK ET SERVICES

**Stack :** socle 3 sans IA (méthode, 4_REFERENCE §5) : petit serveur Python local + pages HTML/CSS/JS (« TV » et « télécommande »), contenu en fichiers JSON ; PC relié à la TV en HDMI (D86, D87). Construit en mission « Application de régie » : serveur Python (bibliothèque standard uniquement) + pages HTML/CSS/JS sans framework ; tests avec `unittest` et Playwright (Chrome). Mode d'emploi : `app/README.md`.

**Services**

| Service | À quoi il sert | Outil d'accès | État de connexion et date |
|---|---|---|---|
| GitHub (Kinder2149/Puget_TV_Shoxw) | Sauvegarde et reprise depuis n'importe quel poste | Ligne de commande (git) | Connecté, 2026-12-15 |

---

## 3. ARCHITECTURE

```
docs/        conception (source de travail : décisions, déroulé, questions ouvertes, prompts visuels, bilans)
contenu/     vrai contenu (JSON converti des brouillons, D90) : format dans contenu/README.md ; exemple/ = émission d'exemple ; A-PRODUIRE.md = fichiers manquants
assets/      visuels, sons, vidéos validés ; exemples/ (images et extraits d'essai), sons/ (sons de remplacement)
app/         régie : serveur.py, moteur.py (logique pure), finale.py, contenu.py, conducteur.py,
             tv/ (affichage 1920x1080), telecommande/, commun/, tests/ (banc N1/N2/N3), outils/, lancer_regie.bat, README.md
```

---

## 4. FONCTIONNALITÉS

**✅ Stables**
- Conception de base : voir `docs/02-decisions.md`.
- Application de régie (en vérification, mission « Application de régie ») : télécommande téléphone + page TV synchronisées, 15 séquences des 5 univers, scores et classements, chronos, sons et blind-test, finale à 4 demi-équipes, conducteur, reprise après rechargement. Émission d'exemple fournie.

**🚧 En cours**
- Conception de l'émission : règle de la séquence 4.2 (Dijon, Q17) ; contenu réel ; animation (autres sessions).
- Visuels génériques (prompts dans `docs/prompts/`), commencés en avance sur le cycle.

**❌ Bugs connus**
- aucun

**🔒 Hors scope**
- Anecdotes familiales dans les questions (D60).
- Avantage de jeu lié aux cartes personnages (D62).

---

## 5. RÈGLES SPÉCIFIQUES AU PROJET

- Le registre `docs/02-decisions.md` porte le détail des décisions du jeu ; toute décision de Kinder y est reportée, barrée et remplacée si elle change, jamais effacée.
- Toujours distinguer ✅ Validé · 💡 Proposé · ❓ À définir ; une proposition de Claude n'est pas une décision.
- Toute contradiction va dans `docs/03-questions-ouvertes.md`.
- Ne jamais retirer une idée du catalogue sans accord (D65).
- Jouable d'abord, joli ensuite : chaque axe a une version minimale qui suffit le jour J (`docs/roadmap.md`).
- Visuels propres à une manche gelés tant que ses règles ne sont pas figées (Q06) ; seuls les visuels génériques avancent.

---

## 6. DÉCISIONS FIGÉES

| Date | Décision | Raison |
|---|---|---|
| 2026-12-15 | Projet rangé dans `applications_web`, famille Proche-petit groupe | Régie et affichage TV pilotés depuis PC ou téléphone, pour la famille |
| 2026-12-15 | **Figeage** par Kinder : famille Proche-petit groupe, socle 3 sans IA, profil Vitrine, charte existante, vision = règles, finale, barème et régie validés | Phase 3 |
| 2026-12-15 | Régie : socle 3 (serveur Python local + pages web) sans IA, sans service en ligne | Synchroniser la TV et le téléphone demande un petit serveur ; même principe que Pilotage |
| 2026-12-16 | Régie construite : actions seules depuis la télécommande, état unique côté serveur sauvegardé dans `app/donnees/` (non versionné), chronos calculés sur l'heure du serveur | Reprise exacte après rechargement ou redémarrage ; aucune dérive TV / téléphone |
| 2026-12-14 / 15 | Les décisions ✅ de `docs/02-decisions.md` (D01 à D88) sont figées ; on n'en recopie pas le détail ici | Une information vit à un seul endroit |

---

## 7. FICHIERS DE DOCUMENTATION

| Fichier | Statut | Note |
|---|---|---|
| PROJET_CONTEXTE.md | ✅ | Ce fichier |
| CHANGELOG.md | ✅ | |
| CLAUDE.md | ✅ | Consignes du projet, antérieures à la méthode v9 : à aligner |
| README.md | ✅ | Carte des documents |
| docs/ | ✅ | Toute la conception |
| app/README.md | ✅ | Mode d'emploi de lancement et de pilotage de la régie |
| app/PROMPT_VERIFICATION.md | ✅ | Prompt de la vérification finale (R9) |
| contenu/README.md | ✅ | Format du contenu |

---

## 8. SESSION EN COURS

**Graphify :** ☐ GRAPH_REPORT.md lu | ☑ Absent → à proposer à Kinder (`/graphify`, R28) ; non lancé par cette session
**Objectif de la session :** mission « Application de régie », étapes 1 à 11
**Résultat fin de session :** application construite et poussée sur `main` ; banc N3 vert (100 tests, 91 s, résumé dans `app/tests/resume-n3.md`) ; en attente de la vérification finale puis du test de Kinder.

**Checklist de clôture (options prises, R12) :**
- Égalité à l'estimation : les deux équipes marquent. Bonus du maître du jeu plafonné à ±2 par équipe et par univers.
- Demi-équipes nommées « équipe rouge A / B », « turquoise A / B » (noms à décider, Q20) ; deux nuances par équipe mère (D58).
- Émission d'exemple : blind-test à 5 s par chanson (30 s dans le vrai : champ `duree_extrait`) ; extraits et images d'essai synthétiques (`assets/exemples/`) ; jingles et bruitages synthétisés par la page TV.
- 4.2 (Dijon) : écran « Bientôt », pas de règle (Q17).
- Travail poussé directement sur `main`, comme demandé par le prompt de lancement (pas de branche de travail).
- Non testé : sortie HDMI, vrai téléphone sur Wi-Fi, fenêtre du pare-feu Windows, son audible, lanceur `lancer_regie.bat` (Chrome plein écran).

---

## 9. BACKLOG

1. Application de régie (axe 7) ; en parallèle Q17 Dijon, Q13 ouverture, Q20 noms d'équipes
3. Contenu : questions, extraits, playlists (axe 3)
4. Animation, visuels, son (axes 4 à 6)
5. Régie technique selon Q70 (axe 7)
6. Répétition générale sur la vraie TV, plan B imprimé (axe 8)
