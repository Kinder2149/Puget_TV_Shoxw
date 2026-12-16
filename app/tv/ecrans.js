// Écrans des séquences. Chaque rendu : (étape, phase, vue) -> HTML.
const badgeEquipe = (eq, vue) => eq ? `<div class="badge-equipe ${eq}" data-testid="equipe-qui-joue">${esc(vue.equipes[eq])}</div>` : '';
const compteurDe = (e, vue) => (vue.etat.compteurs && vue.etat.compteurs[e.id]) || 0;
const compteurHTML = (e, vue, libelle) =>
  `<div class="compteur"><span class="lib">${libelle}</span><b data-testid="compteur">${compteurDe(e, vue)}</b></div>`;

RENDUS.liste30 = (e, ph, vue) => `${badgeEquipe(e.data.equipe, vue)}
  <div class="surtitre">Citez-en un maximum !</div>
  <h1 class="titre-grand sujet" data-testid="sujet">${esc(e.data.sujet)}</h1>
  ${chronoHTML(e, 'principal', vue, 'geant')}${compteurHTML(e, vue, 'Réponses valides')}`;

RENDUS.mime = (e, ph, vue) => `${badgeEquipe(e.data.equipe, vue)}
  <div class="surtitre">${esc(e.data.mode)}</div>
  <h1 class="titre-grand" data-testid="mode">${e.data.mode.toLowerCase().startsWith('mime') ? '🎭 À vous de mimer !' : '✏️ À vous de dessiner !'}</h1>
  ${chronoHTML(e, 'principal', vue, 'geant')}${compteurHTML(e, vue, 'Cartes trouvées')}`;

RENDUS.relais = (e, ph, vue) => `${badgeEquipe(e.data.equipe, vue)}
  <div class="surtitre">Relais de l'information</div>
  <h1 class="titre-grand" data-testid="genre">${esc(e.data.genre)}</h1>
  ${ph === 0 ? chronoHTML(e, 'principal', vue, 'geant')
    : `<div class="reponse" data-testid="reponse">${esc(e.data.element)}</div>`}`;

RENDUS.compteur = (e, ph, vue) => {
  const q = (vue.etat.q43 && vue.etat.q43[e.id]) || { main: null, q: 0 };
  const question = e.data.questions[q.q % e.data.questions.length];
  const bloc = (eq) => `<div class="duo ${eq} ${q.main === eq ? 'main' : ''}" data-testid="duo-${eq}">
      <div class="nom">${esc(vue.equipes[eq])}</div>${chronoHTML(e, eq, vue, 'grand')}
      <div class="main-tag">${q.main === eq ? '✋ La main' : ''}</div></div>`;
  return `<div class="surtitre">Quiz à compteur</div>
    <div class="duos">${bloc('rouge')}${bloc('turquoise')}</div>
    <div class="question-grande" data-testid="question">${q.main ? esc(question.question) : 'Quelle équipe commence ?'}</div>`;
};

// ---------------------------------------------------------------- écrans de questions (étape 5)
const carteEpoque = (ep) => ep ? `<div class="carte-epoque" data-testid="epoque">${esc(ep)}</div>` : '';

RENDUS.qcm = (e, ph, vue) => {
  const d = e.data, lettres = ['A', 'B', 'C', 'D'];
  return `${badgeEquipe(d.equipe, vue)}
    <div class="question-grande" data-testid="question">${esc(d.question)}</div>
    <div class="reponses-qcm">${d.reponses.map((r, i) => `
      <div class="rep ${ph === 1 ? (i === d.bonne ? 'bonne' : 'ecartee') : ''}" data-testid="rep-${i}"><span class="lettre">${lettres[i]}</span>${esc(r)}</div>`).join('')}</div>`;
};

RENDUS.ouverte = (e, ph, vue) => `${carteEpoque(e.data.epoque)}
  ${e.data.pouvoir ? `<div class="pouvoir" data-testid="pouvoir">${esc(e.data.pouvoir)}</div>` : ''}
  ${e.data.image ? `<img class="visuel" src="${asset(e.data.image)}" alt="">` : ''}
  <div class="question-grande" data-testid="question">${esc(e.data.question)}</div>
  ${ph === 1 ? `<div class="reponse" data-testid="reponse">${esc(e.data.reponse)}</div>` : ''}`;

