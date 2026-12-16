const $pos = document.getElementById('position');
const $co = document.getElementById('connexion');
document.getElementById('btn-suiv').onclick = () => Regie.agir({ type: 'suivant' });
document.getElementById('btn-prec').onclick = () => Regie.agir({ type: 'precedent' });
Regie.etatConnexion = (ok) => $co.classList.toggle('ok', ok);
Regie.surChangement((vue) => {
  const p = vue.etat.pos, e = vue.conducteur[p.etape];
  $pos.textContent = `${p.etape + 1}/${vue.conducteur.length} — ${e.titre}`;
});
Regie.demarrer();
