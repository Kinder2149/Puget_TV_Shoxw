# À produire — fichiers cités par le contenu et pas encore là

> Fichier **généré** par `app/outils/brouillons_vers_json.py` (ne pas modifier à la main : relancer le script).
> Tous les chemins sont relatifs à `assets/` (à la racine du projet). Tant qu'un fichier manque, la TV affiche un repère
> « 🖼️ Image à venir » ou « 🎵 Extrait à venir » : l'émission se déroule quand même.
> Formats acceptés : images svg/png/jpg ; sons mp3/wav/ogg. Droits à vérifier pour tout extrait musical.

**Total : 79 fichiers cités ; mise à jour manuelle du 2026-12-16 : les 27 images du contenu (8 en 2.3, 19 en 3.1) sont produites et validées par Kinder dans `assets/images/` ; il reste 52 sons à produire. Ne pas relancer `brouillons_vers_json.py` sans reporter les questions 2.3 corrigées (docs/propositions-questions-2.3.md).**

## Images — 2.3 « Ouvrez bien les yeux ! » (8 images chargées, 3 questions chacune)

Image très chargée affichée 10 s. **Les réponses valent pour l'image réalisée d'après ce brief** : si l'image change, ajuster les questions. Pastiches = clins d'œil, pas de reproduction de personnages protégés.

| Fichier | Brief | Niv |
|---|---|---|
| `images/2.3-marche-de-noel.png` | Marché de Noël bondé : 4 chalets au premier plan, un manège, un père Noël, un chien en laisse rouge | 1 |
| `images/2.3-salon-de-noel.png` | Salon de Noël chaotique : sapin, 3 chaussettes accrochées à la cheminée, un chat sur le canapé, un grand cadeau jaune sur le tapis | 1 |
| `images/2.3-banquet-gaulois.png` | Banquet de village gaulois (pastiche) : 4 sangliers rôtis, un barde bâillonné attaché à un arbre, un menhir sur le dos d'un gros bonhomme à tresses rousses | 1 |
| `images/2.3-cantina-espace.png` | Cantina de l'espace (pastiche Star Wars) : 4 aliens au bar, un droïde doré, un sabre laser vert posé sur le comptoir | 2 |
| `images/2.3-qg-super-heros.png` | Quartier général de super-héros (pastiche Marvel) : 6 capes accrochées, un bouclier rond, un marteau posé sur la table, un casque rouge et or | 2 |
| `images/2.3-port-saint-tropez.png` | Port de Saint-Tropez (pastiche gendarme) : 4 gendarmes en képi, 4 parasols, un voilier, un chien qui vole une saucisse | 2 |
| `images/2.3-foret-reves-bleus.png` | Forêt des rêves bleus (pastiche Winnie) : un pot de miel, un âne triste, un tigre qui bondit, 3 ballons | 2 |
| `images/2.3-rue-de-dijon.png` | Rue de Dijon (pastiche) : un pot de moutarde géant, 7 passants à pied, un tramway, une chouette sculptée | 3 |

## Images — 3.1 « Références au buzzer » (références en image)

| Fichier | Support prévu | Réponse | Mode |
|---|---|---|---|
| `images/3.1-r31-s4-franklin.png` | Image (silhouette) | Franklin | Solo |
| `images/3.1-r31-s5-super-mario.png` | Image | Super Mario | Solo |
| `images/3.1-r31-s6-tintin.png` | Nom + extrait de générique | Tintin | Solo |
| `images/3.1-r32-d1-le-roi-lion.png` | Image | Le Roi Lion | Duo |
| `images/3.1-r32-d4-spirit.png` | Image | Spirit | Duo |
| `images/3.1-r32-d2-fort-boyard.png` | Image du fort | Fort Boyard | Duo |
| `images/3.1-r32-d3-zouzous-midi-les-zouzous.png` | Générique / logo | Zouzous (« Midi les Zouzous ») | Duo |
| `images/3.1-r32-d5-tetris.png` | Image | Tetris | Duo |
| `images/3.1-r33-3-le-rubik-s-cube.png` | Image | Le Rubik's Cube | Génération opposée |
| `images/3.1-r33-4-minecraft.png` | Image | Minecraft | Génération opposée |
| `images/3.1-r33-1-goldorak.png` | Image + thème | Goldorak | Génération opposée |
| `images/3.1-r33-5-fortnite.png` | Image | Fortnite | Génération opposée |
| `images/3.1-r33-6-among-us.png` | Image | Among Us | Génération opposée |
| `images/3.1-r32-d8-la-marmotte.png` | Image d'un chocolat violet | La marmotte | Duo (réserve) |
| `images/3.1-r32-d9-tigrou.png` | Image | Tigrou | Duo (réserve) |
| `images/3.1-r32-d10-blanche-neige-et-les-sept-nains.png` | Image des sept nains | Blanche-Neige et les sept nains | Duo (réserve) |
| `images/3.1-r33-7-le-tamagotchi.png` | Image | Le Tamagotchi | Génération opposée (réserve) |
| `images/3.1-r33-8-le-manege-enchante.png` | Générique | Le Manège enchanté | Génération opposée (réserve) |
| `images/3.1-r33-10-dorothee.png` | Image | Dorothée | Génération opposée (réserve) |

