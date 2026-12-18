const $pos = document.getElementById('position');
const $co = document.getElementById('connexion');
const $cmd = document.getElementById('commandes');
const $hs = document.getElementById('hscores');
const $suiv = document.getElementById('btn-suiv');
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

// --- chronomètre et compteur (étape 4)
function chronoVue(vue, e, nom) {
  const c = vue.etat.chronos && vue.etat.chronos[e.id + '/' + nom];
  const total = (e.duree || 60) * 1000;
  if (!c) return { ms: total, marche: false };
  const ms = c.depuis == null ? c.restant_ms : Math.max(0, c.restant_ms - (Regie.maintenant() - c.depuis));
  return { ms, marche: c.depuis != null && ms > 0 };
}
const fmt = (ms) => { const s = Math.ceil(ms / 1000); return `${Math.floor(s / 60)}:${String(s % 60).padStart(2, '0')}`; };

function panneauChrono(e, vue, avecCompteur, libelle) {
  const c = chronoVue(vue, e, 'principal');
  const n = (vue.etat.compteurs && vue.etat.compteurs[e.id]) || 0;
  return `<section class="bloc chrono-bloc"><h3>Chronomètre</h3><div class="ligne-chrono">
    <div class="grosnombre" data-testid="chrono-tel" data-cle="${e.id}/principal">${fmt(c.ms)}</div>
    <div class="rangee">
      ${[30, 60, 90].map((d) => `<button ${act({ type: 'chrono_regler', duree_s: d })} data-testid="duree-${d}">${d} s</button>`).join('')}
    </div></div><div class="rangee" style="margin-top:6px">
      <button class="fort" ${act({ type: c.marche ? 'chrono_arreter' : 'chrono_demarrer' })} data-testid="chrono-bascule">${c.marche ? '⏸ Arrêter' : '▶ Démarrer'}</button>
      <button ${act({ type: 'chrono_raz' })} data-testid="chrono-raz">↺ Remettre</button>
    </div></section>` + (avecCompteur ? `<section class="bloc compteur-bloc"><h3>${libelle}</h3>
    <div class="rangee"><button ${act({ type: 'compteur', delta: -1 })} data-testid="compteur-moins">−1</button>
    <span class="grosnombre" data-testid="compteur-tel" style="margin:0 14px">${n}</span>
    <button class="fort" ${act({ type: 'compteur', delta: 1 })} data-testid="compteur-plus">+1</button></div></section>` : '');
}

PANNEAUX.liste30 = (e, ph, vue) => panneauChrono(e, vue, true, 'Réponses valides');
PANNEAUX.mime = (e, ph, vue) => `<section class="bloc"><h3>Cartes (${esc(e.data.mode)})</h3><div class="liste">${e.data.cartes.map(esc).join(' · ')}</div></section>` + panneauChrono(e, vue, true, 'Cartes trouvées');
PANNEAUX.relais = (e, ph, vue) => `<section class="bloc"><h3>À transmettre (secret)</h3><div class="liste fort">${esc(e.data.element)}</div></section>` + (ph === 0 ? panneauChrono(e, vue, false) : '');

