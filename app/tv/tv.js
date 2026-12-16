const $ecran = document.getElementById('ecran');
const $scene = document.getElementById('scene');
const esc = (t) => String(t ?? '').replace(/[&<>"]/g, (c) => ({ '&': '&amp;', '<': '&lt;', '>': '&gt;', '"': '&quot;' }[c]));
const asset = (p) => '/assets/' + p;
// Image du contenu : si le fichier n'existe pas encore, un repère « image à venir » remplace l'image (sans erreur).
const IMAGES_ABSENTES = new Set();
function imageTV(chemin, classes, testid) {
  const attr = testid ? ` data-testid="${testid}"` : '';
  if (!chemin || IMAGES_ABSENTES.has(chemin)) {
    return `<div class="visuel ${classes} a-venir"${attr}>🖼️ Image à venir<small>${esc(chemin || '')}</small></div>`;
  }
  return `<img class="visuel ${classes}"${attr} src="${asset(chemin)}" alt="" data-chemin="${esc(chemin)}" onerror="imageAbsente(this)">`;
}
function imageAbsente(img) {
  IMAGES_ABSENTES.add(img.dataset.chemin);
  if (Regie.vue) rendre(Regie.vue);
}

function ajuster() {
  const k = Math.min(innerWidth / 1920, innerHeight / 1080);
  $scene.style.transform = `scale(${k})`;
  $scene.style.left = (innerWidth - 1920 * k) / 2 + 'px';
  $scene.style.top = (innerHeight - 1080 * k) / 2 + 'px';
}
addEventListener('resize', ajuster); ajuster();

// Chaque type d'écran a son rendu : (étape, phase, vue) -> HTML
const ICONES = { cinema: '🎬', burger: '🍔', references: '📺', culture: '🧠', musique: '🎵', finale: '🏆' };
let INFO = null;
fetch('/api/info').then((r) => r.json()).then((i) => { INFO = i; if (Regie.vue) rendre(Regie.vue); }).catch(() => {});

const RENDUS = {
  lancement: (e, ph, vue) => `<div class="etoiles">★ ★ ★</div><h1 class="titre-geant logo" data-testid="titre">${esc(e.data?.titre || 'PUGET TV SHOW')}</h1>
    <div class="sous-titre">Le grand jeu télévisé de la famille</div>
    ${INFO ? `<div class="adresse" data-testid="adresse">Télécommande : <b>${esc(INFO.telecommande)}</b></div>` : ''}`,
  univers: (e, ph, vue) => {
    const nums = vue.conducteur.filter((x) => x.kind === 'univers'), n = nums.findIndex((x) => x.id === e.id) + 1;
    return `<div class="univers-num">Univers ${n} / ${nums.length}</div><div class="icone-univers">${ICONES[e.univers] || '★'}</div>
      <h1 class="titre-geant" data-testid="titre">${esc(e.data.titre)}</h1>` + (e.data.duree_min ? `<div class="sous-titre">${e.data.duree_min} minutes</div>` : '');
  },
  sequence: (e) => `<div class="surtitre">Séquence ${esc(e.data.id)}</div><h1 class="titre-grand" data-testid="titre">${esc(e.data.titre)}</h1>` +
    (e.data.a_definir ? '<div class="sous-titre">Bientôt…</div>' : ''),
};

const SANS_BARRE = ['lancement', 'univers', 'sequence', 'classement', 'cloture', 'finale_intro', 'finale', 'finale_fin', 'essai'];

function barreScores(vue) {
  const t = vue.scores.total;
  return `<div class="barre-scores" data-testid="barre-scores">
    <div class="rouge">${esc(vue.equipes.rouge)} <b data-testid="bs-rouge">${t.rouge}</b></div>
    <div class="turquoise">${esc(vue.equipes.turquoise)} <b data-testid="bs-turquoise">${t.turquoise}</b></div></div>`;
}

function classement(e, phase, vue) {
  const t = vue.scores.total, u = vue.scores.par_univers[e.univers] || { rouge: 0, turquoise: 0 };
  const max = Math.max(1, t.rouge, t.turquoise);
  const col = (eq) => `<div class="col ${eq} ${t[eq] > t[eq === 'rouge' ? 'turquoise' : 'rouge'] ? 'premier' : ''}" data-testid="col-${eq}">
    <div class="delta" data-testid="delta-${eq}">${u[eq] ? (u[eq] > 0 ? '+' : '') + u[eq] + ' dans cet univers' : ''}</div>
    <div class="pts" data-testid="pts-${eq}">${t[eq]}</div>
    <div class="barre" style="height:${Math.max(40, 380 * Math.max(0, t[eq]) / max)}px"></div>
    <div class="nom">${esc(vue.equipes[eq])}</div></div>`;
  return `<div class="surtitre">Classement</div><h1 class="titre-grand" data-testid="titre">Après ${esc(e.data.titre)}</h1>
    <div class="classement">${col('rouge')}${col('turquoise')}</div>`;
}
RENDUS.classement = classement;

// Annonce brève des points marqués ou perdus
let journalVu = null;
function annoncer(vue) {
  const j = vue.etat.journal;
  if (journalVu !== null && j.length > journalVu) {
    const d = j[j.length - 1];
    const el = document.getElementById('annonce');
    el.textContent = `${d.delta > 0 ? '+' : ''}${d.delta} ${vue.equipes[d.equipe]}`;
    el.className = 'vu ' + (d.delta < 0 ? 'neg' : '');
    clearTimeout(annoncer.t); annoncer.t = setTimeout(() => (el.className = ''), 2500);
  }
  journalVu = j.length;
}

function rendre(vue) {
  const p = vue.etat.pos, e = vue.conducteur[p.etape];
  if ($ecran.dataset.etape !== e.id) {   // nouvel écran : petite transition d'entrée
    $ecran.classList.remove('entree'); void $ecran.offsetWidth; $ecran.classList.add('entree');
  }
  $ecran.dataset.univers = e.univers || '';
  $ecran.dataset.kind = e.kind;
  $ecran.dataset.etape = e.id;
  $ecran.dataset.phase = p.phase;
  const f = RENDUS[e.kind];
  $ecran.innerHTML = (f ? f(e, p.phase, vue) : `<h1 class="titre-geant" data-testid="titre">${esc(e.titre)}</h1>`) +
    (SANS_BARRE.includes(e.kind) ? '' : barreScores(vue));
  annoncer(vue);
}
