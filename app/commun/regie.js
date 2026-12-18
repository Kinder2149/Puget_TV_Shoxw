// Connexion commune TV / télécommande : flux en direct + envoi d'actions.
(function () {
  const R = { vue: null, decalage: 0, ecouteurs: [], connecte: false };

  R.maintenant = () => Date.now() + R.decalage; // heure du serveur
  R.surChangement = (f) => { R.ecouteurs.push(f); if (R.vue) f(R.vue); };

  function recevoir(vue) {
    R.decalage = vue.serveur_ms - Date.now();
    R.vue = vue;
    R.ecouteurs.forEach((f) => f(vue));
  }

  R.agir = async (action) => {
    const r = await fetch('/api/action', {
      method: 'POST', headers: { 'Content-Type': 'application/json' },
      body: JSON.stringify(action),
    });
    const v = await r.json();
    if (!v.erreur) recevoir(v);
    return v;
  };

  function ouvrir() {
    const es = new EventSource('/api/flux');
    es.onmessage = (e) => { R.connecte = true; recevoir(JSON.parse(e.data)); R.etatConnexion && R.etatConnexion(true); };
    es.onerror = () => { R.connecte = false; R.etatConnexion && R.etatConnexion(false); };
  }
  R.demarrer = ouvrir;
  // Une année s'écrit « 1969 » (ni espace des milliers, ni mot « année » derrière) ; les écarts se comptent en ans.
  R.estAnnee = (d) => d.unite === 'année' || (!d.unite && /(^|\s)année(\s|$)/i.test(d.question || ''));
  R.valeur = (d, n) => n == null ? '—' : R.estAnnee(d) ? String(n) : (Number(n).toLocaleString('fr-FR') + ' ' + (d.unite || '')).trim();
  R.ecart = (d, n) => !R.estAnnee(d) ? R.valeur(d, n) : n + (n > 1 ? ' ans' : ' an');
  // Une année s'écrit « 1969 » (ni espace des milliers, ni mot « année » derrière) ; les écarts se comptent en ans.
  R.estAnnee = (d) => d.unite === 'année' || (!d.unite && /(^|\s)année(\s|$)/i.test(d.question || ''));
  R.valeur = (d, n) => n == null ? '—' : R.estAnnee(d) ? String(n) : (Number(n).toLocaleString('fr-FR') + ' ' + (d.unite || '')).trim();
  R.ecart = (d, n) => !R.estAnnee(d) ? R.valeur(d, n) : n + (n > 1 ? ' ans' : ' an');
  window.Regie = R;
})();
