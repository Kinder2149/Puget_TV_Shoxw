// Sons de la TV : jingles et bruitages synthétisés (ou fichiers de assets/sons/), extraits musicaux, blind-test enchaîné.
const Son = {
  ctx: null, seqVue: null, historique: [], fichiers: {}, nomBlind: null,
  lecteur: () => document.getElementById('lecteur'),

  contexte() {
    if (!this.ctx) { const AC = window.AudioContext || window.webkitAudioContext; this.ctx = new AC(); }
    return this.ctx;
  },
  actif() { return this.ctx && this.ctx.state === 'running'; },
  majBandeau() {
    const b = document.getElementById('son-banner');
    if (b) b.style.display = this.actif() && !this.bloque ? 'none' : 'block';
  },
  // Fichier audio absent (extrait pas encore produit) : un repère « Extrait à venir » au lieu d'une erreur.
  absent(oui) { const b = document.getElementById('extrait-absent'); if (b) b.style.display = oui ? 'block' : 'none'; },
  echec(e) {
    if (e && e.name === 'NotSupportedError') this.absent(true);
    else { this.bloque = true; this.majBandeau(); }
  },
  debloquer() {
    this.contexte().resume().then(() => { this.bloque = false; this.majBandeau(); });
    const l = this.lecteur(); if (l && l.src && l.paused && this.doitJouer) l.play().catch(() => {});
  },

  // notes : [fréquence Hz, durée s, forme d'onde, décalage s]
  notes(liste, gain = 0.25) {
    const c = this.contexte(); const t0 = c.currentTime;
    liste.forEach(([f, d, type = 'square', dec = 0]) => {
      const o = c.createOscillator(), g = c.createGain();
      o.type = type; o.frequency.value = f;
      g.gain.setValueAtTime(0.0001, t0 + dec); g.gain.exponentialRampToValueAtTime(gain, t0 + dec + 0.02);
      g.gain.exponentialRampToValueAtTime(0.0001, t0 + dec + d);
      o.connect(g); g.connect(c.destination); o.start(t0 + dec); o.stop(t0 + dec + d + 0.05);
    });
  },
  bruit(duree = 2) {
    const c = this.contexte(), n = c.sampleRate * duree, buf = c.createBuffer(1, n, c.sampleRate), d = buf.getChannelData(0);
    for (let i = 0; i < n; i++) d[i] = (Math.random() * 2 - 1) * (0.5 + 0.5 * Math.sin(i / 900)) * Math.max(0, 1 - i / n);
    const s = c.createBufferSource(), f = c.createBiquadFilter(), g = c.createGain();
    f.type = 'bandpass'; f.frequency.value = 2500; g.gain.value = 0.5; s.buffer = buf;
    s.connect(f); f.connect(g); g.connect(c.destination); s.start();
  },
  synthese: {
    bonne() { Son.notes([[523, .15, 'triangle', 0], [659, .15, 'triangle', .12], [784, .35, 'triangle', .24]], 0.35); },
    mauvaise() { Son.notes([[170, .5, 'sawtooth', 0], [120, .6, 'sawtooth', .25]], 0.3); },
    jingle() { Son.notes([[392, .15, 'square', 0], [523, .15, 'square', .15], [659, .15, 'square', .3], [784, .5, 'square', .45], [659, .12, 'square', .8], [784, .6, 'square', .95]]); },
    fanfare() { Son.notes([[523, .2, 'square', 0], [523, .2, 'square', .25], [523, .2, 'square', .5], [659, .5, 'square', .75], [587, .2, 'square', 1.3], [659, .2, 'square', 1.55], [784, .9, 'square', 1.8]], 0.25); },
    applaudissements() { Son.bruit(2.2); },
    fin() { Son.notes([[880, .18, 'square', 0], [880, .18, 'square', .28], [880, .5, 'square', .56]], 0.3); },
  },

  async jouer(nom) {
    this.historique.push(nom);   // trace des sons demandés (utile aux tests)
    const fichier = this.fichiers[nom];
    try {
      if (fichier) { const a = new Audio('/assets/' + fichier); await a.play(); return; }
      this.contexte(); if (!this.actif()) { this.bloque = true; this.majBandeau(); }
      (this.synthese[nom] || (() => {}))();
    } catch (e) { this.bloque = true; this.majBandeau(); }
  },

  jouerFichier(src) {
    const l = this.lecteur(); this.doitJouer = true;
    this.absent(false);
    l.src = '/assets/' + src; l.currentTime = 0;
    l.play().catch((e) => this.echec(e));
  },
  arreter() { const l = this.lecteur(); this.doitJouer = false; l.pause(); this.nomBlind = null; },

  // Appelé à chaque nouvel état : exécute le son demandé par la télécommande (une seule fois).
  surVue(vue) {
    const ecran = vue.etat.pos.etape + '/' + vue.etat.pos.phase;
    if (ecran !== this.ecranVu) { this.ecranVu = ecran; this.absent(false); }   // le repère ne suit pas sur l'écran d'après
    const s = vue.etat.son || { seq: 0 };
    if (this.seqVue === null) { this.seqVue = s.seq; return; }     // rechargement : on ne rejoue pas
    if (s.seq === this.seqVue) return;
    this.seqVue = s.seq;
    if (s.nom === 'stop') this.arreter();
    else if (s.nom === 'extrait') this.jouerFichier(s.src);
    else this.jouer(s.nom);
  },

  // Blind-test : enchaînement calculé d'après l'heure de lancement (reprend juste après un rechargement)
  tic(vue) {
    const e = vue.conducteur[vue.etat.pos.etape];
    const b = e.kind === 'blindtest' && vue.etat.blind && vue.etat.blind[e.id];
    const l = this.lecteur();
    if (!b || b.depuis == null) { if (this.nomBlind) this.arreter(); return; }
    const duree = e.data.duree_extrait, ecoule = (Regie.maintenant() - b.depuis) / 1000, i = Math.floor(ecoule / duree);
    if (ecoule < 0 || i >= e.data.chansons.length) { if (this.nomBlind) this.arreter(); return; }
    const id = e.id + '#' + i;
    if (this.nomBlind !== id) {
      this.nomBlind = id; this.doitJouer = true;
      l.dataset.piste = i;
      this.absent(false);
      l.src = '/assets/' + e.data.chansons[i].src;
      l.currentTime = 0;
      const decalage = ecoule - i * duree;
      l.addEventListener('loadedmetadata', () => { if (decalage > 0.5 && decalage < (l.duration || 0)) l.currentTime = decalage; }, { once: true });
      l.play().catch((err) => this.echec(err));
    }
  },

  async init() {
    try { this.fichiers = await (await fetch('/api/sons')).json(); } catch (e) {}
    const lec = this.lecteur();
    if (lec) { lec.addEventListener('error', () => this.absent(true)); lec.addEventListener('playing', () => this.absent(false)); }
    addEventListener('pointerdown', () => this.debloquer());
    addEventListener('keydown', () => this.debloquer());
    try { this.contexte(); } catch (e) {}
    this.majBandeau();
    setInterval(() => { this.majBandeau(); if (Regie.vue) this.tic(Regie.vue); }, 200);
  },
};
Son.init();
