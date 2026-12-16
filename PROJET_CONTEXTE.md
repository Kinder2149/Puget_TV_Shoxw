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
MISSION : Application de régie et contenu — En attente de ton test
MISSION : Visuels de l'émission (Hermès Image) — Plan prêt
ÉTAPE : 4/6 — 8 images chargées (2.3) — S — étape 3 close (7 images ✅) ; en cours
CAPTURE : sur le PC branché à la TV en HDMI, lancer app\lancer_regie.bat, ouvrir la télécommande sur le téléphone, dérouler la vraie émission — regarder : écrans, scores, chronos, sons, finale, classement final, reprise après rechargement de la TV (émission d'exemple : app\lancer_exemple.bat)
PHASE : Plan prêt (visuels) · Clôture (régie)
REPRISE
  Fait : conception complète ; régie construite, vérifiée 8/8, poussée sur main ; contenu des 5 univers validé (D90) et converti en JSON ; textes d'animation proposés ; direction artistique V2 figée (D89) ; plan « Visuels de l'émission » validé par Kinder le 2026-12-16 (docs/plan-visuels.md) ; connexion à bigbertha vérifiée depuis le PC fixe, agent `images` en service
  Reste, dans l'ordre :
   1. Chantier « Visuels » (6 étapes, docs/plan-visuels.md) : essai des 2 modèles, logo, 6 motifs d'univers + gains, 8 images chargées, 19 références, clôture ; étapes 1 à 3 visées avant le 18/12. Ensuite : mission de code séparée pour brancher les visuels et le style V2 dans app/commun/charte.css (fonds, écrans, scores, VHS en CSS)
   2. Test de Kinder sur la vraie TV (HDMI, téléphone, pare-feu « réseau privé », son audible) — avant le 22/12
   3. Fichiers à produire ou trouver : 52 sons (liste : contenu/A-PRODUIRE.md ; droits des extraits musicaux à vérifier) ; les 27 images sont prises par le chantier Visuels ; l'application affiche « à venir » tant qu'un fichier manque
   4. À trancher par Kinder : Q20 noms d'équipes (paires dans docs/animation/01-ouverture.md) ; joker intergénérationnel de 1.3 (consulter l'équipe adverse ou faire intervenir quelqu'un d'autre : règle et barème à aligner) ; prix spéciaux de clôture oui/non ; Q17 règle de Dijon (sinon 4.2 reste « Bientôt » et on la saute)
   5. Contrôler les ⚠ restants (D90) ; relire les textes d'animation ; deux éléments « égal » de Plus ou moins (K41P-19, K41P-20) non convertis car le validateur n'accepte que plus/moins
   6. Finitions mineures de la vérification : « Victoire de l'équipe rouge », point de connexion turquoise (pas vert), barre des scores absente des écrans de lancement, de présentation de la finale et de 4.2
   7. Répétition générale le 23/12 sur la vraie TV (chrono des textes lus, ouverture de 5 min)
  Étape 4 en cours (essai 1 des 8 images faite, dans assets/visuels/essais/images/<nom>-1.png, prompts prompt-<nom>.txt ; rien encore dans assets/images/ ; 8 essais à compléter au journal à ~0,03 $). Constat de relecture : marche-de-noel OK (compter les chalets, 6 ou 7 ?) ; salon-de-noel OK (cadeau jaune ambigu) ; banquet-gaulois ÉCARTÉ (copie d'Obélix, 3 sangliers seulement) → refaire ; cantina-espace OK (4 extraterrestres au bar + groupe sur scène : compte ambigu) ; qg-super-heros OK (6 capes, bouclier rond, marteau, casque rouge et or proche d'Iron Man) ; port-saint-tropez : 3 gendarmes, chien et saucisse OK mais 4 parasols seulement → refaire ou changer la question ; foret-reves-bleus : ÉCARTÉ (l'âne est un Bourriquet quasi copié) → refaire ; rue-de-dijon : pot géant, chouette OK, ~6-7 passants (compter, question à ajuster).
  Prochaine action : refaire banquet-gaulois, foret-reves-bleus (et port-saint-tropez si possible), jusqu'à 3 essais par image, via `python outils-visuels/generer_visuel.py assets/visuels/essais/images/prompt-<nom>.txt assets/visuels/essais/images/<nom>-2.png` ; copier le meilleur en assets/images/2.3-<nom>.png ; écrire docs/propositions-questions-2.3.md (question d'origine / proposée / réponse vue) SANS toucher contenu/*.json ; marquer 🟡 dans docs/09-identite-visuelle.md ; commit+push par image ; puis un seul rapport à Kinder (sans passer à l'étape 5). Plafond clé 1 $/jour : si refus, s'arrêter et le dire.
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
