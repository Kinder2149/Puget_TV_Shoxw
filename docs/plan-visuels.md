# Plan — Mission « Visuels de l'émission » (Hermès Image)

> ✅ **Plan et critères validés par Kinder le 2026-12-16** (« Je valide », répartition IA / CSS comprise). Statut de la mission : **Plan prêt** (R7).
> Sources : `assets/visuels/DA-figee.md` (D89, fait foi pour le style), `contenu/A-PRODUIRE.md` (images du contenu), `V:\DEV\PROJETS\applications_web\Hermès\serveur\agents\images\` (l'agent).

## 1. L'outil : l'agent « Images » de bigbertha
- Profil `images` (7e robot d'Hermès), en service depuis le 14/12/2026, validé par Kinder.
- Il reçoit **un prompt** et rend **une image** : aucun thème, **aucune mémoire** des images précédentes. Chaque prompt doit donc embarquer toute la direction artistique.
- Modèle `google/gemini-3.1-flash-lite-image`, résolution 1K, ~3 à 4 centimes l'image (10 centimes avec le modèle plus fin, en 2K). Clé plafonnée à **1 $ par jour** (~25 images/jour).
- Connexion testée le 16/12 depuis ce PC : `ssh -i C:\Users\vcout\.ssh\id_lbb_25519 val@bigbertha` répond, profil `images` présent. Le blocage noté dans la fiche (PC portable) est levé côté PC fixe.
- Claude Code pilote l'agent en ligne de commande (`hermes -p images chat -q … --oneshot`), récupère le fichier par `scp`, le passe en 1920×1080 (Pillow) et le range dans `assets/visuels/`. Kinder juge à l'écran, un visuel à la fois (DA §8).

> **Choix de Kinder (2026-12-16, étape 1)** : modèle fin `google/gemini-3.1-flash-image` en 2K (≈ 0,10 $ l'image) pour le logo, les 6 motifs d'univers et l'image des gains ; modèle économique gardé pour les 27 images du contenu, sauf avis contraire. Le modèle fin est appelé directement par le module d'images de Hermès (l'agent ne permet pas de changer de modèle), sans rien modifier sur le serveur.

## 2. ⚠️ Ce que l'IA fait, et ce que le code fait mieux
Un modèle d'image ne sait pas faire des aplats nets, un damier exact, un texte sans faute (« PUGET TV SHOW », scores, noms) ni un cadre qui accueille du texte variable. Le style V2 (aplats, cartouches penchés à ombre dure, lignes VHS, timecode) est justement du **CSS** : plus net, gratuit, retouchable, et le texte reste vivant.

**Répartition proposée** pour les 12 visuels de la DA §7 :

| # DA | Visuel | Par qui |
|---|---|---|
| 1 | Logo PUGET TV SHOW | **Hermès Image** (3 propositions ; Q05 : reprendre le logo existant s'il est déposé) |
| 4 | 6 motifs d'univers (clap, burger, loupe, globe/livre, note/disque, étoile+billets) | **Hermès Image** (sur fond uni) |
| 12 | Image des gains de la finale | **Hermès Image** |
| 2, 3, 5, 6, 7, 8, 9, 11 | Fond damier, écran titre, écran question, scores, annonce de points, transitions, finale à 4, cadre VHS des fausses pubs | **Code** (CSS, mission d'intégration séparée, déjà prévue dans la DA §8) ; Hermès Image fournit seulement les motifs ci-dessus |
| 10 | Carte participant | modèle en CSS ; portraits d'après photos : **plus tard**, quand Kinder aura fourni les photos (D74, D75) |

À cela s'ajoutent les **27 images du contenu** (`contenu/A-PRODUIRE.md`) : 8 « Ouvrez bien les yeux » et 19 références au buzzer. Hors périmètre : les 10 photos de 4.2 (Dijon, règle en attente, Q17).

## 3. Les étapes

| # | Étape | Ce que Kinder voit | Niveau (R87) | Arrêt Kinder |
|---|---|---|---|---|
| 1 | **Chaîne et essai** : script de génération (ssh, scp, mise en 1920×1080, journal du coût) + 2 images du même motif (clap), une par modèle | Les 2 images côte à côte, avec le coût réel de chacune | Sonnet | ⏸ choisit le modèle |
| 2 | **Logo** : vérifier si un logo existe (Q05), sinon 3 propositions | Les 3 propositions (ou le logo nettoyé) | Sonnet | ⏸ choisit et valide |
| 3 | **Motifs d'univers + gains** : 7 images, une par une ; le premier validé sert de référence aux suivants (D70) | Chaque image, dans l'ordre : clap, burger, loupe, globe, note, étoile+billets, gains | Sonnet | ⏸ valide chaque image |
| 4 | **8 images chargées (2.3)** : l'IA ne compte pas à coup sûr « 5 sangliers » ; Claude relit chaque image, compte, et ajuste les questions du JSON à l'image réalisée (le brief le prévoit) | Chaque image avec ses 3 questions et leurs réponses | Sonnet | ⏸ valide image + questions |
| 5 | **19 références (3.1)** : personnages protégés (Mario, Tintin, Goldorak, Fortnite, Among Us…) → silhouettes ou pastiches évocateurs, jamais de copie ; l'IA peut refuser certains | Une planche de contact, puis les images à retoucher | Sonnet | ⏸ tranche le style des pastiches avant de lancer |
| 6 | **Clôture** : tableau de `docs/09-identite-visuelle.md` (fichier, prompt, statut), `A-PRODUIRE.md` mis à jour, CHANGELOG, envoi sur GitHub, consigne de la mission d'intégration | La liste des visuels ✅ | Haiku | validation finale |

Compte par niveau : 1 Haiku, 5 Sonnet, 0 Opus.

## 4. Critère de fin de mission (constatable à l'écran)
Kinder ouvre `assets/visuels/` et `assets/images/` et voit : le logo, les 6 motifs d'univers, l'image des gains et les images du contenu retenues, chacune au format 16:9 (ou carré pour les références) et **marquée ✅ par lui** dans le tableau de `docs/09-identite-visuelle.md`. Les images non retenues sont notées « abandonnées » ou « reportées », jamais oubliées.

## 5. Coût et calendrier
- Environ 36 images, 2 à 3 essais chacune : ~100 générations, soit **3 à 4 $** au modèle économique. Avec 1 $ par jour, 3 à 4 jours ; ou Kinder relève temporairement le plafond de la clé.
- L'application affiche « à venir » quand une image manque : l'émission n'est jamais bloquée. Ordre par effet à l'écran : logo, motifs d'univers, gains, puis le contenu.
- Repères : test sur la TV avant le 22/12, répétition le 23/12. Pour que l'intégration en code (charte.css) tienne avant le test, viser les étapes 1 à 3 d'ici le 18/12.

## 6. Hors périmètre (missions séparées)
- Intégration des visuels et des styles V2 dans `app/commun/charte.css` (mission de code).
- Sons et extraits musicaux (52 fichiers) : autre chaîne, droits à vérifier.
- Portraits des joueurs (photos à fournir), photos de Dijon (Q17).
- Les anciens prompts `docs/prompts/02` à `06` décrivent la V1 (projecteurs, halos, reflets) : **contraires à la V2** (« sans lueur, sans dégradé »). Ils ne sont plus à utiliser ; l'étape 1 écrit le bloc de direction artistique V2 qui les remplace.

## 7. Prompt de lancement du chantier
À coller dans une conversation neuve (Sonnet), dossier `V:\DEV\PROJETS\applications_web\Puget_TV_Show`.

```
CHANTIER — Puget TV Show — Visuels de l'émission (Hermès Image)
Tu es la mère du chantier. Lis V:\DEV\METHODO\3_CHANTIER.md, puis le bloc STATUT de V:\DEV\PROJETS\applications_web\Puget_TV_Show\PROJET_CONTEXTE.md et le dernier état du CHANGELOG.
Plan et critères validés par Kinder : docs/plan-visuels.md, le 2026-12-16
Critère de fin de mission (vérifiable à l'écran) : Kinder ouvre assets/visuels/ et assets/images/ et voit le logo, les 6 motifs d'univers, l'image des gains et les images du contenu retenues, au bon format, chacune marquée ✅ par lui dans le tableau de docs/09-identite-visuelle.md ; les images non retenues sont notées « abandonnées » ou « reportées ».
Points d'intervention de Kinder prévus au plan : étape 1 (choix du modèle), étape 2 (logo), étape 3 (validation de chaque image), étape 4 (image + questions), étape 5 (style des pastiches avant lancement), étape 6 (validation finale).
Particularités de cette mission : projet sans code applicatif (script d'outil seulement) ; agent à piloter : profil `images` de bigbertha, par `ssh -i C:\Users\vcout\.ssh\id_lbb_25519 val@bigbertha` puis `hermes -p images chat -q … --oneshot` (mode d'emploi : V:\DEV\PROJETS\applications_web\Hermès\FICHE_SERVEUR.md et serveur/agents/images/SOUL.md) ; le prompt envoyé à l'agent embarque toute la DA (assets/visuels/DA-figee.md), l'agent n'a aucune mémoire ; ne pas utiliser les anciens prompts docs/prompts/02 à 06 (V1) ; clé plafonnée à 1 $ par jour, noter le coût réel de chaque image ; couper NordVPN s'il est actif ; ne rien modifier sur le serveur ; ne pas toucher à app/ (l'intégration CSS est une mission de code séparée) ; commit et envoi sur GitHub à chaque image validée.
Vérifie que le statut est « Plan prêt », puis avance seul.
```
