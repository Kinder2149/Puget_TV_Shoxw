const $ecran = document.getElementById('ecran');
const $scene = document.getElementById('scene');

function ajuster() {
  const k = Math.min(innerWidth / 1920, innerHeight / 1080);
  $scene.style.transform = `scale(${k})`;
  $scene.style.left = (innerWidth - 1920 * k) / 2 + 'px';
  $scene.style.top = (innerHeight - 1080 * k) / 2 + 'px';
}
addEventListener('resize', ajuster); ajuster();

function rendre(vue) {
  const e = vue.conducteur[vue.etat.pos.etape];
  $ecran.dataset.kind = e.kind;
  $ecran.dataset.etape = e.id;
  $ecran.dataset.phase = vue.etat.pos.phase;
  if (e.kind === 'lancement') {
    $ecran.innerHTML = '<h1 class="titre-geant">PUGET TV SHOW</h1><div class="sous-titre">Bienvenue !</div>';
  } else {
    $ecran.innerHTML = `<h1 class="titre-geant" data-testid="titre">${e.titre}</h1>`;
  }
}
Regie.surChangement(rendre);
Regie.demarrer();