PANNEAUX.compteur = (e, ph, vue) => {
  const q = (vue.etat.q43 && vue.etat.q43[e.id]) || { main: null, q: 0 };
  const question = e.data.questions[q.q % e.data.questions.length];
  const ch = (eq) => `<div class="mini ${eq}" data-testid="chrono-tel-${eq}">${esc(vue.equipes[eq])}<b>${fmt(chronoVue(vue, e, eq).ms)}</b>${q.main === eq ? ' ✋' : ''}</div>`;
  return `<section class="bloc duo-chronos"><h3>Deux chronos</h3><div class="rangee">${ch('rouge')}${ch('turquoise')}</div>
    <div class="rangee mains" style="margin-top:8px">
      <button class="eq-rouge" ${act({ type: 'q43_main', equipe: 'rouge' })} data-testid="main-rouge">✋ Main : ${esc(vue.equipes.rouge)}</button>
      <button class="eq-turq" ${act({ type: 'q43_main', equipe: 'turquoise' })} data-testid="main-turquoise">✋ Main : ${esc(vue.equipes.turquoise)}</button></div></section>
    <section class="bloc"><h3>Question ${q.q + 1}</h3><div class="liste">${esc(question.question)}</div>
      <div class="liste fort">→ ${esc(question.reponse)}</div>
      <div class="rangee" style="margin-top:10px">
        <button class="fort" ${act({ type: 'q43_valider' })} data-testid="q43-valider">✔ Bonne réponse (la main passe)</button>
        <button ${act({ type: 'q43_passer' })} data-testid="q43-passer">↷ Passer</button>
        <button ${act({ type: 'q43_pause' })} data-testid="q43-pause">⏸ Pause</button></div></section>`;
};

// --- écrans de questions (étape 5) : le maître du jeu voit la réponse, "Suivant" fait la révélation
const bloc = (titre, html) => `<section class="bloc"><h3>${titre}</h3>${html}</section>`;
const indice = (ph, e) => ph === 0 ? 'Suivant ▶ révèle la réponse' : 'Réponse révélée à la TV';

const nomEq = (eq, vue) => eq ? ' — ' + esc(vue.equipes[eq]) : '';
PANNEAUX.qcm = (e, ph, vue) => bloc('Question' + nomEq(e.data.equipe, vue),
  `<div class="liste">${esc(e.data.question)}</div><div class="liste fort" data-testid="reponse-mj">→ ${'ABCD'[e.data.bonne]}. ${esc(e.data.reponses[e.data.bonne])}</div><div class="liste">${indice(ph, e)}</div>`);
PANNEAUX.ouverte = (e, ph) => bloc('Question' + (e.data.pouvoir ? ' — ' + esc(e.data.pouvoir) : ''),
  `${e.data.epoque ? `<div class="liste">${esc(e.data.epoque)}</div>` : ''}<div class="liste">${esc(e.data.question)}</div><div class="liste fort" data-testid="reponse-mj">→ ${esc(e.data.reponse)}</div><div class="liste">${indice(ph, e)}</div>`);
PANNEAUX.pieges = (e, ph) => bloc('Question piège',
  `<div class="liste">${esc(e.data.question)}</div><div class="liste">${e.data.propositions.map(esc).join(' / ')}</div><div class="liste fort" data-testid="reponse-mj">→ ${esc(e.data.reponse)}</div><div class="liste">${indice(ph, e)}</div>`);
PANNEAUX.reference = (e, ph) => bloc('Référence — ' + esc(e.data.mode),
  `<div class="liste fort" data-testid="reponse-mj">→ ${esc(e.data.reponse)}</div>${e.data.epoque ? `<div class="liste">${esc(e.data.epoque)}</div>` : ''}<div class="liste">${indice(ph, e)}</div>`);
PANNEAUX.images = (e, ph, vue) => {
  const d = e.data, n = d.questions.length;
  let txt;
  if (ph === 0) txt = 'Suivant ▶ affiche l\'image ' + e.duree + ' s (le chrono part tout seul)';
  else if (ph === 1) txt = 'Image à l\'écran… puis Suivant ▶ pour la 1re question';
  else { const k = Math.floor((ph - 2) / 2), q = d.questions[k]; txt = `Question ${k + 1}/${n} : ${esc(q.question)}<br><b>→ ${esc(q.reponse)}</b>`; }
  return bloc('Ouvrez bien les yeux' + nomEq(d.equipe, vue), `<div class="liste" data-testid="images-mj">${txt}</div>`);
};

