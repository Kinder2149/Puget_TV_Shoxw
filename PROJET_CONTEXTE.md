# PROJET_CONTEXTE — PUGET TV SHOW

> Source de vérité absolue. Lire EN ENTIER avant toute action.
> Toute décision qui contredit ce fichier est interdite.
> Si une demande sort de ce cadre : poser UNE question avant d'agir.

**Famille** : Proche-petit groupe
**Dernière mise à jour** : 2026-12-15

---

## STATUT — fait foi pour les statuts (lu par Pilotage)

```
STATUT DU PROJET : Actif
MISSION : Application de régie — Plan prêt
ÉTAPE : 1/11 — Socle : serveur, page TV, télécommande — S — À faire
REPRISE
  Fait : concept, 5 univers et leurs 15 séquences, minutage (~90 min), finale adaptée sur place, règles des 5 univers sauf 4.2 Dijon (docs/sequences/) et de la finale (docs/07-finale.md), barème (docs/11-bareme.md), choix de la régie (D86 à D88)
  Reste : règles des séquences, barème et finale, contenu, visuels, son, régie, répétition (docs/roadmap.md)
  Prochaine action : ouvrir le chantier dans une conversation neuve avec le prompt de lancement (docs/plan-regie.md, étape 1) ; Q17 (Dijon) en attente de Kinder
  Branche : main — Kinder2149/Puget_TV_Shoxw
  Date : 2026-12-15
SERVICES : section 2
IDÉES PARQUÉES :
  - buzzers et réponses sur les téléphones des équipes (non retenu, D87)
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

**Stack :** socle 3 sans IA (méthode, 4_REFERENCE §5) : petit serveur Python local + pages HTML/CSS/JS (« TV » et « télécommande »), contenu en fichiers JSON ; PC relié à la TV en HDMI (D86, D87). Détail technique fixé au plan. Rien n'est construit dans `app/`.

**Services**

| Service | À quoi il sert | Outil d'accès | État de connexion et date |
|---|---|---|---|
| GitHub (Kinder2149/Puget_TV_Shoxw) | Sauvegarde et reprise depuis n'importe quel poste | Ligne de commande (git) | Connecté, 2026-12-15 |

---

## 3. ARCHITECTURE

```
docs/        conception (source de travail : décisions, déroulé, questions ouvertes, prompts visuels, bilans)
contenu/     questions, réponses, listes de blind test (à venir)
assets/      visuels, sons, vidéos validés (à venir)
app/         régie et affichage TV (à venir, si Q70 retient l'application)
```

---

## 4. FONCTIONNALITÉS

**✅ Stables**
- Conception de base : voir `docs/02-decisions.md`.

**🚧 En cours**
- Conception de l'émission (phase 2) : règles des séquences.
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

---

## 8. SESSION EN COURS

**Graphify :** ☐ GRAPH_REPORT.md lu | ☑ Absent → signalé, peu utile tant qu'il n'y a pas de code (R28)
**Objectif de la session :** reprise du dépôt et création de cette fiche
**Résultat fin de session :** projet rangé, fiche et CHANGELOG créés

---

## 9. BACKLOG

1. Application de régie (axe 7) ; en parallèle Q17 Dijon, Q13 ouverture, Q20 noms d'équipes
3. Contenu : questions, extraits, playlists (axe 3)
4. Animation, visuels, son (axes 4 à 6)
5. Régie technique selon Q70 (axe 7)
6. Répétition générale sur la vraie TV, plan B imprimé (axe 8)
