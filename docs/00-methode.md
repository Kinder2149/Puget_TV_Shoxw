# Méthode de travail

## Les 6 phases

| # | Phase | Ce qu'on y fait | Sortie |
|---|---|---|---|
| 1 | Débroussaillage | Explorer le concept, rassembler les idées | Catalogue d'idées |
| 2 | Réflexion et challenge | Tester les idées, trouver les problèmes, prendre les orientations | Décisions + questions ouvertes |
| 3 | Figeage | Valider définitivement les fondations | `02-decisions.md` sans contradiction |
| 4 | Plan | Construire le déroulé complet, les étapes et leurs livrables | `roadmap.md` validée |
| 5 | Cadrage d'étape | Préparer un brief précis pour chaque conversation d'axe | Brief d'axe |
| 6 | Implémentation | Produire et tester (contenu, visuels, sons, app) | Livrables dans le dépôt |

## Deux niveaux de conversation

**Conversation centrale** (chef de projet)
- conserve la vision, les décisions, les questions ouvertes ;
- reçoit les bilans de clôture et vérifie leur cohérence avec le reste ;
- met à jour ce dépôt.

**Conversations d'axe** (une par sujet : manches, finale, visuels, son, technique…)
- démarrent avec un **brief d'axe** (modèle ci-dessous) ;
- ne décident que dans leur périmètre ;
- se terminent par un **bilan de clôture**.

## Modèle — Brief d'axe

```markdown
# Brief d'axe — <nom>
## Contexte (3 lignes max + lien vers 01-concept.md)
## Décisions déjà acquises qui s'imposent à cet axe
## Périmètre : ce qu'on traite / ce qu'on NE traite PAS
## Questions à résoudre
## Livrables attendus
## Dépendances (axes à consulter / à ne pas contredire)
```

## Modèle — Bilan de clôture

```markdown
# Bilan de clôture — <axe> — <date>
## Décisions prises (✅)
## Propositions retenues mais non figées (💡)
## Idées écartées (et pourquoi)
## Questions restées ouvertes (❓)
## Impacts sur d'autres axes
## Livrables produits (chemins dans le dépôt)
```

À déposer dans `docs/bilans/AAAA-MM-JJ-<axe>.md`.

## Statuts utilisés partout
- ✅ **Validé** — confirmé par le product owner
- 💡 **Proposé** — idée ou recommandation, pas adoptée
- ❓ **À définir** — sujet ouvert
- ⚠️ **Contradiction** — deux éléments du projet s'opposent