RENDUS.pieges = (e, ph, vue) => `<div class="surtitre">Question piège</div>
  <div class="question-grande" data-testid="question">${esc(e.data.question)}</div>
  <div class="reponses-qcm trois">${e.data.propositions.map((r, i) => `<div class="rep" data-testid="prop-${i}">${esc(r)}</div>`).join('')}</div>
  ${ph === 1 ? `<div class="reponse" data-testid="reponse">${esc(e.data.reponse)}</div>` : ''}`;

RENDUS.reference = (e, ph, vue) => `<div class="surtitre">${esc(e.data.mode)}</div>${carteEpoque(e.data.epoque)}
  ${e.data.forme === 'slogan' ? `<div class="slogan" data-testid="slogan">${esc(e.data.slogan)}</div>`
    : `<img class="visuel grand-visuel" data-testid="visuel" src="${asset(e.data.image)}" alt="">`}
  ${ph === 1 ? `<div class="reponse" data-testid="reponse">${esc(e.data.reponse)}</div>` : ''}`;

// 2.3 : phase 0 = prêt ; 1 = image (chrono 10 s, masquée ensuite) ; puis question / réponse pour chaque détail
RENDUS.images = (e, ph, vue) => {
  const d = e.data;
  if (ph === 0) return `${badgeEquipe(d.equipe, vue)}<div class="surtitre">Ouvrez bien les yeux !</div>
    <h1 class="titre-grand" data-testid="pret">Observez l'image… ${e.duree} secondes</h1>`;
  if (ph === 1) {
    const ms = restantMs(vue, e.id + '/principal', e.duree * 1000);
    return `${badgeEquipe(d.equipe, vue)}${ms > 0
      ? `<img class="visuel grand-visuel" data-testid="image-visible" src="${asset(d.image)}" alt="">`
      : '<div class="masquee" data-testid="image-masquee">L\'image a disparu !</div>'}
      ${chronoHTML(e, 'principal', vue, 'petit')}`;
  }
  const k = Math.floor((ph - 2) / 2), q = d.questions[k], reponse = (ph - 2) % 2 === 1;
  return `${badgeEquipe(d.equipe, vue)}<div class="surtitre">Question ${k + 1} / ${d.questions.length}</div>
    <div class="question-grande" data-testid="question">${esc(q.question)}</div>
    ${reponse ? `<div class="reponse" data-testid="reponse">${esc(q.reponse)}</div>` : ''}`;
};

// ---------------------------------------------------------------- écrans Culture (étape 6)
const nombreFr = (n) => n == null ? '—' : Number(n).toLocaleString('fr-FR');

RENDUS.estimation = (e, ph, vue) => {
  const d = e.data, v = (vue.etat.estimations && vue.etat.estimations[e.id]) || {};
  const ecart = (eq) => Math.abs(v[eq] - d.reponse);
  const pret = v.rouge != null && v.turquoise != null;
  const mini = pret ? Math.min(ecart('rouge'), ecart('turquoise')) : null;
  const carte = (eq) => {
    const gagne = ph === 1 && pret && ecart(eq) === mini;
    return `<div class="estim ${eq} ${gagne ? 'gagnant' : ''} ${ph === 1 && pret && !gagne ? 'perdant' : ''}" data-testid="estim-${eq}">
      <div class="nom">${esc(vue.equipes[eq])}</div>
      <div class="val">${ph === 1 || v[eq] == null ? (v[eq] == null ? '…' : nombreFr(v[eq])) : '✔'}</div>
      ${ph === 1 && pret ? `<div class="ecart">${ecart(eq) === 0 ? 'EXACT !' : 'à ' + nombreFr(ecart(eq)) + ' ' + esc(d.unite || '')}</div>` : '<div class="ecart"></div>'}</div>`;
  };
  return `<div class="surtitre">Estimation</div>
    <div class="question-grande" data-testid="question">${esc(d.question)}</div>
    <div class="estims">${carte('rouge')}${carte('turquoise')}</div>
    ${ph === 1 ? `<div class="reponse" data-testid="reponse">${nombreFr(d.reponse)} ${esc(d.unite || '')}</div>` : ''}`;
};

