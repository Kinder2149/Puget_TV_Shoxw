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
