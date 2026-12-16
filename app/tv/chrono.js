// Chronomètres affichés à la TV : calculés ici à partir de l'état du serveur (aucune dérive).
function restantMs(vue, cle, totalMs) {
  const c = vue.etat.chronos && vue.etat.chronos[cle];
  if (!c) return totalMs;
  if (c.depuis == null) return c.restant_ms;
  return Math.max(0, c.restant_ms - (Regie.maintenant() - c.depuis));
}

function formatChrono(ms) {
  const s = Math.ceil(ms / 1000);
  return `${Math.floor(s / 60)}:${String(s % 60).padStart(2, '0')}`;
}

// Un chronomètre : <div class="chrono" data-cle=… data-total=…>
function chronoHTML(etape, nom, vue, classe = '') {
  const cle = etape.id + '/' + nom, total = (etape.duree || 60) * 1000;
  const ms = restantMs(vue, cle, total);
  return `<div class="chrono ${classe}" data-cle="${cle}" data-total="${total}" data-testid="chrono-${nom}" data-ms="${Math.round(ms)}">${formatChrono(ms)}</div>`;
}

const dejaSonne = new Set();

function tic() {
  const vue = Regie.vue;
  if (!vue) return;
  document.querySelectorAll('.chrono').forEach((el) => {
    const ms = restantMs(vue, el.dataset.cle, +el.dataset.total);
    const t = formatChrono(ms);
    if (el.textContent !== t) el.textContent = t;
    el.dataset.ms = Math.round(ms);
    el.classList.toggle('urgent', ms > 0 && ms <= 10000);
    el.classList.toggle('fini', ms <= 0);
    const c = vue.etat.chronos && vue.etat.chronos[el.dataset.cle];
    el.classList.toggle('actif', !!(c && c.depuis != null && ms > 0));
    if (ms > 0) dejaSonne.delete(el.dataset.cle);
    else if (c && c.depuis != null && !dejaSonne.has(el.dataset.cle)) { dejaSonne.add(el.dataset.cle); Son.jouer('fin'); }   // temps écoulé
  });
}
setInterval(tic, 100);