> Trois références sont à l'origine un **extrait sonore ou un générique** (R31-S6, R32-D3, R33-8) : le format `reference` ne sait afficher qu'une image ou un slogan. Une image (logo, titre, capture) suffit pour jouer ; un vrai extrait audio demanderait une évolution de l'application.

## Photos — 4.2 « Référence de Dijon » (règle en attente, Q17)

La séquence est de type `a_definir` : **aucun élément dans le JSON**. Les mystères proposés (dézoom en 3 étapes, 💡 non validé) restent dans `contenu/brouillons/culture.md` ; photos à trouver ou à faire une fois la règle figée :

- K42-01 — La chouette de Dijon (église Notre-Dame) (3 photos : `images/4.2-k42-01-1.jpg`, `-2.jpg`, `-3.jpg`)
- K42-02 — La tour Philippe le Bon (3 photos : `images/4.2-k42-02-1.jpg`, `-2.jpg`, `-3.jpg`)
- K42-03 — Le pain d'épices (3 photos : `images/4.2-k42-03-1.jpg`, `-2.jpg`, `-3.jpg`)
- K42-04 — Un pot de moutarde de Dijon (3 photos : `images/4.2-k42-04-1.jpg`, `-2.jpg`, `-3.jpg`)
- K42-05 — Les Hospices de Beaune (toits vernissés) (3 photos : `images/4.2-k42-05-1.jpg`, `-2.jpg`, `-3.jpg`)
- K42-06 — Le Puits de Moïse (3 photos : `images/4.2-k42-06-1.jpg`, `-2.jpg`, `-3.jpg`)
- K42-07 — Le lac Kir (3 photos : `images/4.2-k42-07-1.jpg`, `-2.jpg`, `-3.jpg`)
- K42-08 — Les escargots de Bourgogne (3 photos : `images/4.2-k42-08-1.jpg`, `-2.jpg`, `-3.jpg`)
- K42-R1 — (réserve) La place de la Libération (3 photos : `images/4.2-k42-r1-1.jpg`, `-2.jpg`, `-3.jpg`)
- K42-R2 — (réserve) La moutarderie Fallot (Beaune) (3 photos : `images/4.2-k42-r2-1.jpg`, `-2.jpg`, `-3.jpg`)

## Extraits musicaux — 5.1 « Quiz musical » (4 playlists de 8, extraits de 5 à 10 s)

Minutages à relever sur le fichier retenu ; « partie suggérée » = quel moment couper.