RENDUS.plusmoins = (e, ph, vue) => {
  const d = e.data;
  return `<div class="surtitre">Plus ou moins</div>
    <div class="question-grande" data-testid="question">${esc(d.question)}</div>
    <div class="chiffre-annonce" data-testid="chiffre">${nombreFr(d.chiffre)} ${esc(d.unite || '')}</div>
    ${ph === 1 ? `<div class="verdict ${d.reponse}" data-testid="verdict">${d.reponse === 'plus' ? '▲ PLUS' : '▼ MOINS'}</div>
      <div class="reponse petite">${nombreFr(d.valeur)} ${esc(d.unite || '')}</div>`
      : '<div class="surtitre" style="margin-top:50px">Plus ou moins ?</div>'}`;
};

const ORDRE_MELANGE = [2, 4, 1, 3, 0];   // ordre d'affichage avant correction (jamais l'ordre juste)

RENDUS.timeline = (e, ph, vue) => {
  const d = e.data;
  if (ph === 0) {
    return `<div class="surtitre">Timeline — ${esc(d.titre)}</div><h1 class="titre-grand">Remettez dans l'ordre chronologique</h1>
      <div class="cartes-tl">${ORDRE_MELANGE.map((i) => `<div class="carte-tl" data-testid="carte-melangee">${esc(d.cartes[i].texte)}</div>`).join('')}</div>
      ${chronoHTML(e, 'principal', vue, 'petit')}`;
  }
  return `<div class="surtitre">Timeline — correction</div>
    <div class="cartes-tl ordre" data-testid="timeline">${d.cartes.map((c, i) => i < ph
      ? `<div class="carte-tl revelee" data-testid="carte-revelee"><div class="annee">${esc(c.annee)}</div>${esc(c.texte)}</div>`
      : `<div class="carte-tl cachee" data-testid="carte-cachee">?</div>`).join('')}</div>`;
};

// ---------------------------------------------------------------- musique (étape 7)
const equaliseur = '<div class="egaliseur"><i></i><i></i><i></i><i></i><i></i></div>';

RENDUS.quiz_musical = (e, ph, vue) => {
  const d = e.data, m = (vue.etat.musique && vue.etat.musique[e.id]) || { i: -1, revele: false };
  const x = m.i >= 0 ? d.extraits[m.i] : null;
  const jouant = vue.etat.son && vue.etat.son.nom === 'extrait' && x;
  return `${badgeEquipe(d.equipe, vue)}<div class="surtitre">Quiz musical</div>
    ${jouant ? equaliseur : '<div class="titre-grand" style="font-size:70px">Prêts ? Écoutez !</div>'}
    <div class="question-grande" data-testid="extrait-info">${x ? (m.revele ? esc(x.interprete) + ' — ' + esc(x.titre) : 'Extrait ' + (m.i + 1) + ' / ' + d.extraits.length) : ''}</div>
    ${chronoHTML(e, 'principal', vue, 'grand')}${compteurHTML(e, vue, 'Extraits trouvés')}`;
};

RENDUS.blindtest = (e, ph, vue) => {
  const d = e.data, n = d.chansons.length;
  if (ph === 0) return `<div class="surtitre">Blind-test mémoire</div><h1 class="titre-grand">${n} chansons d'affilée</h1>
    <div class="sous-titre">Papier, crayon : notez les titres <b>dans l'ordre</b></div>`;
  if (ph === 1) {
    const b = vue.etat.blind && vue.etat.blind[e.id];
    const ecoule = b && b.depuis != null ? (Regie.maintenant() - b.depuis) / 1000 : null;
    const i = ecoule == null ? null : Math.floor(ecoule / d.duree_extrait);
    if (i != null && i < n) return `<div class="surtitre">Blind-test mémoire</div>${equaliseur}
      <div class="gros-numero" data-testid="piste">${i + 1}<small> / ${n}</small></div>
      <div class="barre-prog"><div data-blind-barre="${e.id}" style="width:${100 * ecoule / (n * d.duree_extrait)}%"></div></div>`;
    return `<div class="surtitre">Blind-test mémoire</div>
      <h1 class="titre-grand" data-testid="blind-etat">${ecoule != null ? 'Terminé ! Rendez vos feuilles.' : 'Prêts ?'}</h1>`;
  }
  const k = ph - 1;   // corrections : 1 chanson révélée par phase
  return `<div class="surtitre">Correction — titre par titre</div>
    <div class="liste-corr" data-testid="correction">${d.chansons.map((c, i) => `<div class="${i < k ? '' : 'cache'}" data-testid="${i < k ? 'corr-vue' : 'corr-cachee'}"><b>${i + 1}.</b>${i < k ? esc(c.interprete) + ' — ' + esc(c.titre) : '?'}</div>`).join('')}</div>`;
};
