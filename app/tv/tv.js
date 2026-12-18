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
let INFO = null;
fetch('/api/info').then((r) => r.json()).then((i) => { INFO = i; if (Regie.vue) rendre(Regie.vue); }).catch(() => {});

// Visuels validés (assets/visuels/), chacun en 1920x1080 : centre (cx, cy) du motif, pour le recadrer dans l'affiche
const VISUELS = {
  logo: ['visuels/01-logo.png', 960, 525],
  cinema: ['visuels/04-motif-cinema.png', 959, 525], burger: ['visuels/04-motif-burger.png', 945, 539],
  references: ['visuels/04-motif-references.png', 1021, 539], culture: ['visuels/04-motif-culture.png', 960, 541],
  musique: ['visuels/04-motif-musique.png', 958, 539], finale: ['visuels/04-motif-finale.png', 1055, 517],
  gains: ['finale/gains.png', 905, 563],
};
function affiche(nom, w, h, s, rot, testid) {
  const [f, cx, cy] = VISUELS[nom];
  return `<div class="affiche" data-visuel="${nom}"${testid ? ` data-testid="${testid}"` : ''} style="--w:${w}px;--h:${h}px;--s:${s};--cx:${cx};--cy:${cy};--rot:${rot}deg;background-image:url(${asset(f)})"></div>`;
}
const bandeauVHS = (html, testid) => `<div class="bandeau-vhs"${testid ? ` data-testid="${testid}"` : ''}>${html}</div>`;

const RENDUS = {
  lancement: (e, ph, vue) => `<div class="lancement-scene">
      <h1 class="sr-seul" data-testid="titre">${esc(e.data?.titre || 'PUGET TV SHOW')}</h1>
      ${affiche('logo', 900, 560, 0.85, -3, 'logo')}
      <div class="sous-titre vhs-titre">Le grand jeu télévisé de la famille</div></div>
    ${bandeauVHS(INFO ? `Télécommande : <b>${esc(INFO.telecommande)}</b>` : 'Émission de Noël — en direct du salon', INFO ? 'adresse' : '')}`,
  univers: (e, ph, vue) => {
    const nums = vue.conducteur.filter((x) => x.kind === 'univers'), n = nums.findIndex((x) => x.id === e.id) + 1;
    return `<div class="univers-scene"><div class="univers-texte">
        <div class="univers-num">Univers ${n} sur ${nums.length}</div>
        <h1 class="titre-geant" data-testid="titre">${esc(e.data.titre)}</h1>
        ${e.data.duree_min ? `<div class="univers-duree">${e.data.duree_min} minutes</div>` : ''}</div>
      ${VISUELS[e.univers] ? affiche(e.univers, 780, 780, 0.82, 3) : ''}</div>`;
  },
  sequence: (e) => `<div class="surtitre">Séquence ${esc(e.data.id)}</div><h1 class="titre-grand" data-testid="titre">${esc(e.data.titre)}</h1>` +
    (e.data.a_definir ? '<div class="sous-titre">Bientôt…</div>' : ''),
};

// Écrans d'ambiance (fond rouge à damier) et temps forts en cassette VHS (D89) ; tous les autres : bleu nuit uni
const FOND_DAMIER = ['lancement', 'univers', 'sequence'];
const VHS = ['lancement', 'finale_intro', 'cloture'];
// Transition en bandeau (univers, séquences, classements) ; les écrans de question n'ont que la petite entrée
const BALAYAGE = ['lancement', 'univers', 'sequence', 'classement', 'finale_intro', 'cloture'];

// La barre des scores reste visible partout sauf aux écrans d'univers, de classement et de finale (qui montrent déjà les scores)
const SANS_BARRE = ['univers', 'classement', 'cloture', 'finale', 'finale_fin', 'essai'];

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
    const nouveaux = j.slice(journalVu);   // la finale ajoute les points des deux équipes d'un coup
    const el = document.getElementById('annonce');
    el.textContent = nouveaux.map((d) => `${d.delta > 0 ? '+' : ''}${d.delta} ${vue.equipes[d.equipe]}`).join('\n');
    el.className = 'vu ' + (nouveaux.every((d) => d.delta < 0) ? 'neg' : '') + (nouveaux.length > 1 ? ' double' : '');
    clearTimeout(annoncer.t); annoncer.t = setTimeout(() => (el.className = ''), 2500);
  }
  journalVu = j.length;
}

function rendre(vue) {
  const p = vue.etat.pos, e = vue.conducteur[p.etape];
  if ($ecran.dataset.etape !== e.id) {   // nouvel écran : petite transition d'entrée (+ bandeau pour les temps forts)
    $ecran.classList.remove('entree'); void $ecran.offsetWidth; $ecran.classList.add('entree');
    if (BALAYAGE.includes(e.kind) && $ecran.dataset.etape) {
      const b = document.getElementById('balayage'); b.classList.remove('va'); void b.offsetWidth; b.classList.add('va');
    }
  }
  $scene.dataset.fond = FOND_DAMIER.includes(e.kind) ? 'damier' : 'nuit';
  $scene.dataset.vhs = VHS.includes(e.kind) ? '1' : '';
  $ecran.dataset.univers = e.univers || '';
  $ecran.dataset.kind = e.kind;
  $ecran.dataset.etape = e.id;
  $ecran.dataset.phase = p.phase;
  const f = RENDUS[e.kind];
  $ecran.innerHTML = (f ? f(e, p.phase, vue) : `<h1 class="titre-geant" data-testid="titre">${esc(e.titre)}</h1>`) +
    (SANS_BARRE.includes(e.kind) ? '' : barreScores(vue));
  annoncer(vue);
}
