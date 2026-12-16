const $pos = document.getElementById('position');
const $co = document.getElementById('connexion');
const $cmd = document.getElementById('commandes');
const esc = (t) => String(t ?? '').replace(/[&<>"]/g, (c) => ({ '&': '&amp;', '<': '&lt;', '>': '&gt;', '"': '&quot;' }[c]));

document.getElementById('btn-suiv').onclick = () => Regie.agir({ type: 'suivant' });
document.getElementById('btn-prec').onclick = () => Regie.agir({ type: 'precedent' });
Regie.etatConnexion = (ok) => $co.classList.toggle('ok', ok);

// Tout bouton portant data-act envoie cette action au serveur.
document.addEventListener('click', async (ev) => {
  const b = ev.target.closest('[data-act]');
  if (!b) return;
  const r = await Regie.agir(JSON.parse(b.dataset.act));
  if (r.erreur) alert(r.erreur);
});
const act = (o) => `data-act='${JSON.stringify(o).replace(/'/g, '&#39;')}'`;

// Panneaux propres à chaque type d'écran : (étape, phase, vue) -> HTML
const PANNEAUX = {};

function panneauScores(e, vue) {
  const pts = e.points || 1;
  const ligne = (eq) => {
    const nom = vue.equipes[eq], total = vue.scores.total[eq];
    return `<div class="equipe ${eq}" data-testid="equipe-${eq}">
      <div class="nom">${esc(nom)} <b data-testid="score-${eq}">${total}</b></div>
      <div class="rangee">
        <button ${act({ type: 'points', equipe: eq, delta: -1 })} data-testid="moins-${eq}">−1</button>
        <button ${act({ type: 'points', equipe: eq, delta: 1 })} data-testid="plus1-${eq}">+1</button>
        ${pts > 1 ? `<button class="fort" ${act({ type: 'points', equipe: eq, delta: pts })} data-testid="plusn-${eq}">+${pts}</button>` : ''}
        <button class="bonus" ${act({ type: 'bonus', equipe: eq, delta: 1 })} data-testid="bonus-${eq}">Bonus +1</button>
        <button class="bonus" ${act({ type: 'bonus', equipe: eq, delta: -1 })} data-testid="malus-${eq}">Malus −1</button>
      </div></div>`;
  };
  return `<section class="bloc"><h3>Points</h3>${ligne('rouge')}${ligne('turquoise')}
    <button class="discret" ${act({ type: 'annuler_points' })} data-testid="annuler-points">↶ Annuler le dernier point</button></section>`;
}

function rendre(vue) {
  const p = vue.etat.pos, e = vue.conducteur[p.etape];
  $pos.textContent = `${p.etape + 1}/${vue.conducteur.length} — ${e.titre}`;
  const f = PANNEAUX[e.kind];
  const sansScores = ['lancement', 'essai'].includes(e.kind);
  $cmd.innerHTML = (f ? f(e, p.phase, vue) : '') + (sansScores ? '' : panneauScores(e, vue));
}
Regie.surChangement(rendre);
Regie.demarrer();