// --- écrans Culture (étape 6)
PANNEAUX.estimation = (e, ph, vue) => {
  const v = (vue.etat.estimations && vue.etat.estimations[e.id]) || {};
  const champ = (eq) => `<label class="saisie ${eq}">${esc(vue.equipes[eq])}
    <input type="number" inputmode="decimal" enterkeyhint="done" step="any" data-testid="saisie-${eq}" value="${v[eq] ?? ''}"
      onchange="Regie.agir({type:'estimation_saisir',equipe:'${eq}',valeur:this.value})"></label>`;
  return bloc('Estimation', `<div class="liste">${esc(e.data.question)}</div>
    <div class="liste fort" data-testid="reponse-mj">→ ${esc(Regie.valeur(e.data, e.data.reponse))}</div>
    <div class="rangee">${champ('rouge')}${champ('turquoise')}</div>
    <div class="liste">${ph === 0 ? 'Saisir les deux réponses, puis Suivant ▶ pour révéler' : 'Révélé à la TV'}</div>
    <button class="fort big" ${act({ type: 'estimation_attribuer' })} data-testid="estim-attribuer">🏆 Donner les points (2, ou 4 si exact)</button>`);
};
PANNEAUX.plusmoins = (e, ph) => bloc('Plus ou moins',
  `<div class="liste">${esc(e.data.question)}</div><div class="liste fort" data-testid="reponse-mj">→ ${e.data.reponse.toUpperCase()} (${esc(Regie.valeur(e.data, e.data.valeur))})</div><div class="liste">${indice(ph, e)}</div>`);
PANNEAUX.timeline = (e, ph, vue) => bloc('Timeline — ' + esc(e.data.titre),
  `<div class="liste">${e.data.cartes.map((c, i) => `${i + 1}. ${esc(c.texte)} (${esc(c.annee)})`).join('<br>')}</div>
   <div class="liste">${ph === 0 ? 'Les équipes ont 60 s. Suivant ▶ révèle les cartes une à une.' : `${ph}/5 cartes révélées`}</div>`) +
  (ph === 0 ? panneauChrono(e, vue, false) : '');

// --- sons et musique (étape 7)
PANNEAUX.quiz_musical = (e, ph, vue) => {
  const m = (vue.etat.musique && vue.etat.musique[e.id]) || { i: -1, revele: false };
  return panneauChrono(e, vue, true, 'Extraits trouvés') + bloc('Extraits' + nomEq(e.data.equipe, vue),
    `<div class="rangee"><button class="fort" ${act({ type: 'extrait_suivant' })} data-testid="extrait-suivant">▶ Extrait suivant</button>
      <button ${act({ type: 'extrait_reveler' })} data-testid="extrait-reveler">${m.revele ? 'Masquer' : 'Révéler'} le titre</button></div>` +
    e.data.extraits.map((x, i) => `<div class="liste extrait ${i === m.i ? 'fort' : ''}">
      <button class="petit" ${act({ type: 'extrait_jouer', i })} data-testid="extrait-${i}">▶</button> ${i + 1}. ${esc(x.interprete)} — ${esc(x.titre)}</div>`).join(''));
};
PANNEAUX.blindtest = (e, ph, vue) => {
  const b = vue.etat.blind && vue.etat.blind[e.id], marche = b && b.depuis != null;
  const n = e.data.chansons.length;
  if (ph === 0) return bloc('Blind-test', `<div class="liste">${n} chansons de ${e.data.duree_extrait} s. Suivant ▶ pour préparer l'écoute.</div>`);
  if (ph === 1) return bloc('Blind-test — écoute', `<div class="rangee">
      <button class="fort" ${act({ type: marche ? 'blind_arreter' : 'blind_lancer' })} data-testid="blind-bascule">${marche ? '⏹ Arrêter' : '▶ Lancer les ' + n + ' chansons'}</button></div>
      <div class="liste">Les chansons s'enchaînent seules. Quand c'est fini : Suivant ▶ pour corriger.</div>`);
  const k = ph - 2, c = e.data.chansons[k];
  return bloc(`Correction ${k + 1}/${n}`, `<div class="liste fort">${esc(c.interprete)} — ${esc(c.titre)}</div><div class="liste">Suivant ▶ révèle la chanson suivante.</div>`);
};

