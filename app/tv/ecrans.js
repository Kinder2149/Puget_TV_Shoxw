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

// ---------------------------------------------------------------- écrans de questions (étape 5)
const carteEpoque = (ep) => ep ? `<div class="carte-epoque" data-testid="epoque">${esc(ep)}</div>` : '';

RENDUS.qcm = (e, ph, vue) => {
  const d = e.data, lettres = ['A', 'B', 'C', 'D'];
  return `${badgeEquipe(d.equipe, vue)}
    <div class="question-grande" data-testid="question">${esc(d.question)}</div>
    <div class="reponses-qcm">${d.reponses.map((r, i) => `
      <div class="rep ${ph === 1 ? (i === d.bonne ? 'bonne' : 'ecartee') : ''}" data-testid="rep-${i}"><span class="lettre">${lettres[i]}</span>${esc(r)}</div>`).join('')}</div>`;
};

RENDUS.ouverte = (e, ph, vue) => `${carteEpoque(e.data.epoque)}
  ${e.data.pouvoir ? `<div class="pouvoir" data-testid="pouvoir">${esc(e.data.pouvoir)}</div>` : ''}
  ${e.data.image ? imageTV(e.data.image, '') : ''}
  <div class="question-grande" data-testid="question">${esc(e.data.question)}</div>
  ${ph === 1 ? `<div class="reponse" data-testid="reponse">${esc(e.data.reponse)}</div>` : ''}`;

RENDUS.pieges = (e, ph, vue) => `<div class="surtitre">Question piège</div>
  <div class="question-grande" data-testid="question">${esc(e.data.question)}</div>
  <div class="reponses-qcm trois">${e.data.propositions.map((r, i) => `<div class="rep" data-testid="prop-${i}">${esc(r)}</div>`).join('')}</div>
  ${ph === 1 ? `<div class="reponse" data-testid="reponse">${esc(e.data.reponse)}</div>` : ''}`;

RENDUS.reference = (e, ph, vue) => `<div class="surtitre">${esc(e.data.mode)}</div>${carteEpoque(e.data.epoque)}
  ${e.data.forme === 'slogan' ? `<div class="slogan" data-testid="slogan">${esc(e.data.slogan)}</div>`
    : `${e.data.question ? `<div class="question-grande" data-testid="question">${esc(e.data.question)}</div>` : ''}${imageTV(e.data.image, 'grand-visuel', 'visuel')}`}
  ${ph === 1 ? `<div class="reponse" data-testid="reponse">${esc(e.data.reponse)}</div>` : ''}`;

// 2.3 : phase 0 = prêt ; 1 = image (chrono 10 s, masquée ensuite) ; puis question / réponse pour chaque détail
RENDUS.images = (e, ph, vue) => {
  const d = e.data;
  if (ph === 0) return `${badgeEquipe(d.equipe, vue)}<div class="surtitre">Ouvrez bien les yeux !</div>
    <h1 class="titre-grand" data-testid="pret">Observez l'image… ${e.duree} secondes</h1>`;
  if (ph === 1) {
    const ms = restantMs(vue, e.id + '/principal', e.duree * 1000);
    return `${badgeEquipe(d.equipe, vue)}${ms > 0
      ? imageTV(d.image, 'grand-visuel', 'image-visible')
      : '<div class="masquee" data-testid="image-masquee">L\'image a disparu !</div>'}
      ${chronoHTML(e, 'principal', vue, 'petit')}`;
  }
  const k = Math.floor((ph - 2) / 2), q = d.questions[k], reponse = (ph - 2) % 2 === 1;
  return `${badgeEquipe(d.equipe, vue)}<div class="surtitre">Question ${k + 1} / ${d.questions.length}</div>
    <div class="question-grande" data-testid="question">${esc(q.question)}</div>
    ${reponse ? `<div class="reponse" data-testid="reponse">${esc(q.reponse)}</div>` : ''}`;
};

// ---------------------------------------------------------------- écrans Culture (étape 6)
const nombreFr = (n) => n == null ? '—' : Number(n).toLocaleString('fr-FR');

