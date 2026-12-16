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
| 2 | Fond générique | [prompts/02-fond-generique.md](prompts/02-fond-generique.md) | ⏭️ reporté : réalisé en CSS par la mission de code (V2, D89), pas par Hermès Image |
| 3 | Tableau des scores | [prompts/03-tableau-scores.md](prompts/03-tableau-scores.md) | ⏭️ reporté : réalisé en CSS par la mission de code (V2, D89), pas par Hermès Image |
| 4 | Annonce des points (gain / perte) | [prompts/04-annonce-points.md](prompts/04-annonce-points.md) | ⏭️ reporté : réalisé en CSS par la mission de code (V2, D89), pas par Hermès Image |
| 5 | Écrans de transition (thème / manche / on reprend) | [prompts/05-transitions.md](prompts/05-transitions.md) | ⏭️ reporté : réalisé en CSS par la mission de code (V2, D89), pas par Hermès Image |
| 6 | Carte participant (modèle) | [prompts/06-carte-participant.md](prompts/06-carte-participant.md) | ⏭️ reporté : réalisé en CSS par la mission de code (V2, D89), pas par Hermès Image |
| 7 | Écran question (base des épreuves) | — | ⏭️ reporté : réalisé en CSS par la mission de code (V2, D89), pas par Hermès Image |
| 8 | Écrans d'univers (5 thèmes + finale) | — | ⏭️ reporté : réalisé en CSS par la mission de code (V2, D89), pas par Hermès Image |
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
| `assets/images/3.1-r31-s4-franklin.png` | Références 3.1 — Franklin : silhouette de tortue à casquette | ✅ validé par Kinder le 2026-12-16 (style silhouettes + indices) |
| `assets/images/3.1-r31-s5-super-mario.png` | Références 3.1 — Super Mario : casquette, moustache, pipe, champignon, pièces (personnage entier refusé par l'agent) | ✅ validé par Kinder le 2026-12-16 (style silhouettes + indices) |
| `assets/images/3.1-r31-s6-tintin.png` | Références 3.1 — Tintin : reporter à houppe, petit chien blanc, fusée à damier | ✅ validé par Kinder le 2026-12-16 (style silhouettes + indices) |
| `assets/images/3.1-r32-d1-le-roi-lion.png` | Références 3.1 — Le Roi Lion : lion sur son rocher devant le soleil | ✅ validé par Kinder le 2026-12-16 (style silhouettes + indices) |
| `assets/images/3.1-r32-d4-spirit.png` | Références 3.1 — Spirit : mustang cabré, soleil couchant | ✅ validé par Kinder le 2026-12-16 (style silhouettes + indices) |
| `assets/images/3.1-r32-d2-fort-boyard.png` | Références 3.1 — Fort Boyard : fort ovale en mer, clés, sablier | ✅ validé par Kinder le 2026-12-16 (style silhouettes + indices) |
| `assets/images/3.1-r32-d3-zouzous-midi-les-zouzous.png` | Références 3.1 — Zouzous : télé, petits animaux, horloge à midi | ✅ validé par Kinder le 2026-12-16 (style silhouettes + indices) |
| `assets/images/3.1-r32-d5-tetris.png` | Références 3.1 — Tetris : pièces qui s'empilent | ✅ validé par Kinder le 2026-12-16 (style silhouettes + indices) |
| `assets/images/3.1-r32-d8-la-marmotte.png` | Références 3.1 — La marmotte : marmotte et chocolat violet | ✅ validé par Kinder le 2026-12-16 (style silhouettes + indices) |
| `assets/images/3.1-r32-d9-tigrou.png` | Références 3.1 — Tigrou : tigre bondissant sur un ressort | ✅ validé par Kinder le 2026-12-16 (style silhouettes + indices) |
| `assets/images/3.1-r32-d10-blanche-neige-et-les-sept-nains.png` | Références 3.1 — Blanche-Neige : pomme croquée, miroir, bonnets de nains (5 visibles) | ✅ validé par Kinder le 2026-12-16 (style silhouettes + indices) |
| `assets/images/3.1-r33-3-le-rubik-s-cube.png` | Références 3.1 — Rubik's Cube | ✅ validé par Kinder le 2026-12-16 (style silhouettes + indices) |
| `assets/images/3.1-r33-4-minecraft.png` | Références 3.1 — Minecraft : personnage de blocs et pioche | ✅ validé par Kinder le 2026-12-16 (style silhouettes + indices) |
| `assets/images/3.1-r33-1-goldorak.png` | Références 3.1 — Goldorak : robot cornu, poing fusée, soucoupe | ✅ validé par Kinder le 2026-12-16 (style silhouettes + indices) |
| `assets/images/3.1-r33-5-fortnite.png` | Références 3.1 — Fortnite : personnage qui danse sous un parapluie planeur | ✅ validé par Kinder le 2026-12-16 (style silhouettes + indices) |
| `assets/images/3.1-r33-6-among-us.png` | Références 3.1 — Among Us : personnage-haricot à visière dans un vaisseau | ✅ validé par Kinder le 2026-12-16 (style silhouettes + indices) |
| `assets/images/3.1-r33-7-le-tamagotchi.png` | Références 3.1 — Tamagotchi : œuf porte-clés et animal pixel | ✅ validé par Kinder le 2026-12-16 (style silhouettes + indices) |
| `assets/images/3.1-r33-8-le-manege-enchante.png` | Références 3.1 — Le Manège enchanté : manège, chien, lapin guitariste, escargot | ✅ validé par Kinder le 2026-12-16 (style silhouettes + indices) |
| `assets/images/3.1-r33-10-dorothee.png` | Références 3.1 — Dorothée : chanteuse bouclée, micro, notes, arc-en-ciel | ✅ validé par Kinder le 2026-12-16 (style silhouettes + indices) |

## Kit joueur (piste acceptée, contenu non figé)
1. Présentation officielle · 2. Carte de joueur · 3. Fiche humoristique · 4. Identité de classement · 5. Badge personnel.
Règles : ressemblance prioritaire avec la photo, pas de bonus de jeu (D62), les 5 supports ne doivent pas être des copies d'un même visuel (D74).

## Autres idées visuelles 💡
Cartes spéciales (Joker, Double points, Vol de points, Appel à un ancien, Duel, Surprise) dans le même univers · portrait façon affiche de cinéma · carte d'équipe.

## Prompts de référence
- [prompts/00-directeur-artistique.md](prompts/00-directeur-artistique.md) — prompt « DA continu » pour piloter toute la création visuelle.
- [prompts/01-cartes-candidats-exploration.md](prompts/01-cartes-candidats-exploration.md) — premier prompt d'exploration (4 directions artistiques).
