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