RENDUS.estimation = (e, ph, vue) => {
  const d = e.data, v = (vue.etat.estimations && vue.etat.estimations[e.id]) || {};
  const ecart = (eq) => Math.abs(v[eq] - d.reponse);
  const pret = v.rouge != null && v.turquoise != null;
  const mini = pret ? Math.min(ecart('rouge'), ecart('turquoise')) : null;
  const carte = (eq) => {
    const gagne = ph === 1 && pret && ecart(eq) === mini;
    return `<div class="estim ${eq} ${gagne ? 'gagnant' : ''} ${ph === 1 && pret && !gagne ? 'perdant' : ''}" data-testid="estim-${eq}">
      <div class="nom">${esc(vue.equipes[eq])}</div>
      <div class="val">${ph === 1 || v[eq] == null ? (v[eq] == null ? '…' : Regie.estAnnee(d) ? v[eq] : nombreFr(v[eq])) : '✔'}</div>
      ${ph === 1 && pret ? `<div class="ecart">${ecart(eq) === 0 ? 'EXACT !' : 'à ' + esc(Regie.ecart(d, ecart(eq)))}</div>` : '<div class="ecart"></div>'}</div>`;
  };
  return `<div class="surtitre">Estimation</div>
    <div class="question-grande" data-testid="question">${esc(d.question)}</div>
    <div class="estims">${carte('rouge')}${carte('turquoise')}</div>
    ${ph === 1 ? `<div class="reponse" data-testid="reponse">${esc(Regie.valeur(d, d.reponse))}</div>` : ''}`;
};

RENDUS.plusmoins = (e, ph, vue) => {
  const d = e.data;
  return `<div class="surtitre">Plus ou moins</div>
    <div class="question-grande" data-testid="question">${esc(d.question)}</div>
    <div class="chiffre-annonce" data-testid="chiffre">${esc(Regie.valeur(d, d.chiffre))}</div>
    ${ph === 1 ? `<div class="verdict ${d.reponse}" data-testid="verdict">${d.reponse === 'plus' ? '▲ PLUS' : '▼ MOINS'}</div>
      <div class="reponse petite">${esc(Regie.valeur(d, d.valeur))}</div>`
      : '<div class="surtitre" style="margin-top:50px">Plus ou moins ?</div>'}`;
};

const ORDRE_MELANGE = [2, 4, 1, 3, 0];   // ordre d'affichage avant correction (jamais l'ordre juste)

RENDUS.timeline = (e, ph, vue) => {
  const d = e.data;
  if (ph === 0) {
    return `<div class="surtitre">Timeline — ${esc(d.titre)}</div><h1 class="titre-grand">Remettez dans l'ordre chronologique</h1>
      <div class="cartes-tl">${ORDRE_MELANGE.map((i) => `<div class="carte-tl" data-testid="carte-melangee">${esc(d.cartes[i].texte)}</div>`).join('')}</div>
      ${chronoHTML(e, 'principal', vue, 'petit')}`;
  }
  return `<div class="surtitre">Timeline — correction</div>
    <div class="cartes-tl ordre" data-testid="timeline">${d.cartes.map((c, i) => i < ph
      ? `<div class="carte-tl revelee" data-testid="carte-revelee"><div class="annee">${esc(c.annee)}</div>${esc(c.texte)}</div>`
      : `<div class="carte-tl cachee" data-testid="carte-cachee">?</div>`).join('')}</div>`;
};

// ---------------------------------------------------------------- musique (étape 7)
const equaliseur = '<div class="egaliseur"><i></i><i></i><i></i><i></i><i></i></div>';

RENDUS.quiz_musical = (e, ph, vue) => {
  const d = e.data, m = (vue.etat.musique && vue.etat.musique[e.id]) || { i: -1, revele: false };
  const x = m.i >= 0 ? d.extraits[m.i] : null;
  const jouant = vue.etat.son && vue.etat.son.nom === 'extrait' && x;
  return `${badgeEquipe(d.equipe, vue)}<div class="surtitre">Quiz musical</div>
    ${jouant ? equaliseur : '<div class="titre-grand" style="font-size:70px">Prêts ? Écoutez !</div>'}
    <div class="question-grande" data-testid="extrait-info">${x ? (m.revele ? esc(x.interprete) + ' — ' + esc(x.titre) : 'Extrait ' + (m.i + 1) + ' / ' + d.extraits.length) : ''}</div>
    ${chronoHTML(e, 'principal', vue, 'grand')}${compteurHTML(e, vue, 'Extraits trouvés')}`;
};

