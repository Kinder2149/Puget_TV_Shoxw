const $ecran = document.getElementById('ecran');
const $scene = document.getElementById('scene');
const esc = (t) => String(t ?? '').replace(/[&<>"]/g, (c) => ({ '&': '&amp;', '<': '&lt;', '>': '&gt;', '"': '&quot;' }[c]));
const asset = (p) => '/assets/' + p;

function ajuster() {
  const k = Math.min(innerWidth / 1920, innerHeight / 1080);
  $scene.style.transform = `scale(${k})`;
  $scene.style.left = (innerWidth - 1920 * k) / 2 + 'px';
  $scene.style.top = (innerHeight - 1080 * k) / 2 + 'px';
}
addEventListener('resize', ajuster); ajuster();

// Chaque type d'écran a son rendu : (étape, phase, vue) -> HTML
const RENDUS = {
  lancement: (e) => `<h1 class="titre-geant">${esc(e.data?.titre || 'PUGET TV SHOW')}</h1><div class="sous-titre">Bienvenue !</div>`,
  univers: (e) => `<div class="surtitre">Univers</div><h1 class="titre-geant" data-testid="titre">${esc(e.data.titre)}</h1>` +
    (e.data.duree_min ? `<div class="sous-titre">${e.data.duree_min} min</div>` : ''),
  sequence: (e) => `<div class="surtitre">Séquence ${esc(e.data.id)}</div><h1 class="titre-grand" data-testid="titre">${esc(e.data.titre)}</h1>` +
    (e.data.a_definir ? '<div class="sous-titre">Bientôt…</div>' : ''),
};

function rendre(vue) {
  const p = vue.etat.pos, e = vue.conducteur[p.etape];
  $ecran.dataset.kind = e.kind;
  $ecran.dataset.etape = e.id;
  $ecran.dataset.phase = p.phase;
  const f = RENDUS[e.kind];
  $ecran.innerHTML = f ? f(e, p.phase, vue) : `<h1 class="titre-geant" data-testid="titre">${esc(e.titre)}</h1>`;
}
Regie.surChangement(rendre);
Regie.demarrer();
