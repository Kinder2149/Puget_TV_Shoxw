# Identité visuelle

> Travaillée dans une conversation dédiée (D70). Ce fichier suit la charte et l'avancement.

> ✅ **Direction artistique V2 validée le 16/12 (D89)** : voir [../assets/visuels/DA-figee.md](../assets/visuels/DA-figee.md), qui fait foi pour le style et la liste de production. La charte ci-dessous reste valable pour les couleurs.

## Charte
| Élément | Valeur |
|---|---|
| Nom | PUGET TV SHOW |
| Style | Plateau de grand jeu TV français, rétro-moderne (80-90-2000), festif, spectaculaire sans surcharge |
| Bleu nuit (fond) | `#101C3B` |
| Or (prestige, titres, scores) | `#F5B82E` |
| Rouge (accent / équipe) | `#D92E42` |
| Turquoise (accent / équipe) | `#23B8B0` |
| Ivoire (textes) | `#F4F0E7` |
| Format écrans | 16:9, 1920×1080, marges de sécurité, lisible depuis le canapé |
| Noël | Très discret (quelques lumières chaudes au plus) |

Équipes : **rouge** et **turquoise** (2 équipes, D20). Pour la finale à 4 demi-équipes, couleurs à définir (Q43).
Cinq univers à habiller : CINÉMA · BURGER QUIZ · RÉFÉRENCES · CULTURE · MUSIQUE, + GRANDE FINALE (D09).

## Liste des visuels et avancement

| # | Visuel | Prompt | Statut |
|---|---|---|---|
| 1 | Logo PUGET TV SHOW | `assets/visuels/essais/prompt-01-logo.txt` | ✅ validé par Kinder le 2026-12-16 (proposition A) : `assets/visuels/01-logo.png`. Propositions B et C : non retenues |
| 2 | Fond générique | [prompts/02-fond-generique.md](prompts/02-fond-generique.md) | 🟡 prompt prêt |
| 3 | Tableau des scores | [prompts/03-tableau-scores.md](prompts/03-tableau-scores.md) | 🟡 prompt prêt (2 équipes OK) ; version finale à 4 à prévoir |
| 4 | Annonce des points (gain / perte) | [prompts/04-annonce-points.md](prompts/04-annonce-points.md) | 🟡 prompt prêt |
| 5 | Écrans de transition (thème / manche / on reprend) | [prompts/05-transitions.md](prompts/05-transitions.md) | 🟡 prompt prêt |
| 6 | Carte participant (modèle) | [prompts/06-carte-participant.md](prompts/06-carte-participant.md) | 🟡 prompt prêt |
| 7 | Écran question (base des épreuves) | — | ⏳ prochain |
| 8 | Écrans d'univers (5 thèmes + finale) | — | ⏳ les univers sont connus, on peut les lancer |
| — | Écrans spécifiques aux séquences | — | ⛔ après figeage des règles (axe 1) |

## Production Hermès Image (V2, plan `docs/plan-visuels.md`)

Modèle fin `gemini-3.1-flash-image` 2K ; prompts dans `assets/visuels/essais/` ; coûts dans `outils-visuels/journal-couts.csv`.

| Fichier | Visuel | Statut |
|---|---|---|
| `assets/visuels/01-logo.png` | Logo | ✅ validé le 2026-12-16 |
| `assets/visuels/04-motif-cinema.png` | Motif Cinéma (clap) | ✅ validé le 2026-12-16 (référence de style, D70) |
| `assets/visuels/04-motif-burger.png` | Motif Burger Quiz (burger) | ✅ validé le 2026-12-16 |
| `assets/visuels/04-motif-references.png` | Motif Références (loupe) | ✅ validé le 2026-12-16 |
| `assets/visuels/04-motif-culture.png` | Motif Culture (globe et livre) | ✅ validé le 2026-12-16 |
| `assets/visuels/04-motif-musique.png` | Motif Musique (note et disque) | ✅ validé le 2026-12-16 |
| `assets/visuels/04-motif-finale.png` | Motif Grande Finale (étoile et billets) | ✅ validé le 2026-12-16 |
| `assets/finale/gains.png` | Image des gains de la finale | ✅ validé le 2026-12-16 |
| `assets/images/2.3-marche-de-noel.png` | « Ouvrez bien les yeux » : marché de Noël | ✅ validé par Kinder le 2026-12-16 |
| `assets/images/2.3-salon-de-noel.png` | « Ouvrez bien les yeux » : salon de Noël | ✅ validé par Kinder le 2026-12-16 |
| `assets/images/2.3-banquet-gaulois.png` | « Ouvrez bien les yeux » : banquet gaulois | ✅ validé par Kinder le 2026-12-16 |
| `assets/images/2.3-cantina-espace.png` | « Ouvrez bien les yeux » : cantina de l'espace | ✅ validé par Kinder le 2026-12-16 |
| `assets/images/2.3-qg-super-heros.png` | « Ouvrez bien les yeux » : QG des super-héros | ✅ validé par Kinder le 2026-12-16 |
| `assets/images/2.3-port-saint-tropez.png` | « Ouvrez bien les yeux » : port de Saint-Tropez | ✅ validé par Kinder le 2026-12-16 |
| `assets/images/2.3-foret-reves-bleus.png` | « Ouvrez bien les yeux » : forêt des rêves bleus | ✅ validé par Kinder le 2026-12-16 |
| `assets/images/2.3-rue-de-dijon.png` | « Ouvrez bien les yeux » : rue de Dijon | ✅ validé par Kinder le 2026-12-16 |

## Kit joueur (piste acceptée, contenu non figé)
1. Présentation officielle · 2. Carte de joueur · 3. Fiche humoristique · 4. Identité de classement · 5. Badge personnel.
Règles : ressemblance prioritaire avec la photo, pas de bonus de jeu (D62), les 5 supports ne doivent pas être des copies d'un même visuel (D74).

## Autres idées visuelles 💡
Cartes spéciales (Joker, Double points, Vol de points, Appel à un ancien, Duel, Surprise) dans le même univers · portrait façon affiche de cinéma · carte d'équipe.

## Prompts de référence
- [prompts/00-directeur-artistique.md](prompts/00-directeur-artistique.md) — prompt « DA continu » pour piloter toute la création visuelle.
- [prompts/01-cartes-candidats-exploration.md](prompts/01-cartes-candidats-exploration.md) — premier prompt d'exploration (4 directions artistiques).
