# PROJET_CONTEXTE — PUGET TV SHOW

> Source de vérité absolue. Lire EN ENTIER avant toute action.
> Toute décision qui contredit ce fichier est interdite.
> Si une demande sort de ce cadre : poser UNE question avant d'agir.

**Famille** : Proche-petit groupe
**Dernière mise à jour** : 2026-12-18

---

## STATUT — fait foi pour les statuts (lu par Pilotage)

```
STATUT DU PROJET : Actif
MISSION : Revue du contenu — En chantier
REPRISE
  Fait : régie + télécommande v2 ; revue du contenu (18/12) ; vérification finale du 18/12 réussie (docs/bilans/2026-12-18-verification-finale.md) ; ses défauts « gênant » 2 à 8 et « mineur » 9 à 14 retouchés et constatés à l'écran le 18/12 (banc : 111 tests verts) ; reste connu, accepté par personne : au téléphone 390×900, les boutons Sons (et au quiz musical le bas des points) demandent encore de faire défiler, idem les Sons sur tablette 820×1180 au quiz musical
  Reste : 1 vérification des retouches par un agent ou une session neuve (V:\DEV\METHODO\3_CHANTIER.md) · 2 deux choix de Kinder (images : encore la recherche Hermès ? reco non ; sons : lesquels d'abord, docs/plan-sons.md §5, reco playlists A1 rouge et B1 turquoise du 5.1 + liste L1, 26 fichiers), à noter dans docs/02-decisions.md · 3 sons et musique (52 extraits) · 4 polices de la DA · 5 test de Kinder sur la vraie TV (avant le 22/12 ; regarder : images du 2.3 depuis le canapé, intro de finale, télécommande sur ses vrais appareils) · 6 répétition le 23/12
  Prochaine action : lancer l'agent « verificateur » sur le commit « Retouches d'affichage » (git log) avec pour critères les défauts 2 à 14 du bilan de vérification ; captures refaites avec audit.py et montage.py (dossier C:\Users\vcout\AppData\Local\Claude-Data\claude_pzs8sxrjxfjjc\side-session-notes\local_13fad71d-3d1b-4fe4-bef5-bfec052ee085 ; « python audit.py <sortie> tv » ou « 390x900 », données temporaires, app/donnees non touché)
  Branche : main — Kinder2149/Puget_TV_Show
  Date : 2026-12-18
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
- Application de régie (vérifiée 8/8 le 16/12 ; mission « Application de régie ») : télécommande téléphone + page TV synchronisées, 15 séquences des 5 univers, scores et classements, chronos, sons et blind-test, finale à 4 demi-équipes, conducteur, reprise après rechargement. Émission d'exemple fournie.

**🚧 En cours**
- Règle de la séquence 4.2 (Dijon, Q17), en attente de Kinder.
- Visuels : direction artistique figée (D89), production en attente de l'agent Hermès Image.
- Images et sons du contenu : voir `contenu/A-PRODUIRE.md`.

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
**Résultat fin de session :** application construite et poussée sur `main` ; banc N3 vert (100 tests, 91 s, résumé dans `app/tests/resume-n3.md`) ; vérification finale faite (8 critères sur 8) ; contenu réel converti (banc N3 : 109 tests) ; en attente du test de Kinder.

**Checklist de clôture (options prises, R12) :**
- Égalité à l'estimation : les deux équipes marquent. Bonus du maître du jeu plafonné à ±2 par équipe et par univers.
- Demi-équipes nommées « équipe rouge A / B », « turquoise A / B » (noms à décider, Q20) ; deux nuances par équipe mère (D58).
- Émission d'exemple : blind-test à 5 s par chanson (30 s dans le vrai : champ `duree_extrait`) ; extraits et images d'essai synthétiques (`assets/exemples/`) ; jingles et bruitages synthétisés par la page TV.
- 4.2 (Dijon) : écran « Bientôt », pas de règle (Q17).
- Travail poussé directement sur `main`, comme demandé par le prompt de lancement (pas de branche de travail).
- Non testé : sortie HDMI, vrai téléphone sur Wi-Fi, fenêtre du pare-feu Windows, son audible, lanceur `lancer_regie.bat` (Chrome plein écran).

---

## 9. BACKLOG

Voir « Reste, dans l'ordre » dans le bloc STATUT (source unique). Hors 2026 : aucun. Pas de plan B (D88) : le test du 23/12 en tient lieu.
