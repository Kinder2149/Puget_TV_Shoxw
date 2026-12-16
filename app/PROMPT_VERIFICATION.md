```
PROMPT DE VÉRIFICATION — Application de régie — projet PUGET TV SHOW
TYPE : finale

Tu es l'IA de vérification. Tu n'as pas codé cette mission. Tu ne corriges rien.

CRITÈRES DE FIN DE MISSION (docs/plan-regie.md, validés par Kinder le 2026-12-15), un écran chacun (R32) :
1. LANCEMENT : l'application démarre d'une commande ; l'écran de la TV montre « PUGET TV SHOW » et l'adresse de la télécommande ; la page télécommande (ouverte comme sur un téléphone, 390×900) se connecte (point turquoise).
2. TÉLÉCOMMANDE → TV : un appui sur « Suivant » change l'écran de la TV en moins d'une seconde ; « Précédent » revient.
3. UN EXEMPLE DE CHAQUE TYPE DE SÉQUENCE DES 5 UNIVERS, à l'écran de la TV : 1.1 QCM (réponse révélée) · 1.2 et 1.3 question ouverte (carte d'époque en 1.3) · 1.4 relais · 2.1 maximum en 30 s (chrono + compteur) · 2.2 question piège · 2.3 image visible 10 s puis masquée · 3.1 référence image / slogan · 3.2 mime-dessin · 4.1 estimation, plus ou moins, timeline · 4.2 écran « Bientôt » · 4.3 quiz à deux chronos (un seul tourne) · 5.1 quiz musical · 5.2 maximum en 30 s · 5.3 blind-test (enchaînement puis correction). Une capture par type de séquence.
4. CLASSEMENT après un univers : points donnés depuis la télécommande, puis écran de classement.
5. FINALE à 4 demi-équipes : multiplicateurs annoncés (manches 5, 8, 10), cumul des 4 demi-équipes en deux nuances regroupées par équipe mère, totaux.
6. CLASSEMENT FINAL : points de la finale ajoutés (1 point pour 1 000 €), vainqueur affiché.
7. SCORES, CHRONOS, IMAGES, SONS répondent à la télécommande (écran de ton choix pour chacun).
8. REPRISE : après un rechargement de la page TV, même écran, mêmes scores.

CE QUI A ÉTÉ FAIT ET TESTÉ (banc N3 vert : 100 tests, 91 s ; résumé : app/tests/resume-n3.md) :
- 1 socle serveur + TV + télécommande — N2 vert (changement d'écran en moins d'une seconde)
- 2 contenu JSON documenté (contenu/README.md) et émission d'exemple — N1 vert
- 3 scores, bonus plafonné à 2 par univers, classement, état sauvegardé — N1 + N2 verts
- 4 chronos 30/60/90, compteur, quiz à deux chronos — N1 + N2 verts
- 5 écrans de questions — N1 vert
- 6 écrans Culture — N1 vert
- 7 sons, extraits, blind-test enchaîné — N1 + N2 verts
- 8 calcul de la finale — N1 vert (18 tests)
- 9 écran de la finale — N1 + N2 verts
- 10 habillage, conducteur — N2 vert ; 11 parcours complet de l'émission d'exemple (61 écrans) sans erreur — N3 vert

NOUVEAUTÉS À VÉRIFIER EN PRIORITÉ : tout (création). Voisins : rechargement du contenu depuis le conducteur, bouton « Nouvelle émission ».

COMMENT LANCER LE PROJET (socle 3 : serveur Python local + navigateur) :
  cd <projet> ; python app/serveur.py --port 8080 --repartir-de-zero
  TV : http://localhost:8080/tv/ (viewport 1920×1080) ; télécommande : http://localhost:8080/telecommande/ (viewport 390×900)
  Banc : python app/tests/banc.py n3 (Playwright + Chrome ; déjà passé). Les captures se prennent depuis l'extérieur (écran TV 1920×1080).
  Pour atteindre un écran : conducteur de la télécommande (« aller à… »). Le son sort par la page TV : la bannière « activer le son » est normale sans geste.

NON VÉRIFIABLE PAR TOI (à noter « non vérifié », pour le test de Kinder) : sortie HDMI vers la vraie TV, vrai téléphone sur le Wi-Fi, fenêtre du pare-feu Windows, son réellement audible.

TON TRAVAIL : 1. Lance. 2. Utilise comme un utilisateur. 3. Une capture par critère (`critere-N.png`) et un verdict (réussi / échoué / non vérifié + raison). 4. Ne rejoue pas les tests des étapes.

RENDU : tableau critère | capture | verdict | ce que tu as vu ; l'écran exact pour le test de Kinder.
```
