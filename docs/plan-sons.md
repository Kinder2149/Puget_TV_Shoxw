# Plan de sourcing des sons

> Document de préparation (2026-12-18). **Rien n'a été téléchargé, aucun compte créé.** Usage privé en famille. Échéance : test TV avant le 22/12.

## 1. Constat

- Les **52 fichiers manquants** de `contenu/A-PRODUIRE.md` sont **tous des extraits de chansons ou de thèmes** : 32 pour le quiz musical (5.1, 4 playlists de 8, 5 à 10 s) et 20 pour le blind-test (5.3, 2 listes de 10, 30 s). **Aucun n'est couvert par la synthèse** : la synthèse ne sait faire que des notes simples, pas reproduire une chanson.
- Tant qu'un fichier manque, la TV affiche « 🎵 Extrait à venir » et l'émission se déroule (`app/tv/son.js`).
- **Déjà couverts par la synthèse** (`app/tv/son.js`, objet `synthese`) : `jingle`, `fanfare`, `bonne`, `mauvaise`, `applaudissements` (bruit filtré 2,2 s), `fin` (fin de chrono). Un fichier du même nom déposé dans `assets/sons/` les remplace automatiquement (`assets/sons/README.md`). Ce sont des **améliorations facultatives**, pas des manques.
- `docs/06-sequences-animations.md` §4 liste d'autres sons souhaités (générique, jingle d'équipe, transition, buzzer par équipe, tic-tac, jackpot/perte, défaite humoristique) : **non couverts par la synthèse** et non cités par le contenu ; décision de Kinder (voir §5).

## 2. Les 52 extraits musicaux

Le contenu cite des œuvres protégées : **aucun site de sons libres n'en propose**. Le lien de chaque ligne n'est qu'une recherche ; **les droits sont à vérifier et Kinder télécharge lui-même** (usage privé en famille). Minutages à relever sur le fichier retenu, puis couper (voir §4).

