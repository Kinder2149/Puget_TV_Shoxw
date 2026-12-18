# CHANGELOG — PUGET TV SHOW

- 2026-12-18 — **Retouches d'affichage vérifiées** par un agent neuf : deux blocs collés en double retirés, banc N3 vert (111 tests). Restent à voir à l'écran : images 2.3, réponse 3.1 près des scores, boutons à atteindre en faisant défiler au téléphone.

- 2026-12-18 — **Retouches d'affichage** après la vérification finale (défauts 2 à 14) : images du 2.3 agrandies, années écrites « 1969 », points tenant sur le téléphone, noms d'équipes longs, télécommande resserrée, badge « Extrait à venir » effacé au changement d'écran ; banc vert (111 tests) ; extraits musicaux toujours manquants, vérification neuve à faire.

- 2026-12-18 — **Revue du contenu faite** : 4.2 Dijon sautée (D94), points ⚠ levés (D95), questions « égal » remplacées (D96), textes d'animation validés (D97) ; restent les choix images et sons.

- 2026-12-16 — **Remise à plat de la fiche** (mission de la méthode) : mission « Visuels de l'émission (Hermès Image) » close (validée par Kinder le 2026-12-16), sortie du bloc STATUT. Retiré du bloc, conservé mot pour mot :

```
MISSION : Revue du contenu — en cours (télécommande v2 validée) ; ensuite recherche d'images, sons, polices, test sur la vraie TV
MISSION : Visuels de l'émission (Hermès Image) — Close (validée par Kinder le 2026-12-16)
ÉTAPE : — (mission close)
CAPTURE : sur le PC branché à la TV en HDMI, lancer app\lancer_regie.bat, ouvrir la télécommande sur le téléphone, dérouler la vraie émission — regarder : écrans, scores, chronos, sons, finale, classement final, reprise après rechargement de la TV (émission d'exemple : app\lancer_exemple.bat)
PHASE : Clôture (régie) · Visuels clos
REPRISE
  Fait : conception complète ; régie construite ; contenu des 5 univers validé (D90) ; missions Visuels et Intégration V2 faites, partie technique validée par Kinder le 2026-12-16 ; télécommande v2 faite (scores en haut, pad de points, bloc Ensuite, 3 colonnes sur tablette, bouton Renommer les équipes) ; banc N3 vert (110 tests) ; décisions de Kinder du 2026-12-16 : Q20 noms par défaut + Renommer, joker de 1.3 = faire intervenir quelqu'un d'autre pour 2 points (D92), prix spéciaux supprimés (D93) ; test de recherche Hermès fait (docs/hermes-test-recherche-2026-12-16.txt : logos et photos libres sur Wikimedia Commons ; affiche du Roi Lion et génériques non libres, liens à regarder seulement)
  Reste, dans l'ordre (le test sur la vraie TV vient en dernier) :
   1. Revue du contenu avec Kinder : seule décision ouverte = Q17 règle de Dijon (sinon 4.2 reste « Bientôt » et on la saute) ; lever les ⚠ (D90) ; relire les textes d'animation ; deux éléments « égal » de Plus ou moins (K41P-19, K41P-20)
   2. Recherche complète par l'agent Hermès Recherche (commande : ssh -i C:\Users\vcout\.ssh\id_lbb_25519 val@bigbertha puis hermes --accept-hooks chat --query-file <fichier> --oneshot) : vraies images des films, du cinéma, des références, avec source et droits ; liens des extraits vidéo que Kinder télécharge lui-même ; aucun téléchargement par Claude sans accord de Kinder ; liste à valider par Kinder avant
   3. Sons et musique : 52 sons (contenu/A-PRODUIRE.md), extraits musicaux, droits à vérifier
   4. Polices de la DA (Bowlby One, Lilita One, VT323, Rubik Mono One) : Kinder les installe, puis on les branche (repli système aujourd'hui)
   5. Vérification finale R9 par une session neuve, puis test de Kinder sur la vraie TV (HDMI, téléphone ou tablette, pare-feu « réseau privé », son audible) — avant le 22/12
   6. Répétition générale le 23/12
  Prochaine action : avec Kinder, trancher Q17 (règle de Dijon : garder la piste « dézoom en 3 étapes » ou sauter 4.2), puis lui faire relire les textes d'animation et lever les ⚠ du contenu (D90).
  Branche : main — Kinder2149/Puget_TV_Show (commits à envoyer : 46bcc43, 95ab39e, 4d73cf2, c04955f, c54c651 — vérifier git status -sb)
  Date : 2026-12-16
```