const PANNEAU_SONS = `<section class="bloc"><h3>Sons</h3><div class="rangee">
  <button ${act({ type: 'son_jouer', nom: 'bonne' })} data-testid="son-bonne">👍 Bonne</button>
  <button ${act({ type: 'son_jouer', nom: 'mauvaise' })} data-testid="son-mauvaise">👎 Mauvaise</button>
  <button ${act({ type: 'son_jouer', nom: 'jingle' })} data-testid="son-jingle">🎺 Jingle</button>
  <button ${act({ type: 'son_jouer', nom: 'fanfare' })} data-testid="son-fanfare">🎉 Fanfare</button>
  <button ${act({ type: 'son_jouer', nom: 'applaudissements' })} data-testid="son-applaudissements">👏</button>
  <button ${act({ type: 'son_stop' })} data-testid="son-stop">⏹ Stop</button></div></section>`;

// --- grande finale (étape 9)
const DEMIS = ['rouge1', 'rouge2', 'turquoise1', 'turquoise2'];
const libDemi = (d, vue) => vue.equipes[d.replace(/[12]$/, '')] + (d.endsWith('1') ? ' A' : ' B');
const eur = (n) => (n > 0 ? '+' : n < 0 ? '−' : '') + Math.abs(n).toLocaleString('fr-FR') + ' €';

PANNEAUX.finale_intro = (e, ph, vue) => bloc('Finale', `<div class="liste">4 demi-équipes (chaque équipe coupée en deux). Multiplicateurs : manche 5 ×3, manche 8 ×5, manche 10 ×10. Suivant ▶ pour commencer les manches.</div>`);
PANNEAUX.finale = (e, ph, vue) => {
  const f = vue.etat.finale || { choix: {}, resultats: [] }, fv = vue.finale;
  const lignes = DEMIS.map((d) => `<div class="demi-ligne ${d}"><span>${esc(libDemi(d, vue))}</span>
      <button class="xy ${f.choix[d] === 'X' ? 'on' : ''}" ${act({ type: 'finale_choix', demi: d, valeur: 'X' })} data-testid="choix-${d}-X">X</button>
      <button class="xy ${f.choix[d] === 'Y' ? 'on' : ''}" ${act({ type: 'finale_choix', demi: d, valeur: 'Y' })} data-testid="choix-${d}-Y">Y</button>
      <b>${eur(fv.cumul[d])}</b></div>`).join('');
  const hist = f.resultats.map((r) => `<div class="liste">M${r.manche}${r.mult > 1 ? ' ×' + r.mult : ''} : ${DEMIS.map((d) => r.choix[d]).join(' ')}</div>`).join('');
  return bloc(fv.terminee ? 'Finale terminée' : `Manche ${fv.prochaine} / 10${fv.mult > 1 ? ' — ×' + fv.mult : ''}`, lignes +
    `<div class="rangee" style="margin-top:10px"><button class="fort" ${act({ type: 'finale_valider' })} data-testid="finale-valider">✔ Valider la manche</button>
      <button ${act({ type: 'finale_annuler' })} data-testid="finale-annuler">↶ Annuler la dernière</button></div>
    <div class="liste" style="margin-top:8px">Totaux : ${esc(vue.equipes.rouge)} ${eur(fv.totaux.rouge)} · ${esc(vue.equipes.turquoise)} ${eur(fv.totaux.turquoise)}</div>
    <div class="liste">Suivant ▶ quand les manches sont finies.</div>` + hist);
};
PANNEAUX.finale_fin = (e, ph, vue) => bloc('Résultat de la finale', `<div class="liste">${['rouge', 'turquoise'].map((m) => `${esc(vue.equipes[m])} : ${eur(vue.finale.totaux[m])} = ${vue.finale.points[m]} point(s)`).join('<br>')}</div>
  <button class="big" ${act({ type: 'finale_appliquer' })} data-testid="finale-appliquer">${vue.etat.finale && vue.etat.finale.appliquee ? '✔ Points ajoutés (recalculer)' : '🏆 Ajouter les points au classement'}</button>`);