| # | Fichier attendu | Usage (séquence — œuvre, partie) | Durée conseillée | Couvert par synthèse | Source / lien |
|---|---|---|---|---|---|
| 1 | `sons/extraits/A1-01-les-champs-elysees.mp3` | 5.1 — Joe Dassin — Les Champs-Élysées (refrain « Aux Champs-Élysées ») | 5 à 10 s | non | Droits à vérifier, lien seulement, Kinder télécharge lui-même : [recherche](https://www.youtube.com/results?search_query=Joe+Dassin+—+Les+Champs-Élysées) |
| 2 | `sons/extraits/A1-02-dancing-queen.mp3` | 5.1 — ABBA — Dancing Queen (intro au piano + début du refrain) | 5 à 10 s | non | Droits à vérifier, lien seulement, Kinder télécharge lui-même : [recherche](https://www.youtube.com/results?search_query=ABBA+—+Dancing+Queen) |
| 3 | `sons/extraits/A1-03-allumer-le-feu.mp3` | 5.1 — Johnny Hallyday — Allumer le feu (refrain « Allumer le feu » (album Ce que je sais, paroles de Zazie, musique de Pascal Obispo)) | 5 à 10 s | non | Droits à vérifier, lien seulement, Kinder télécharge lui-même : [recherche](https://www.youtube.com/results?search_query=Johnny+Hallyday+—+Allumer+le+feu) |
| 4 | `sons/extraits/A1-04-theme-de-star-wars.mp3` | 5.1 — John Williams — Thème de Star Wars (fanfare d'ouverture) | 5 à 10 s | non | Droits à vérifier, lien seulement, Kinder télécharge lui-même : [recherche](https://www.youtube.com/results?search_query=John+Williams+—+Thème+de+Star+Wars) |
| 5 | `sons/extraits/A1-06-billie-jean.mp3` | 5.1 — Michael Jackson — Billie Jean (ligne de basse d'intro) | 5 à 10 s | non | Droits à vérifier, lien seulement, Kinder télécharge lui-même : [recherche](https://www.youtube.com/results?search_query=Michael+Jackson+—+Billie+Jean) |
| 6 | `sons/extraits/A1-07-pokemon-generique-francais.mp3` | 5.1 — Jean-Marc Anthony Kabeya — Pokémon (générique français) (refrain « Attrapez-les tous ») | 5 à 10 s | non | Droits à vérifier, lien seulement, Kinder télécharge lui-même : [recherche](https://www.youtube.com/results?search_query=Jean-Marc+Anthony+Kabeya+—+Pokémon+(générique+français)) |
| 7 | `sons/extraits/A1-08-jingle-sncf-4-notes.mp3` | 5.1 — SNCF — Jingle SNCF (4 notes) (les 4 notes) | 5 à 10 s | non | Droits à vérifier, lien seulement, Kinder télécharge lui-même : [recherche](https://www.youtube.com/results?search_query=SNCF+—+Jingle+SNCF+(4+notes)) |
| 8 | `sons/extraits/A1-05-tatoue-moi.mp3` | 5.1 — Mozart, l'opéra rock — Tatoue-moi (refrain) | 5 à 10 s | non | Droits à vérifier, lien seulement, Kinder télécharge lui-même : [recherche](https://www.youtube.com/results?search_query=Mozart,+l'opéra+rock+—+Tatoue-moi) |
| 9 | `sons/extraits/B1-02-stayin-alive.mp3` | 5.1 — Bee Gees — Stayin' Alive (intro rythmique) | 5 à 10 s | non | Droits à vérifier, lien seulement, Kinder télécharge lui-même : [recherche](https://www.youtube.com/results?search_query=Bee+Gees+—+Stayin'+Alive) |
| 10 | `sons/extraits/B1-04-theme-d-indiana-jones.mp3` | 5.1 — John Williams — Thème d'Indiana Jones (thème d'ouverture) | 5 à 10 s | non | Droits à vérifier, lien seulement, Kinder télécharge lui-même : [recherche](https://www.youtube.com/results?search_query=John+Williams+—+Thème+d'Indiana+Jones) |
| 11 | `sons/extraits/B1-05-papaoutai.mp3` | 5.1 — Stromae — Papaoutai (refrain) | 5 à 10 s | non | Droits à vérifier, lien seulement, Kinder télécharge lui-même : [recherche](https://www.youtube.com/results?search_query=Stromae+—+Papaoutai) |
| 12 | `sons/extraits/B1-06-i-will-survive.mp3` | 5.1 — Gloria Gaynor — I Will Survive (intro au piano) | 5 à 10 s | non | Droits à vérifier, lien seulement, Kinder télécharge lui-même : [recherche](https://www.youtube.com/results?search_query=Gloria+Gaynor+—+I+Will+Survive) |
| 13 | `sons/extraits/B1-01-comme-d-habitude.mp3` | 5.1 — Claude François — Comme d'habitude (refrain) | 5 à 10 s | non | Droits à vérifier, lien seulement, Kinder télécharge lui-même : [recherche](https://www.youtube.com/results?search_query=Claude+François+—+Comme+d'habitude) |
| 14 | `sons/extraits/B1-03-envole-moi.mp3` | 5.1 — Jean-Jacques Goldman — Envole-moi (refrain « Envole-moi » (album Positif)) | 5 à 10 s | non | Droits à vérifier, lien seulement, Kinder télécharge lui-même : [recherche](https://www.youtube.com/results?search_query=Jean-Jacques+Goldman+—+Envole-moi) |
| 15 | `sons/extraits/B1-07-goldorak-generique.mp3` | 5.1 — Noam — Goldorak (générique) (refrain) | 5 à 10 s | non | Droits à vérifier, lien seulement, Kinder télécharge lui-même : [recherche](https://www.youtube.com/results?search_query=Noam+—+Goldorak+(générique)) |
| 16 | `sons/extraits/B1-08-je-danse-le-mia.mp3` | 5.1 — IAM — Je danse le mia (intro) | 5 à 10 s | non | Droits à vérifier, lien seulement, Kinder télécharge lui-même : [recherche](https://www.youtube.com/results?search_query=IAM+—+Je+danse+le+mia) |
| 17 | `sons/extraits/A2-01-alexandrie-alexandra.mp3` | 5.1 — Claude François — Alexandrie Alexandra (refrain) | 5 à 10 s | non | Droits à vérifier, lien seulement, Kinder télécharge lui-même : [recherche](https://www.youtube.com/results?search_query=Claude+François+—+Alexandrie+Alexandra) |
| 18 | `sons/extraits/A2-02-liberee-delivree.mp3` | 5.1 — Anaïs Delva — Libérée, délivrée (refrain) | 5 à 10 s | non | Droits à vérifier, lien seulement, Kinder télécharge lui-même : [recherche](https://www.youtube.com/results?search_query=Anaïs+Delva+—+Libérée,+délivrée) |
| 19 | `sons/extraits/A2-03-happy.mp3` | 5.1 — Pharrell Williams — Happy (refrain (« Because I'm happy »)) | 5 à 10 s | non | Droits à vérifier, lien seulement, Kinder télécharge lui-même : [recherche](https://www.youtube.com/results?search_query=Pharrell+Williams+—+Happy) |
| 20 | `sons/extraits/A2-04-hakuna-matata.mp3` | 5.1 — Timon et Pumbaa — Hakuna Matata (refrain) | 5 à 10 s | non | Droits à vérifier, lien seulement, Kinder télécharge lui-même : [recherche](https://www.youtube.com/results?search_query=Timon+et+Pumbaa+—+Hakuna+Matata) |
| 21 | `sons/extraits/A2-05-bohemian-rhapsody.mp3` | 5.1 — Queen — Bohemian Rhapsody (début au piano) | 5 à 10 s | non | Droits à vérifier, lien seulement, Kinder télécharge lui-même : [recherche](https://www.youtube.com/results?search_query=Queen+—+Bohemian+Rhapsody) |
| 22 | `sons/extraits/A2-07-theme-de-james-bond.mp3` | 5.1 — Monty Norman — Thème de James Bond (riff de guitare d'ouverture) | 5 à 10 s | non | Droits à vérifier, lien seulement, Kinder télécharge lui-même : [recherche](https://www.youtube.com/results?search_query=Monty+Norman+—+Thème+de+James+Bond) |
| 23 | `sons/extraits/A2-08-djadja.mp3` | 5.1 — Aya Nakamura — Djadja (refrain) | 5 à 10 s | non | Droits à vérifier, lien seulement, Kinder télécharge lui-même : [recherche](https://www.youtube.com/results?search_query=Aya+Nakamura+—+Djadja) |
| 24 | `sons/extraits/A2-06-ne-en-17-a-leidenstadt.mp3` | 5.1 — Fredericks Goldman Jones — Né en 17 à Leidenstadt (premières notes) | 5 à 10 s | non | Droits à vérifier, lien seulement, Kinder télécharge lui-même : [recherche](https://www.youtube.com/results?search_query=Fredericks+Goldman+Jones+—+Né+en+17+à+Leidenstadt) |
| 25 | `sons/extraits/B2-02-nuit-de-folie.mp3` | 5.1 — Début de Soirée — Nuit de folie (refrain) | 5 à 10 s | non | Droits à vérifier, lien seulement, Kinder télécharge lui-même : [recherche](https://www.youtube.com/results?search_query=Début+de+Soirée+—+Nuit+de+folie) |
| 26 | `sons/extraits/B2-03-uptown-funk.mp3` | 5.1 — Mark Ronson / Bruno Mars — Uptown Funk (intro) | 5 à 10 s | non | Droits à vérifier, lien seulement, Kinder télécharge lui-même : [recherche](https://www.youtube.com/results?search_query=Mark+Ronson+/+Bruno+Mars+—+Uptown+Funk) |
| 27 | `sons/extraits/B2-04-theme-de-retour-vers-le-futur.mp3` | 5.1 — Alan Silvestri — Thème de Retour vers le futur (fanfare) | 5 à 10 s | non | Droits à vérifier, lien seulement, Kinder télécharge lui-même : [recherche](https://www.youtube.com/results?search_query=Alan+Silvestri+—+Thème+de+Retour+vers+le+futur) |
| 28 | `sons/extraits/B2-05-quelque-chose-de-tennessee.mp3` | 5.1 — Johnny Hallyday — Quelque chose de Tennessee (refrain (single de décembre 1985, album Rock'n'Roll Attitude, signé Michel Berger)) | 5 à 10 s | non | Droits à vérifier, lien seulement, Kinder télécharge lui-même : [recherche](https://www.youtube.com/results?search_query=Johnny+Hallyday+—+Quelque+chose+de+Tennessee) |
| 29 | `sons/extraits/B2-06-le-telephone-pleure.mp3` | 5.1 — Claude François — Le Téléphone pleure (refrain « Le téléphone pleure ») | 5 à 10 s | non | Droits à vérifier, lien seulement, Kinder télécharge lui-même : [recherche](https://www.youtube.com/results?search_query=Claude+François+—+Le+Téléphone+pleure) |
| 30 | `sons/extraits/B2-07-rasputin.mp3` | 5.1 — Boney M. — Rasputin (intro) | 5 à 10 s | non | Droits à vérifier, lien seulement, Kinder télécharge lui-même : [recherche](https://www.youtube.com/results?search_query=Boney+M.+—+Rasputin) |
| 31 | `sons/extraits/B2-08-shape-of-you.mp3` | 5.1 — Ed Sheeran — Shape of You (intro) | 5 à 10 s | non | Droits à vérifier, lien seulement, Kinder télécharge lui-même : [recherche](https://www.youtube.com/results?search_query=Ed+Sheeran+—+Shape+of+You) |
| 32 | `sons/extraits/B2-01-paroles-paroles.mp3` | 5.1 — Dalida et Alain Delon — Paroles, paroles (début du dialogue) | 5 à 10 s | non | Droits à vérifier, lien seulement, Kinder télécharge lui-même : [recherche](https://www.youtube.com/results?search_query=Dalida+et+Alain+Delon+—+Paroles,+paroles) |
| 33 | `sons/blindtest/L1-01-que-je-t-aime.mp3` | 5.3 — Johnny Hallyday — Que je t'aime (refrain) | 30 s | non | Droits à vérifier, lien seulement, Kinder télécharge lui-même : [recherche](https://www.youtube.com/results?search_query=Johnny+Hallyday+—+Que+je+t'aime) |
| 34 | `sons/blindtest/L1-02-waterloo.mp3` | 5.3 — ABBA — Waterloo (refrain) | 30 s | non | Droits à vérifier, lien seulement, Kinder télécharge lui-même : [recherche](https://www.youtube.com/results?search_query=ABBA+—+Waterloo) |
| 35 | `sons/blindtest/L1-05-l-aventurier.mp3` | 5.3 — Indochine — L'Aventurier (refrain) | 30 s | non | Droits à vérifier, lien seulement, Kinder télécharge lui-même : [recherche](https://www.youtube.com/results?search_query=Indochine+—+L'Aventurier) |
| 36 | `sons/blindtest/L1-06-thriller.mp3` | 5.3 — Michael Jackson — Thriller (intro) | 30 s | non | Droits à vérifier, lien seulement, Kinder télécharge lui-même : [recherche](https://www.youtube.com/results?search_query=Michael+Jackson+—+Thriller) |
| 37 | `sons/blindtest/L1-09-alors-on-danse.mp3` | 5.3 — Stromae — Alors on danse (refrain) | 30 s | non | Droits à vérifier, lien seulement, Kinder télécharge lui-même : [recherche](https://www.youtube.com/results?search_query=Stromae+—+Alors+on+danse) |
| 38 | `sons/blindtest/L1-03-quand-la-musique-est-bonne.mp3` | 5.3 — Jean-Jacques Goldman — Quand la musique est bonne (refrain) | 30 s | non | Droits à vérifier, lien seulement, Kinder télécharge lui-même : [recherche](https://www.youtube.com/results?search_query=Jean-Jacques+Goldman+—+Quand+la+musique+est+bonne) |
| 39 | `sons/blindtest/L1-04-cette-annee-la.mp3` | 5.3 — Claude François — Cette année-là (refrain) | 30 s | non | Droits à vérifier, lien seulement, Kinder télécharge lui-même : [recherche](https://www.youtube.com/results?search_query=Claude+François+—+Cette+année-là) |
| 40 | `sons/blindtest/L1-07-l-assasymphonie.mp3` | 5.3 — Mozart, l'opéra rock — L'Assasymphonie (refrain) | 30 s | non | Droits à vérifier, lien seulement, Kinder télécharge lui-même : [recherche](https://www.youtube.com/results?search_query=Mozart,+l'opéra+rock+—+L'Assasymphonie) |
| 41 | `sons/blindtest/L1-08-pour-que-tu-m-aimes-encore.mp3` | 5.3 — Céline Dion — Pour que tu m'aimes encore (refrain) | 30 s | non | Droits à vérifier, lien seulement, Kinder télécharge lui-même : [recherche](https://www.youtube.com/results?search_query=Céline+Dion+—+Pour+que+tu+m'aimes+encore) |
| 42 | `sons/blindtest/L1-10-get-lucky.mp3` | 5.3 — Daft Punk — Get Lucky (intro) | 30 s | non | Droits à vérifier, lien seulement, Kinder télécharge lui-même : [recherche](https://www.youtube.com/results?search_query=Daft+Punk+—+Get+Lucky) |
| 43 | `sons/blindtest/L2-02-le-lundi-au-soleil.mp3` | 5.3 — Claude François — Le Lundi au soleil (refrain) | 30 s | non | Droits à vérifier, lien seulement, Kinder télécharge lui-même : [recherche](https://www.youtube.com/results?search_query=Claude+François+—+Le+Lundi+au+soleil) |
| 44 | `sons/blindtest/L2-06-i-wanna-dance-with-somebody.mp3` | 5.3 — Whitney Houston — I Wanna Dance with Somebody (refrain) | 30 s | non | Droits à vérifier, lien seulement, Kinder télécharge lui-même : [recherche](https://www.youtube.com/results?search_query=Whitney+Houston+—+I+Wanna+Dance+with+Somebody) |
| 45 | `sons/blindtest/L2-10-don-t-start-now.mp3` | 5.3 — Dua Lipa — Don't Start Now (refrain) | 30 s | non | Droits à vérifier, lien seulement, Kinder télécharge lui-même : [recherche](https://www.youtube.com/results?search_query=Dua+Lipa+—+Don't+Start+Now) |
| 46 | `sons/blindtest/L2-01-l-envie.mp3` | 5.3 — Johnny Hallyday — L'envie (refrain) | 30 s | non | Droits à vérifier, lien seulement, Kinder télécharge lui-même : [recherche](https://www.youtube.com/results?search_query=Johnny+Hallyday+—+L'envie) |
| 47 | `sons/blindtest/L2-03-la-bas.mp3` | 5.3 — Jean-Jacques Goldman et Sirima — Là-bas (début du duo) | 30 s | non | Droits à vérifier, lien seulement, Kinder télécharge lui-même : [recherche](https://www.youtube.com/results?search_query=Jean-Jacques+Goldman+et+Sirima+—+Là-bas) |
| 48 | `sons/blindtest/L2-04-un-autre-monde.mp3` | 5.3 — Téléphone — Un autre monde (premiers couplets) | 30 s | non | Droits à vérifier, lien seulement, Kinder télécharge lui-même : [recherche](https://www.youtube.com/results?search_query=Téléphone+—+Un+autre+monde) |
| 49 | `sons/blindtest/L2-07-libertine.mp3` | 5.3 — Mylène Farmer — Libertine (refrain) | 30 s | non | Droits à vérifier, lien seulement, Kinder télécharge lui-même : [recherche](https://www.youtube.com/results?search_query=Mylène+Farmer+—+Libertine) |
| 50 | `sons/blindtest/L2-08-jour-1.mp3` | 5.3 — Louane — Jour 1 (refrain) | 30 s | non | Droits à vérifier, lien seulement, Kinder télécharge lui-même : [recherche](https://www.youtube.com/results?search_query=Louane+—+Jour+1) |
| 51 | `sons/blindtest/L2-09-six-pieds-sous-terre.mp3` | 5.3 — Mozart, l'opéra rock — Six pieds sous terre (refrain) | 30 s | non | Droits à vérifier, lien seulement, Kinder télécharge lui-même : [recherche](https://www.youtube.com/results?search_query=Mozart,+l'opéra+rock+—+Six+pieds+sous+terre) |
| 52 | `sons/blindtest/L2-05-marcia-baila.mp3` | 5.3 — Les Rita Mitsouko — Marcia Baïla (refrain) | 30 s | non | Droits à vérifier, lien seulement, Kinder télécharge lui-même : [recherche](https://www.youtube.com/results?search_query=Les+Rita+Mitsouko+—+Marcia+Baïla) |

## 3. Sons d'habillage : sources libres (facultatif, à valider par Kinder)

Seule la licence de chaque bibliothèque a été vérifiée par recherche ; **aucun fichier précis n'a été vérifié**. Avant de retenir un fichier, lire sa licence sur sa page.

| Nom du fichier | Usage | Durée conseillée | Synthèse | Source proposée |
|---|---|---|---|---|
| `jingle.mp3` | Début de manche | 2 à 4 s | oui | À trouver. Piste : [OpenGameArt, win jingle (Fupi, CC0 d'après la page)](https://opengameart.org/content/win-jingle) |
| `fanfare.mp3` | Victoire, moment fort | 3 à 5 s | oui | À trouver. Piste : [OpenGameArt, fanfare 01](https://opengameart.org/content/fanfare-01), licence à lire ; ou [Commons, Fanfare (music)](https://c.enwp.org/wiki/Category:Fanfare_(music)), licence fichier par fichier |
| `bonne.mp3` | Bonne réponse | ≈ 1 s | oui | À trouver. Piste : [Mixkit, game show](https://mixkit.co/free-sound-effects/game-show/) (licence Mixkit, gratuite) |
| `mauvaise.mp3` | Mauvaise réponse | ≈ 1 s | oui | À trouver. Même piste Mixkit |
| `applaudissements.mp3` | Célébration | 3 à 5 s | oui (bruit) | À trouver. Pistes : Mixkit, ou Freesound filtré sur CC0 (recherche « applause ») ; la licence varie par fichier (un jingle trouvé y était en CC BY, pas CC0) |
| `fin.mp3` | Fin de chrono | ≈ 1 s | oui | À trouver. Même piste Mixkit |

Licences vérifiées par recherche : [Pixabay](https://pixabay.com/service/faq/) (effets sonores gratuits, sans mention obligatoire, licence propre à Pixabay et non CC0 ; vérifier le fichier, qui peut contenir des éléments de tiers) ; Mixkit (licence Mixkit, gratuite) ; OpenGameArt et Freesound (licence variable par fichier : lire chaque page).

## 4. Méthode proposée (rien d'exécuté)

1. Kinder choisit les versions (original, version live ou radio), les télécharge lui-même.
2. On relève ensemble le minutage (début du refrain, de l'intro…) ; coupe : 5 à 10 s en 5.1, 30 s en 5.3.
3. Nommage exact de la colonne « Fichier attendu », dépôt dans `assets/sons/extraits/` et `assets/sons/blindtest/`.
4. Contrôle : « Recharger le contenu », la liste `A-PRODUIRE.md` se vide.
5. Priorité si le temps manque : 5.1 d'abord (8 extraits d'une playlist suffisent pour tester la TV), le blind-test peut garder la liste 1 seule (la liste 2 est un remplacement).

## 5. Décisions à demander à Kinder

1. Veut-il télécharger lui-même les 52 extraits, ou en limiter le nombre pour le test du 22/12 (par exemple une playlist de 5.1 et la liste 1 du blind-test) ?
2. Quelle version de chaque chanson (originale, live, radio) prend-il, et d'où la télécharge-t-il (achat, bibliothèque personnelle, autre) ?
3. Accepte-t-il que les extraits restent hors dépôt GitHub (droits d'auteur) et soient simplement copiés dans `assets/sons/` sur le PC de régie ?
4. Les thèmes et jingles sans interprète fixe (SNCF 4 notes, Star Wars, James Bond, Indiana Jones, Retour vers le futur) : les garde-t-on, ou les remplace-t-on par des morceaux plus simples à trouver ?
5. Veut-il remplacer les 6 sons de synthèse par de vrais sons libres, ou la synthèse rétro lui convient-elle ?
6. Parmi les sons d'habillage de `docs/06-sequences-animations.md` §4 (générique, buzzer par équipe, tic-tac, jackpot, défaite humoristique), lesquels veut-il vraiment ?
7. Acceptera-t-il une licence avec mention du créateur (CC BY) pour les sons d'habillage, ou uniquement CC0 / licence sans mention ?
8. Les 3 références sonores (R31-S6, R32-D3, R33-8) restent-elles des images, ou veut-il une évolution de l'appli pour jouer de vrais extraits ?