RENDUS.blindtest = (e, ph, vue) => {
  const d = e.data, n = d.chansons.length;
  if (ph === 0) return `<div class="surtitre">Blind-test mémoire</div><h1 class="titre-grand">${n} chansons d'affilée</h1>
    <div class="sous-titre">Papier, crayon : notez les titres <b>dans l'ordre</b></div>`;
  if (ph === 1) {
    const b = vue.etat.blind && vue.etat.blind[e.id];
    const ecoule = b && b.depuis != null ? (Regie.maintenant() - b.depuis) / 1000 : null;
    const i = ecoule == null ? null : Math.floor(ecoule / d.duree_extrait);
    if (i != null && i < n) return `<div class="surtitre">Blind-test mémoire</div>${equaliseur}
      <div class="gros-numero" data-testid="piste">${i + 1}<small> / ${n}</small></div>
      <div class="barre-prog"><div data-blind-barre="${e.id}" style="width:${100 * ecoule / (n * d.duree_extrait)}%"></div></div>`;
    return `<div class="surtitre">Blind-test mémoire</div>
      <h1 class="titre-grand" data-testid="blind-etat">${ecoule != null ? 'Terminé ! Rendez vos feuilles.' : 'Prêts ?'}</h1>`;
  }
  const k = ph - 1;   // corrections : 1 chanson révélée par phase
  return `<div class="surtitre">Correction — titre par titre</div>
    <div class="liste-corr" data-testid="correction">${d.chansons.map((c, i) => `<div class="${i < k ? '' : 'cache'}" data-testid="${i < k ? 'corr-vue' : 'corr-cachee'}"><b>${i + 1}.</b>${i < k ? esc(c.interprete) + ' — ' + esc(c.titre) : '?'}</div>`).join('')}</div>`;
};

// ---------------------------------------------------------------- grande finale (étape 9)
const DEMI = ['rouge1', 'rouge2', 'turquoise1', 'turquoise2'];
const nomDemi = (d, vue) => vue.equipes[d.replace(/[12]$/, '')] + (d.endsWith('1') ? ' · A' : ' · B');
// « de l'équipe rouge » : élision correcte quelle que soit la façon dont l'équipe est nommée
const deEquipe = (nom) => /^les /i.test(nom) ? 'des ' + nom.slice(4) : /^équipe\b/i.test(nom) ? "de l'" + nom.charAt(0).toLowerCase() + nom.slice(1)
  : /^[aeiouyhéèêàâîïôûAEIOUYHÉÈ]/.test(nom) ? "d'" + nom : 'de ' + nom;
const euros = (n) => (n > 0 ? '+' : n < 0 ? '−' : '') + Math.abs(n).toLocaleString('fr-FR') + ' €';
const mere = (d) => d.replace(/[12]$/, '');

RENDUS.finale_intro = (e, ph, vue) => `<div class="finale-intro"><div class="texte">
    <div class="surtitre">Grande finale</div>
    <h1 class="titre-grand vhs-titre">Qui veut gagner de l'argent en masse ?</h1>
    <div class="demis">${DEMI.map((d) => `<div class="demi ${d}">${esc(nomDemi(d, vue))}</div>`).join('')}</div>
    <div class="mults" data-testid="multiplicateurs">${Object.entries(vue.finale.multiplicateurs).map(([m, k]) => `<div class="mult"><small>Manche ${m}</small>×${k}</div>`).join('')}</div></div>
  ${affiche('gains', 520, 660, 0.78, 3, 'gains')}</div>${bandeauVHS('Grande finale — ce soir, tout peut basculer')}`;

