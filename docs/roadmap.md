# Feuille de route par axes

> Statut : 💡 **proposition**, à valider (phase 4). Mise à jour le 2026-12-15.

## ⏰ Contrainte de calendrier
Nous sommes le **15 décembre** : Noël est dans **~9-10 jours**. Tout ce qui suit est dimensionné pour ça.
Règle : **jouable d'abord, joli ensuite**. Chaque axe doit avoir une version minimale qui suffit le jour J.

## Ordre des axes et dépendances

```
0. Figeage ──► 1. Déroulé & manches ──► 3. Contenu ──────────────┐
          └──► 2. Barème & finale ─────────────────────────────┤
               5. Identité visuelle (génériques déjà en cours) ─┼──► 7. Régie technique ──► 8. Répétition
               4. Animation & séquences ─────────────────────────┤
               6. Son ───────────────────────────────────────────┘
```

| # | Axe | Où | Dépend de | Livrable | Version minimale jour J |
|---|---|---|---|---|---|
| 0 | **Figeage des fondations** | Conversation centrale | — | ✅ Q01-Q04, Q14 et Q15 tranchées le 15/12 ; reste Q13 (ouverture) | Obligatoire |
| 1 | **Règles des séquences** | Conversation d'axe (une par univers possible) | 0 | Fiche règles de chacune des 15 séquences (`docs/sequences/`) + conducteur | Obligatoire |
| 2 | **Barème & finale** | Conversation d'axe | 0, 1 | Barème de chaque manche, conversion finale, gestion 2-3 équipes | Obligatoire |
| 3 | **Contenu** | Conversation d'axe (une par manche si besoin) | 1 | Questions/réponses, playlists, extraits (`contenu/`) | Obligatoire |
| 4 | **Animation & séquences** | Conversation d'axe | 1 | Textes du présentateur, séquences humoristiques retenues, fiches de règles à lire | 2-3 séquences suffisent |
| 5 | **Identité visuelle** | Conversation dédiée (déjà ouverte) | 0 (couleurs des 4 équipes) | Logo, fond, scores, annonces, transitions, cartes joueurs (`assets/visuels/`) | Logo + fond + scores + cartes |
| 6 | **Son** | Conversation d'axe | 1 | Banque de jingles et bruitages (`assets/sons/`) | Générique + bonne/mauvaise réponse + suspense |
| 7 | **Régie technique** | Ici, en code | 1, 2, 5, 6 | Application de régie (affichage TV + pilotage téléphone/PC + scores) dans `app/` | Voir plan B ci-dessous |
| 8 | **Répétition générale** | — | tout | Test complet sur la vraie TV, chrono, plan B | Obligatoire |

## Décision technique à prendre tôt (axe 7)
Vu le délai, trois niveaux possibles :
1. **Plan B (sûr)** — un diaporama (PowerPoint / Google Slides) + scores tenus à la main.
2. **Plan A (recommandé 💡)** — petite **application web** locale : un écran « TV » plein écran + une « télécommande » sur téléphone (manches, questions, révélations, scores, sons). Réalisable en quelques jours si les manches sont figées tôt.
3. **Plan A+** — buzzers et réponses sur les téléphones des équipes. Seulement si le temps le permet.

On peut démarrer le squelette de l'app (affichage + scores + navigation) **en parallèle** de l'axe 1, car il ne dépend pas du contenu exact.

## Calendrier indicatif 💡
| Dates | Objectif |
|---|---|
| 15-16 déc. | Axe 0 figé · axe 1 lancé · squelette de l'app |
| 17-19 déc. | Manches et barème figés · contenu en cours · visuels génériques finis |
| 20-22 déc. | Contenu complet · sons · intégration dans l'app |
| 23 déc. | Répétition générale sur la TV, plan B imprimé |
| 24-25 déc. | 🎄 Diffusion |

## Rituels
- Chaque axe ouvert reçoit un **brief d'axe** préparé ici.
- Chaque axe fermé revient avec un **bilan de clôture** → `docs/bilans/` → report dans `02-decisions.md`.
- Un commit par mise à jour ; push systématique.

## 📍 Point de reprise (16/12, clôture de session)
- ✅ Axe 7 régie construite et vérifiée ; ✅ axe 3 contenu validé et en JSON ; ✅ axe 5 direction artistique figée (D89) ; 💡 axe 4 textes d'animation proposés.
- Reste : test sur la TV, visuels (agent Hermès Image), images et sons (`contenu/A-PRODUIRE.md`), décisions de Kinder, répétition du 23. **Détail ordonné : bloc STATUT de `PROJET_CONTEXTE.md`.**

## Point de reprise précédent (15/12, soir)
- ✅ Axe 1 terminé : règles des 5 univers et de la finale (`docs/sequences/`, `07-finale.md`), sauf 4.2 Dijon (Q17).
- ✅ Axe 2 Barème terminé (`11-bareme.md`, D85) ; décision technique prise (D86 à D88) : application locale, HDMI, pas de plan B.
- Prochaine étape : figeage puis plan de la mission « application de régie ».

## Point de reprise précédent (15/12, fin de session)
- Fondations figées : 2 équipes sur place, 5 univers dans l'ordre, ~90 min, minutage validé, finale adaptée sur place.
- **Prochaine étape :** ouvrir l'axe 1 « Règles des séquences » (une conversation par univers possible), en commençant par CINÉMA. Le brief se prépare dans la conversation centrale.
- Petites questions restantes : Q13 (ouverture), Q17 (Référence de Dijon), Q43-Q44 (finale à 4).
- À déposer : logo et visuels validés (`assets/visuels/`), image des gains de la finale (`assets/finale/`).