PANNEAUX.cloture = () => bloc('Clôture', '<div class="liste">Classement final à la TV. Remise des prix, générique de fin.</div>');

// --- noms des équipes : renommer en direct (le nom change aussi à la TV)
function panneauNoms(vue) {
  const champ = (eq) => `<label class="saisie ${eq}">${eq === 'rouge' ? 'Équipe rouge' : 'Équipe turquoise'}
    <input type="text" maxlength="24" enterkeyhint="done" data-testid="nom-${eq}" value="${esc(vue.equipes[eq])}"
      onchange="Regie.agir({type:'renommer',equipe:'${eq}',nom:this.value})"></label>`;
  return bloc('Noms des équipes', `<div class="rangee noms">${champ('rouge')}${champ('turquoise')}</div>
    <div class="liste">Écrire le nom, valider : il change à la TV. Vider le champ = nom d'origine.</div>`);
}
PANNEAUX.lancement = (e, ph, vue) => panneauNoms(vue);

// --- conducteur : sauter ou revenir à n'importe quelle séquence (D12)
let conducteurOuvert = false;
function panneauConducteur(vue) {
  const cur = vue.etat.pos.etape;
  const groupes = [];   // regroupés par univers, dans l'ordre
  vue.conducteur.forEach((x, i) => {
    const g = x.kind === 'lancement' ? 'Lancement' : x.kind === 'univers' ? x.data.titre : null;
    if (g || !groupes.length) groupes.push({ nom: g || 'Début', items: [] });
    groupes[groupes.length - 1].items.push([i, x]);
  });
  const courant = groupes.findIndex((g) => g.items.some(([i]) => i === cur));
  return `<details class="bloc conducteur" id="conducteur" ${conducteurOuvert ? 'open' : ''}><summary>Conducteur — aller à…</summary>
    ${groupes.map((g, gi) => `<div class="groupe-cond ${gi === courant ? 'cour' : ''}"><div class="titre-g">${esc(g.nom)}</div>
      ${g.items.map(([i, x]) => `<button class="cond ${i === cur ? 'ici' : ''} k-${x.kind}" ${act({ type: 'aller', etape: i })} data-testid="aller-${esc(x.id)}">${esc(x.titre)}</button>`).join('')}</div>`).join('')}
    <div class="rangee" style="margin-top:14px">
      <button class="discret" ${act({ type: 'recharger_contenu' })} data-testid="recharger">↻ Recharger le contenu</button>
      <button class="discret danger" onclick="if(confirm('Tout remettre à zéro (scores, position, finale) ?')) Regie.agir({type:'raz'})" data-testid="raz">⟲ Nouvelle émission (tout à zéro)</button></div></details>`;
}
document.addEventListener('toggle', (ev) => { if (ev.target.id === 'conducteur') conducteurOuvert = ev.target.open; }, true);