RENDUS.finale = (e, ph, vue) => {
  const f = vue.etat.finale || { resultats: [], choix: {} }, fv = vue.finale;
  const dernier = f.resultats[f.resultats.length - 1];
  const col = (d) => `<div class="demi-col ${d}" data-testid="demi-${d}">
      <div class="nom">${esc(nomDemi(d, vue))}</div>
      <div class="choix" data-testid="choix-${d}">${dernier ? esc(dernier.choix[d]) : '·'}</div>
      <div class="gain ${dernier && dernier.gains[d] < 0 ? 'neg' : 'pos'}" data-testid="gain-${d}">${dernier ? euros(dernier.gains[d]) : ''}</div>
      <div class="cumul" data-testid="cumul-${d}">${euros(fv.cumul[d])}</div></div>`;
  const groupe = (m) => `<div class="groupe ${m}" data-testid="groupe-${m}">
      <div class="duo-demis">${col(m + '1')}${col(m + '2')}</div>
      <div class="total-mere" data-testid="total-${m}">${esc(vue.equipes[m])} : <b>${euros(fv.totaux[m])}</b></div></div>`;
  return `<div class="entete-finale"><span data-testid="manche-num">${fv.terminee ? 'Finale terminée' : 'Manche ' + fv.prochaine + ' / 10'}</span>
      ${!fv.terminee && fv.mult > 1 ? `<span class="badge-mult" data-testid="mult-annonce">×${fv.mult}</span>` : ''}
      ${dernier ? `<span class="dernier">Résultat de la manche ${dernier.manche}${dernier.mult > 1 ? ' (×' + dernier.mult + ')' : ''}</span>` : '<span class="dernier">Faites vos choix : X ou Y ?</span>'}</div>
    <div class="groupes">${groupe('rouge')}${groupe('turquoise')}</div>`;
};

RENDUS.finale_fin = (e, ph, vue) => {
  const fv = vue.finale, ap = vue.etat.finale && vue.etat.finale.appliquee;
  const c = (m) => `<div class="fin ${m}"><div class="nom">${esc(vue.equipes[m])}</div>
      <div class="total" data-testid="fin-total-${m}">${euros(fv.totaux[m])}</div>
      <div class="pts-fin" data-testid="fin-points-${m}">${fv.points[m] > 0 ? '+' : fv.points[m] < 0 ? '−' : ''}${Math.abs(fv.points[m])} point${Math.abs(fv.points[m]) > 1 ? 's' : ''}</div></div>`;
  return `<div class="surtitre">Grande finale — résultat</div>
    <div class="duos">${c('rouge')}${c('turquoise')}</div>
    <div class="sous-titre" data-testid="fin-statut">${ap ? '✔ Points ajoutés au classement' : '1 point pour 1 000 €'}</div>`;
};

RENDUS.cloture = (e, ph, vue) => {
  const t = vue.scores.total, fin = vue.scores.par_univers.finale || { rouge: 0, turquoise: 0 };
  const gagnant = t.rouge === t.turquoise ? null : (t.rouge > t.turquoise ? 'rouge' : 'turquoise');
  const col = (eq) => `<div class="col ${eq} ${gagnant === eq ? 'premier' : ''}" data-testid="col-${eq}">
    <div class="delta">${fin[eq] ? 'dont ' + (fin[eq] > 0 ? '+' : '') + fin[eq] + ' à la finale' : ''}</div>
    <div class="pts" data-testid="pts-${eq}">${t[eq]}</div>
    <div class="barre" style="height:${Math.max(40, 300 * Math.max(0, t[eq]) / Math.max(1, t.rouge, t.turquoise))}px"></div>
    <div class="nom">${esc(vue.equipes[eq])}</div></div>`;
  return `<div class="surtitre">Classement final</div>
    <h1 class="titre-grand vhs-titre" data-testid="vainqueur">${gagnant ? '🏆 Victoire ' + esc(deEquipe(vue.equipes[gagnant])) + (/[!?…]\s*$/.test(vue.equipes[gagnant]) ? '' : ' !') : 'Égalité parfaite !'}</h1>
    <div class="classement" style="height:480px">${col('rouge')}${col('turquoise')}</div>${bandeauVHS('Générique de fin — merci d\'avoir joué')}`;
};