- 2026-12-16 — **Relais** : décisions D92 (joker de 1.3, 2 points) et D93 (prix spéciaux supprimés) ; revue du contenu en cours, reste Q17 Dijon.

- 2026-12-16 — **Q20 tranchée** : noms d'équipes par défaut inchangés, bouton « Renommer » sur la télécommande (au lancement et dans le conducteur), le nom change aussi à la TV ; banc N3 110 tests verts.

- 2026-12-16 — **Télécommande v2** : scores en haut, pad de points par équipe, bloc « Ensuite », bouton Suivant explicite, trois colonnes sur tablette ; feuille de route révisée (vue présentateur, revue du contenu, recherche d'images, sons, polices, puis test sur la vraie TV) ; test de recherche Hermès conservé dans docs/.

- 2026-12-16 — **Partie technique validée par Kinder** : test de lancer_exemple.bat avec le téléphone (passage des écrans, scores, retour en arrière) ; le contenu sera revu plus tard.

- 2026-12-16 — **Intégration visuels et style V2** : charte et écrans TV au style V2, logo et motifs branchés, cadre VHS, transitions, finitions mineures ; banc N3 vert (109 tests) ; polices de la DA en repli, vérification finale R9 à lancer.

- 2026-12-16 — **Relais** : mission Visuels close ; mission de code « Intégration visuels et style V2 » lancée dans une session à part, rapport attendu.

- 2026-12-16 — **Mission « Visuels de l'émission » close**, validée par Kinder après vérification finale (35 fichiers, 27 chemins JSON, tout ✅).

- 2026-12-16 — **Visuels, étapes 4, 5 et 6 : mission close côté images.** 8 images « Ouvrez bien les yeux » (2.3) et 19 références en silhouettes + indices (3.1) produites et validées par Kinder (`assets/images/`), questions 2.3 ajustées dans `contenu/02-burger-quiz.json` ; Mario, Tigrou et Blanche-Neige refaits sans personnage entier après refus de l'agent ; coût total des étapes 4 et 5 ≈ 1,2 $. Suite : mission de code séparée (visuels + style V2 dans `app/commun/charte.css`), puis les 52 sons.

- 2026-12-16 — **Relais (conversation de réflexion)** : visuels étapes 1 à 3 closes (8 images ✅), étape 4 faite en 🟡 (8 images 2.3), validation de Kinder attendue ; plafond de la clé d'images à 2 $ par jour.
- 2026-12-16 — Visuels, étape 4 en cours (relais) : essai 1 des 8 images chargées 2.3 fait ; banquet-gaulois et forêt à refaire (ressemblance avec des personnages protégés), reste à ajuster les questions (document à écrire).
- 2026-12-16 — Visuels, étape 3 : les 7 images produites (5 validées : logo, clap, burger, loupe, globe ; note, étoile+billets `04-motif-finale.png` et gains `assets/finale/gains.png` en attente de Kinder).

- 2026-12-16 — Visuels : globe validé par Kinder ; motif Musique (note et disque) proposé (`04-motif-musique.png`).

- 2026-12-16 — Visuels : loupe validée par Kinder ; motif Culture (globe et livre) proposé (`04-motif-culture.png`).

- 2026-12-16 — Visuels : burger validé par Kinder ; motif Références (loupe) proposé (`04-motif-references.png`).

- 2026-12-16 — Visuels : clap validé par Kinder (référence de style, D70) ; motif Burger Quiz proposé (`04-motif-burger.png`).

- 2026-12-16 — Visuels : logo A validé par Kinder (`assets/visuels/01-logo.png`) ; étape 3 : motif Cinéma (clap) proposé, en attente de validation.

- 2026-12-16 — Visuels, étape 2 : aucun logo existant ; 3 propositions (A cartouches, B téléviseur, C badge diner), coût 0,30 $ ; modèle fin choisi par Kinder pour logo, motifs et gains.
- 2026-12-16 — Visuels, étape 1 : script de génération (`outils-visuels/generer_visuel.py`, journal des coûts) et essai du motif « clap » avec les deux modèles ; en attente du choix de Kinder.

- 2026-12-16 — **Mission « Visuels de l'émission (Hermès Image) » : plan validé par Kinder, statut Plan prêt.** 6 étapes (essai des modèles, logo, motifs d'univers et gains, 8 images chargées, 19 références, clôture) ; IA pour les illustrations, CSS pour fonds et écrans ; plan et prompt de lancement dans `docs/plan-visuels.md`.
- 2026-12-16 — **Clôture de la session de travail** : régie vérifiée (8/8), contenu validé et converti en JSON (D90), direction artistique V2 figée (D89), textes d'animation proposés, missions visuelles en attente de l'agent Hermès Image ; point de reprise détaillé dans `PROJET_CONTEXTE.md` (bloc STATUT).
- 2026-12-16 — Direction artistique V2 « Diner pop + Cassette VHS » figée (D89) : `assets/visuels/DA-figee.md`.
- 2026-12-16 — **Vrai contenu dans la régie** : les 5 brouillons validés (D90) convertis en JSON (`contenu/01…05`, 15 séquences, 4.2 `a_definir`), émission d'exemple conservée dans `contenu/exemple/` (`lancer_exemple.bat`), liste des fichiers à produire dans `contenu/A-PRODUIRE.md`, repères « image / extrait à venir » à la TV.
- 2026-12-16 — **Mission « Application de régie » : implémentation terminée, en vérification.** Application locale (serveur Python + pages TV et télécommande) qui déroule l'émission d'exemple de bout en bout ; banc N3 vert (100 tests) ; mode d'emploi dans `app/README.md`, prompt de vérification dans `app/PROMPT_VERIFICATION.md`.
- 2026-12-16 — Régie, étape 11 (clôture) : parcours complet N3, lanceur `lancer_regie.bat`, README, prompt de vérification.
- 2026-12-16 — Régie, étape 10 : habillage (charte D71, transitions, écran de lancement avec adresse de la télécommande), conducteur et saut de séquence (D12), « Nouvelle émission ».
- 2026-12-16 — Régie, étape 9 : écran de la finale (saisie X/Y des 4 demi-équipes, multiplicateurs annoncés, cumuls en deux nuances, points ajoutés au classement).
- 2026-12-16 — Régie, étape 8 : calcul de la finale (`app/finale.py`) : tableau des gains, ×3/×5/×10 aux manches 5/8/10, somme par équipe mère, 1 point pour 1 000 €.
- 2026-12-16 — Régie, étape 7 : sons (jingles et bruitages synthétisés ou fichiers de `assets/sons/`), extraits musicaux, blind-test à enchaînement automatique puis correction.
- 2026-12-16 — Régie, étape 6 : écrans Culture (estimation avec la plus proche en valeur, plus ou moins, timeline carte par carte).
- 2026-12-16 — Régie, étape 5 : écrans de questions (QCM, ouverte, pièges, image fugace 10 s, références, cartes d'époque).
- 2026-12-16 — Régie, étape 4 : chronomètres 30/60/90 s, compteur, quiz à deux chronos (la main passe).
- 2026-12-16 — Régie, étape 3 : scores, bonus/malus plafonné (2 par univers), classement après chaque univers, état sauvegardé.
- 2026-12-16 — Régie, étape 2 : format du contenu (`contenu/README.md`), émission d'exemple de 15 séquences, conducteur de 61 écrans.
- 2026-12-16 — Régie, étape 1 : socle serveur local, page TV et télécommande synchronisées (flux en direct).
- 2026-12-15 — Réflexion close : règles des 5 univers et de la finale, barème, régie, figeage (profil Vitrine) ; plan de l'application de régie validé par Kinder (Plan prêt).
- 2026-12-15 — Projet repris dans la méthode v9 : rangé dans `PROJETS/applications_web`, fiche `PROJET_CONTEXTE.md` créée.
- 2026-12-14 / 15 — Conception de base (concept, 5 univers, minutage, finale) : voir `docs/02-decisions.md`.