| Fichier | Interprète — titre | Partie suggérée |
|---|---|---|
| `sons/extraits/A1-01-les-champs-elysees.mp3` | Joe Dassin — Les Champs-Élysées | refrain « Aux Champs-Élysées » |
| `sons/extraits/A1-02-dancing-queen.mp3` | ABBA — Dancing Queen | intro au piano + début du refrain |
| `sons/extraits/A1-03-allumer-le-feu.mp3` | Johnny Hallyday — Allumer le feu | refrain « Allumer le feu » (album Ce que je sais, paroles de Zazie, musique de Pascal Obispo) |
| `sons/extraits/A1-04-theme-de-star-wars.mp3` | John Williams — Thème de Star Wars | fanfare d'ouverture |
| `sons/extraits/A1-06-billie-jean.mp3` | Michael Jackson — Billie Jean | ligne de basse d'intro |
| `sons/extraits/A1-07-pokemon-generique-francais.mp3` | Jean-Marc Anthony Kabeya — Pokémon (générique français) | refrain « Attrapez-les tous » |
| `sons/extraits/A1-08-jingle-sncf-4-notes.mp3` | SNCF — Jingle SNCF (4 notes) | les 4 notes |
| `sons/extraits/A1-05-tatoue-moi.mp3` | Mozart, l'opéra rock — Tatoue-moi | refrain |
| `sons/extraits/B1-02-stayin-alive.mp3` | Bee Gees — Stayin' Alive | intro rythmique |
| `sons/extraits/B1-04-theme-d-indiana-jones.mp3` | John Williams — Thème d'Indiana Jones | thème d'ouverture |
| `sons/extraits/B1-05-papaoutai.mp3` | Stromae — Papaoutai | refrain |
| `sons/extraits/B1-06-i-will-survive.mp3` | Gloria Gaynor — I Will Survive | intro au piano |
| `sons/extraits/B1-01-comme-d-habitude.mp3` | Claude François — Comme d'habitude | refrain |
| `sons/extraits/B1-03-envole-moi.mp3` | Jean-Jacques Goldman — Envole-moi | refrain « Envole-moi » (album Positif) |
| `sons/extraits/B1-07-goldorak-generique.mp3` | Noam — Goldorak (générique) | refrain |
| `sons/extraits/B1-08-je-danse-le-mia.mp3` | IAM — Je danse le mia | intro |
| `sons/extraits/A2-01-alexandrie-alexandra.mp3` | Claude François — Alexandrie Alexandra | refrain |
| `sons/extraits/A2-02-liberee-delivree.mp3` | Anaïs Delva — Libérée, délivrée | refrain |
| `sons/extraits/A2-03-happy.mp3` | Pharrell Williams — Happy | refrain (« Because I'm happy ») |
| `sons/extraits/A2-04-hakuna-matata.mp3` | Timon et Pumbaa — Hakuna Matata | refrain |
| `sons/extraits/A2-05-bohemian-rhapsody.mp3` | Queen — Bohemian Rhapsody | début au piano |
| `sons/extraits/A2-07-theme-de-james-bond.mp3` | Monty Norman — Thème de James Bond | riff de guitare d'ouverture |
| `sons/extraits/A2-08-djadja.mp3` | Aya Nakamura — Djadja | refrain |
| `sons/extraits/A2-06-ne-en-17-a-leidenstadt.mp3` | Fredericks Goldman Jones — Né en 17 à Leidenstadt | premières notes |
| `sons/extraits/B2-02-nuit-de-folie.mp3` | Début de Soirée — Nuit de folie | refrain |
| `sons/extraits/B2-03-uptown-funk.mp3` | Mark Ronson / Bruno Mars — Uptown Funk | intro |
| `sons/extraits/B2-04-theme-de-retour-vers-le-futur.mp3` | Alan Silvestri — Thème de Retour vers le futur | fanfare |
| `sons/extraits/B2-05-quelque-chose-de-tennessee.mp3` | Johnny Hallyday — Quelque chose de Tennessee | refrain (single de décembre 1985, album Rock'n'Roll Attitude, signé Michel Berger) |
| `sons/extraits/B2-06-le-telephone-pleure.mp3` | Claude François — Le Téléphone pleure | refrain « Le téléphone pleure » |
| `sons/extraits/B2-07-rasputin.mp3` | Boney M. — Rasputin | intro |
| `sons/extraits/B2-08-shape-of-you.mp3` | Ed Sheeran — Shape of You | intro |
| `sons/extraits/B2-01-paroles-paroles.mp3` | Dalida et Alain Delon — Paroles, paroles | début du dialogue |

## Extraits musicaux — 5.3 « Blind-test mémoire » (2 listes de 10, 30 s par chanson)

| Fichier | Interprète — titre | Partie suggérée |
|---|---|---|
| `sons/blindtest/L1-01-que-je-t-aime.mp3` | Johnny Hallyday — Que je t'aime | refrain |
| `sons/blindtest/L1-02-waterloo.mp3` | ABBA — Waterloo | refrain |
| `sons/blindtest/L1-05-l-aventurier.mp3` | Indochine — L'Aventurier | refrain |
| `sons/blindtest/L1-06-thriller.mp3` | Michael Jackson — Thriller | intro |
| `sons/blindtest/L1-09-alors-on-danse.mp3` | Stromae — Alors on danse | refrain |
| `sons/blindtest/L1-03-quand-la-musique-est-bonne.mp3` | Jean-Jacques Goldman — Quand la musique est bonne | refrain |
| `sons/blindtest/L1-04-cette-annee-la.mp3` | Claude François — Cette année-là | refrain |
| `sons/blindtest/L1-07-l-assasymphonie.mp3` | Mozart, l'opéra rock — L'Assasymphonie | refrain |
| `sons/blindtest/L1-08-pour-que-tu-m-aimes-encore.mp3` | Céline Dion — Pour que tu m'aimes encore | refrain |
| `sons/blindtest/L1-10-get-lucky.mp3` | Daft Punk — Get Lucky | intro |
| `sons/blindtest/L2-02-le-lundi-au-soleil.mp3` | Claude François — Le Lundi au soleil | refrain |
| `sons/blindtest/L2-06-i-wanna-dance-with-somebody.mp3` | Whitney Houston — I Wanna Dance with Somebody | refrain |
| `sons/blindtest/L2-10-don-t-start-now.mp3` | Dua Lipa — Don't Start Now | refrain |
| `sons/blindtest/L2-01-l-envie.mp3` | Johnny Hallyday — L'envie | refrain |
| `sons/blindtest/L2-03-la-bas.mp3` | Jean-Jacques Goldman et Sirima — Là-bas | début du duo |
| `sons/blindtest/L2-04-un-autre-monde.mp3` | Téléphone — Un autre monde | premiers couplets |
| `sons/blindtest/L2-07-libertine.mp3` | Mylène Farmer — Libertine | refrain |
| `sons/blindtest/L2-08-jour-1.mp3` | Louane — Jour 1 | refrain |
| `sons/blindtest/L2-09-six-pieds-sous-terre.mp3` | Mozart, l'opéra rock — Six pieds sous terre | refrain |
| `sons/blindtest/L2-05-marcia-baila.mp3` | Les Rita Mitsouko — Marcia Baïla | refrain |

## Cartes d'époque et affiches

- **Cartes d'époque** (1.3 et 3.1 mode « génération opposée ») : ce sont des textes affichés par l'application (« 1975 », « Années 70-80 »…). **Aucun fichier à produire** ; si Kinder veut de vrais visuels d'époque (affiches, pochettes), c'est une décision à prendre.
- **Affiches** de films : aucune n'est citée par le contenu actuel.

## Marques ⚠️ restantes (à lever avant de jouer)

Conservées dans le champ `verif` des éléments JSON ; texte repris tel quel des brouillons.

| Séquence | Élément | Point à vérifier |
|---|---|---|
| 3.1 | R32-D3 — « Midi les ... » : quelle marque jeunesse de France 5 accuei | ⚠️ « Midi les Zouzous » : nom de la case confirmé par une seule source peu fiable, à contrôler (INA / France Télévisions). |
| 4.1 | K41E-05 — Combien de marches pour monter jusqu'au 2ᵉ étage de la tour  | ⚠️ à revérifier : (valeur 1 665 au sommet / 674 au 2ᵉ étage : donnée usuelle du site officiel, non revérifiée dans cette session) |
| 4.1 | K41P-23 — Âge de Yoda quand il meurt (dans Le Retour du Jedi) | ⚠️ (âge tiré du film : dialogue de Yoda « 900 ans », non revérifié par recherche) |
| 4.3 | K43-60 — Quel humoriste a lancé l'émission Burger Quiz en 2001 ? | ⚠️ (année 2001 et créateur : connaissance générale, non revérifiée dans cette session) |
| 5.2 | M52-08 — Chansons avec un prénom de fille dans le titre | ⚠️ (exemples connus mais non revérifiés ; « Lucie » retiré, titre douteux) |
| 5.2 | M52-04 — Chansons avec un animal dans le titre | ⚠️ (exemples non revérifiés ; le maître du jeu accepte tout titre valide, « Chantez-le ! » en cas de doute) |
| 5.2 | M52-06 — Chansons avec une ville dans le titre | ⚠️ (exemples connus mais non revérifiés) |
| 5.2 | M52-R2 — Chansons avec une couleur dans le titre | ⚠️ (exemples connus mais non revérifiés ; « Bleu comme toi » retiré, titre douteux) |

Et : **R33-x** (3.1, génération opposée) : l'époque visée est indicative, à confirmer avec le barème (bonus ❓).

## Ce qui n'est pas dans le JSON, volontairement

- **4.2 Dijon** : 0 élément (type `a_definir`, règle en attente de Kinder, Q17) ; 10 mystères proposés dans le brouillon.
- **K41P-19 et K41P-20** (Plus ou moins, réponse « égal », pièges facultatifs) : le format n'accepte que « plus » ou « moins ». Restent dans le brouillon.
- **3.2 Mime-dessin** : les 40 cartes sont réparties en 4 passages de 10 (2 mime, 2 dessin), niveaux à parts égales ; chaque passage se joue 60 s.
- **Éléments de réserve** (1.4, 2.1, 3.1, 5.2) : présents, marqués `"reserve": true`, placés en fin de séquence.
