Regie.surChangement((vue) => { rendre(vue); Son.surVue(vue); });

// Certains écrans changent d'eux-mêmes avec le temps (image masquée au bout de 10 s, fin du blind-test) :
// on redessine quand leur "signature" change, jamais à chaque instant (pour ne pas casser les animations).
function signature(vue) {
  const p = vue.etat.pos, e = vue.conducteur[p.etape];
  if (e.kind === 'images' && p.phase === 1) return restantMs(vue, e.id + '/principal', e.duree * 1000) > 0 ? 'v' : 'm';
  if (e.kind === 'blindtest' && p.phase === 1) {
    const b = vue.etat.blind && vue.etat.blind[e.id];
    if (!b || b.depuis == null) return 'arret';
    return Math.min(e.data.chansons.length, Math.floor((Regie.maintenant() - b.depuis) / 1000 / e.data.duree_extrait));
  }
  return '';
}
let derniereSignature = '';
setInterval(() => {
  const vue = Regie.vue; if (!vue) return;
  const sg = signature(vue);
  if (sg !== derniereSignature) { derniereSignature = sg; rendre(vue); }
}, 200);
Regie.demarrer();
