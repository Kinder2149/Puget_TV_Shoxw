# Direction artistique — V2 « Diner pop + Cassette VHS »

> ✅ Validée par Kinder le 2026-12-16 (D89). Source unique pour toute production visuelle, y compris par l'agent « Hermès Image » en autonomie.
> Remplace la V1 « Plateau 90 + Néon 80 » (validée le même jour comme version de secours, jamais produite). En cas de doute, cette fiche l'emporte ; si elle ne dit rien, poser une question à Kinder plutôt que d'improviser.

## 1. L'idée en une phrase
Une émission de Noël décalée façon télé populaire : aplats vifs, cartouches penchés à ombre dure (esprit « diner » à la Burger Quiz), avec des intrusions de **vieille cassette VHS 1995** (timecode, bandeaux, décalage de couleurs) pour les temps forts et les fausses pubs. Fun, lisible du canapé, jamais scolaire.

## 2. Ce qui ne change pas (charte D71 à D75)
- Palette : bleu nuit `#101C3B` · or `#F5B82E` · rouge `#D92E42` · turquoise `#23B8B0` · ivoire `#F4F0E7`. Aucune autre couleur, sauf nuances des équipes de finale (§6).
- Format 16:9, 1920×1080, marges de sécurité 5 %, textes grands, lisibles à 4 m.
- Équipes : **rouge** et **turquoise**, toujours ces couleurs pour ces équipes.
- Noël très discret : au plus quelques lumières chaudes dans un coin.
- Une barre de scores toujours visible sur les écrans de jeu.

## 3. Règles de style
| Élément | Règle |
|---|---|
| Aplats | Couleurs pleines, **sans dégradé, sans flou, sans lueur** (sauf décalage VHS §5) |
| Contours | Trait épais bleu nuit (4 px) autour des cartouches |
| Ombres | **Dures et décalées** (8 px bas-droite, bleu nuit), jamais floues |
| Inclinaison | Titres et cartouches penchés de −4° à +4° ; jamais plus ; le texte de réponse reste droit |
| Fond de base | Rouge `#D92E42` à damier discret (nappe de diner) pour les écrans d'ambiance ; **bleu nuit uni** pour les écrans de question (lisibilité) |
| Cartouches | Rectangles à coins francs, fond or / turquoise / ivoire, texte bleu nuit |
| Icônes | Simples, à gros traits, un seul motif par univers (§4) |
| Typographie | Titres : **Bowlby One** (ou équivalent très gras). Textes et scores : **Lilita One**. Mode VHS : **VT323** et **Rubik Mono One**. Polices libres de droits uniquement. |
| Ton des textes | Court, drôle, en français ; pas de phrase de plus de 8 mots à l'écran |

## 4. Les six univers (même gabarit, seul le motif change)
| Univers | Motif | Accent dominant |
|---|---|---|
| CINÉMA | clap | or |
| BURGER QUIZ | burger | rouge |
| RÉFÉRENCES | loupe / point d'interrogation | turquoise |
| CULTURE | globe / livre | ivoire |
| MUSIQUE | note / disque | or |
| GRANDE FINALE | étoile + billets | or et rouge |
Le gabarit d'un écran d'univers : grand cartouche penché avec le nom, numéro « Univers n sur 5 », motif, jingle associé (D73).

## 5. Mode « Cassette VHS » (temps forts uniquement)
À utiliser pour : ouverture, fausses pubs, flash info décalés, annonce de la finale, générique de fin. Pas pour les écrans de question.
- Lignes de balayage fines, bandeau « ● REC », timecode `24.12.1995`, « CH 03 », bruit léger.
- Titre avec décalage de couleurs rouge / turquoise de 3 px.
- Bandeau bas or avec le nom de la séquence.

## 6. Finale à 4 demi-équipes
Deux nuances par équipe mère : rouge `#D92E42` et rouge foncé `#9E1F30` ; turquoise `#23B8B0` et turquoise foncé `#178079`. Regroupées sous leur équipe mère par un cartouche commun. Multiplicateurs ×3, ×5, ×10 en gros autocollant penché or.

## 7. Liste de production, dans l'ordre
Un visuel validé par Kinder devient référence pour les suivants (D70). Livraison en PNG 1920×1080, un fichier par visuel, rangé dans `assets/visuels/`, nommé `NN-nom.png`.
| # | Visuel | Mode | Prompt de départ |
|---|---|---|---|
| 1 | Logo PUGET TV SHOW (Q05 : reprendre le logo existant s'il est déposé, sinon en proposer 3) | diner | `docs/prompts/` |
| 2 | Fond générique damier | diner | `docs/prompts/02-fond-generique.md` |
| 3 | Écran titre / lancement | diner + VHS | — |
| 4 | Écran d'univers (modèle + 5 déclinaisons + finale) | diner | — |
| 5 | Écran question (fond, cadre de réponse, zone chrono) | diner | — |
| 6 | Tableau des scores à 2 équipes | diner | `docs/prompts/03-tableau-scores.md` |
| 7 | Annonce de points (gain / perte) | diner | `docs/prompts/04-annonce-points.md` |
| 8 | Transitions (univers, « on reprend ») | diner + VHS | `docs/prompts/05-transitions.md` |
| 9 | Tableau de la finale à 4 demi-équipes | diner | — |
| 10 | Carte participant (modèle), puis cartes des joueurs à partir des photos | diner | `docs/prompts/06-carte-participant.md` |
| 11 | Écrans de fausses pubs (cadre VHS réutilisable) | VHS | — |
| 12 | Image des gains de la finale (`assets/finale/`) | diner | — |

## 8. Règles de travail pour l'agent
- Un visuel à la fois ; le présenter à Kinder ; **rien n'est validé tant que Kinder n'a pas confirmé**.
- Portraits : respecter fidèlement visage, âge et morphologie (D75) ; pas de bonus de jeu (D62) ; les 5 supports d'un joueur ne sont pas des copies d'un même visuel (D74).
- Ne pas produire d'écrans propres à une séquence tant que ses règles ne sont pas figées (Q06) ; Dijon 4.2 : attendre la règle (Q17).
- Chaque visuel livré : fichier, prompt utilisé et statut (🟡 proposé / ✅ validé) consignés dans le tableau de `docs/09-identite-visuelle.md`.
- Dans l'application, ces visuels remplacent les styles provisoires de `app/commun/charte.css` ; ce travail d'intégration est une mission de code séparée.