function panneauScores(e, vue) {
  // « Pad » de points : une grande carte par équipe, le gros bouton = la valeur de la question
  const pts = e.points || 1;
  const carte = (eq) => {
    const nom = vue.equipes[eq], total = vue.scores.total[eq];
    return `<div class="equipe ${eq}" data-testid="equipe-${eq}">
      <div class="nom">${esc(nom)} <b data-testid="score-${eq}">${total}</b></div>
      <div class="pad-grand">
        ${pts > 1 ? `<button class="gros" ${act({ type: 'points', equipe: eq, delta: pts })} data-testid="plusn-${eq}">+${pts}</button>` : ''}
        <button class="${pts > 1 ? '' : 'gros'}" ${act({ type: 'points', equipe: eq, delta: 1 })} data-testid="plus1-${eq}">+1</button>
        <button class="moins" ${act({ type: 'points', equipe: eq, delta: -1 })} data-testid="moins-${eq}">−1</button>
      </div>
      <div class="rangee">
        <button class="bonus" ${act({ type: 'bonus', equipe: eq, delta: 1 })} data-testid="bonus-${eq}">Bonus +1</button>
        <button class="bonus" ${act({ type: 'bonus', equipe: eq, delta: -1 })} data-testid="malus-${eq}">Malus −1</button>
      </div></div>`;
  };
  return `<section class="bloc pad"><h3>Points</h3><div class="pad-equipes">${carte('rouge')}${carte('turquoise')}</div>
    <button class="discret" ${act({ type: 'annuler_points' })} data-testid="annuler-points">↶ Annuler le dernier point</button></section>`;
}

// « Ensuite » : ce qui arrive après, pour que le présentateur ne soit jamais surpris
function panneauEnsuite(vue) {
  const cur = vue.etat.pos.etape, suivants = vue.conducteur.slice(cur + 1, cur + 3);
  if (!suivants.length) return bloc('Ensuite', '<div class="liste">C\'est la dernière étape.</div>');
  const resume = (x) => { const d = x.data || {}; return d.question || d.titre || d.slogan || d.element || ''; };
  return bloc('Ensuite', suivants.map((x, i) => `<div class="ensuite ${i ? 'plus-loin' : ''}"><div class="liste fort">${esc(x.titre)}</div>${resume(x) ? `<div class="liste">${esc(resume(x))}</div>` : ''}</div>`).join(''));
}

let enAttente = null;
document.addEventListener('focusout', () => { if (enAttente) { const v = enAttente; enAttente = null; setTimeout(() => rendre(v), 50); } });

function rendre(vue) {
  const a = document.activeElement;
  if (a && a.tagName === 'INPUT' && $cmd.contains(a)) { enAttente = vue; return; }   // pas d'écrasement pendant la saisie
  const p = vue.etat.pos, e = vue.conducteur[p.etape];
  $pos.textContent = `${p.etape + 1}/${vue.conducteur.length} — ${e.titre}`;
  const f = PANNEAUX[e.kind];
  const sansScores = ['lancement', 'essai'].includes(e.kind);
  const avec = !['lancement', 'essai'].includes(e.kind);
  const z = (nom, html) => `<div class="z z-${nom}">${html}</div>`;
  $cmd.innerHTML = z('etape', f ? f(e, p.phase, vue) : '') + (avec ? z('pad', panneauScores(e, vue)) : '') + z('ensuite', panneauEnsuite(vue))
    + (e.kind === 'essai' ? '' : z('sons', PANNEAU_SONS)) + z('cond', (e.kind === 'lancement' ? '' : panneauNoms(vue)) + panneauConducteur(vue));
  $hs.innerHTML = ['rouge', 'turquoise'].map((q) => `<span class="hs ${q}" data-testid="hs-${q}">${esc(vue.equipes[q])} <b>${vue.scores.total[q]}</b></span>`).join('');
  $suiv.textContent = ['qcm', 'ouverte', 'pieges', 'reference', 'plusmoins'].includes(e.kind) && p.phase === 0 ? 'Révéler la réponse ▶' : 'Suivant ▶';
}
Regie.surChangement(rendre);
setInterval(() => { // le chrono du téléphone avance sans nouvelle donnée du serveur
  document.querySelectorAll('[data-cle]').forEach((el) => {
    const v = Regie.vue; if (!v) return;
    const c = v.etat.chronos && v.etat.chronos[el.dataset.cle];
    if (c && c.depuis != null) el.textContent = fmt(Math.max(0, c.restant_ms - (Regie.maintenant() - c.depuis)));
  });
}, 250);
Regie.demarrer();
