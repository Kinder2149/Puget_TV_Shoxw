# Vérification finale de la régie — 18/12/2026

Faite par une session neuve qui n'a rien codé et n'a rien corrigé (R9). Critères : `app/PROMPT_VERIFICATION.md`, plus les nouveautés (style V2, images, télécommande v2, renommage des équipes).

## En bref

- **La régie fonctionne** : les 8 critères sont réussis, avec des réserves de confort et de contenu.
- **Un point bloque Noël** : les extraits musicaux n'existent pas encore. Le quiz musical et le blind-test sont muets.
- **Banc d'essai N3 : vert**, 0 rouge (110 tests à 16 h 39 ; relancé en fin de vérification sur la version `057db8e`, tout vert).
- **Écrans parcourus** : tous ceux de l'émission d'exemple et du vrai contenu, à la télécommande. Les captures sont des fichiers de travail, elles ne sont pas enregistrées dans le projet.
- **Pendant la vérification, le contenu a changé** (D94 à D96, dont la séquence 4.2 sautée). Le parcours visuel complet a été fait juste avant ; le banc et les contrôles ciblés après.
- **Polices de la charte** non installées sur le PC : la TV affiche les polices de remplacement. Ce n'est pas un échec.

## Verdict par critère

| Critère | Écran regardé (capture) | Verdict | Ce qui a été vu |
|---|---|---|---|
| 1. Lancement | TV « lancement » et télécommande 390×900 | **Réussi** | « PUGET TV SHOW », adresse de la télécommande affichée (`http://192.168.1.153:8099/telecommande/`), la télécommande s'y connecte, point turquoise. Lancé par la commande du serveur ; le double-clic sur `lancer_regie.bat` n'a pas été essayé. |
| 2. Suivant / Précédent | TV pendant 60 appuis | **Réussi** | La TV change en moins d'un dixième de seconde. Précédent revient à l'écran d'avant. |
| 3. Un exemple de chaque type | TV, univers 1 à 5 | **Réussi, avec réserves** | QCM, question ouverte (carte d'époque en 1.3), relais, max en 30 s, question piège, image 10 s puis cachée, référence, mime, estimation, plus ou moins, frise, quiz à deux chronos (un seul tourne), quiz musical, max en 30 s musique, blind-test. 4.2 : « Bientôt » au parcours, puis sautée par D94. Réserves : images petites, musique absente (voir défauts). |
| 4. Classement d'univers | TV « Après CINÉMA » | **Réussi** | Les points donnés à la télécommande apparaissent au classement. |
| 5. Finale à 4 demi-équipes | TV intro, manches 1 à 10 | **Réussi** | Multiplicateurs annoncés (manches 5, 8, 10), cumul des 4 moitiés en deux tons regroupés par équipe, totaux. |
| 6. Classement final | TV résultat de finale et générique | **Réussi** | Points de finale ajoutés (1 point pour 1 000 €), vainqueur affiché. |
| 7. Scores, chronos, images, sons | Télécommande et TV | **Réussi** (son audible non vérifié) | Chronos 30 / 60 / 90, marche, arrêt, remise à zéro ; bonus limité à 2 ; annulation du dernier point ; les 5 boutons de son déclenchent bien leur son dans la page TV ; images affichées. |
| 8. Reprise | TV en finale | **Réussi** | Après rechargement de la page TV, même écran, mêmes scores. Après redémarrage du serveur : position, scores, noms d'équipes et finale conservés. |

## Nouveautés

| Point | Verdict | Ce qui a été vu |
|---|---|---|
| Style V2 à l'écran TV | **Réussi** | Écrans d'ambiance à damier rouge avec motifs et logo, écrans de question bleu nuit, cartouches inclinés à ombre franche, cadre cassette au lancement, à la finale et au générique, bandeau des scores. |
| 27 images du contenu | **Réussi** | Les 27 s'affichent (8 en 2.3, 19 en 3.1), aucune « image à venir ». |
| Télécommande v2, 390×900 | **Réussi, avec réserves** | Utilisable, boutons Précédent / Suivant toujours visibles. Défauts 4 et 5 ci-dessous. |
| Télécommande v2, tablette (820×1180, 1024×768, 1280×800) | **Réussi, avec réserves** | Trois colonnes en paysage. Défaut 6 ci-dessous. |
| Renommage des équipes | **Réussi, avec réserves** | Le nom change à la TV, reste après rechargement et redémarrage, vide = nom d'origine. Défauts 7 et 8 ci-dessous. |
| Boutons voisins | **Réussi** | « Recharger le contenu » garde la position et les scores. « Nouvelle émission » demande confirmation ; annuler ne change rien ; accepter remet tout à zéro, **noms d'équipes compris**. |

## Défauts constatés

### Bloquant pour Noël

1. **Aucune musique.** Le quiz musical et le blind-test ne font entendre aucun extrait ; la TV affiche « Extrait à venir ». C'est un manque de fichiers (`assets/sons/`, plan de 52 extraits), pas une panne. Vérifié aussi avec l'émission d'exemple : la lecture démarre quand le fichier existe.

### Gênant

2. **Images du jeu d'observation (2.3) petites** : environ un tiers de la largeur de la TV, alors qu'il reste de la place. Les détails seront durs à voir depuis le canapé.
3. **Les années s'affichent « 1 969 année »** (et « à 1 959 année ») sur les estimations, TV et télécommande.
4. **Quiz à deux chronos (4.3), téléphone** : le pavé de points de l'équipe turquoise déborde à droite, le bouton « −1 » est coupé.
5. **Téléphone, champs des noms** : « Équipe rouge » est coupé en « Équipe rou ».
6. **Tablette en paysage** (et, moins, téléphone) : sur le quiz musical, le mime, la frise, la finale et le quiz à deux chronos, il faut parfois faire défiler pour atteindre tous les boutons ; sur d'autres tailles le bas du pavé de points passe sous « Suivant ».
7. **Noms d'équipes longs (autour de 20 caractères et plus), intro de finale** : les quatre demi-équipes s'empilent, le titre remonte sur « REC CH 03 » et les multiplicateurs passent sous le bandeau.
8. **Le badge « Extrait à venir » reste affiché** après la musique, jusqu'au générique, par-dessus la date. Disparaîtra avec les fichiers son.

### Mineur

9. Télécommande : les titres disent « rouge » / « turquoise » (« Question — rouge ») même quand les équipes sont renommées.
10. « Victoire des Mamies Flingueuses ! ! » : double point d'exclamation si le nom en contient un.
11. Un nom très long sans espace déborde au classement, à la finale et sur le téléphone (cas extrême).
12. Frise : « cinématographe » dépasse de sa carte.
13. Au moment d'ajouter les points de finale, l'annonce de points couvre brièvement le titre, et une seule des deux équipes est annoncée.
14. 3.1 : l'image touche le texte de la question.

## Non vérifié

- Branchement HDMI à la vraie télé (lisibilité depuis le canapé comprise).
- Vrai téléphone et vraie tablette sur le Wi-Fi (tailles d'écran simulées sur le PC).
- Fenêtre du pare-feu Windows au premier lancement.
- Son réellement audible (seul le déclenchement est vérifié).
- Lancement par double-clic sur `app/lancer_regie.bat`.
- Rendu avec les polices de la charte.

## Ton test (avant le 22)

1. Double-clic sur `app\lancer_regie.bat`, PC branché à la télé. Si Windows demande pour le pare-feu : autoriser.
2. **Écran attendu** : damier rouge, « PUGET TV SHOW » en grand, bandeau jaune « TÉLÉCOMMANDE : http://…:8080/telecommande/ », scores rouge 0 et turquoise 0 en bas.
3. Sur le téléphone (même Wi-Fi), ouvrir cette adresse : point turquoise en haut à gauche. Appuyer sur Suivant : la télé change.
4. Appuyer sur « Jingle » : on doit l'entendre sur la télé.
5. Aller au jeu 2.3 par « Conducteur — aller à… » et juger depuis le canapé si les images sont assez grandes.
