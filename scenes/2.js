import * as K from '../kit.js';
const { kf, osc, clamp } = K;
const dur = 30.4;
// sw(t, t0, d): 0 before t0, a smooth bump from t0 to t0+d, 0 after
const sw = (t, t0, d = .5) => { const u = (t - t0) / d; return u < 0 || u > 1 ? 0 : Math.sin(u * Math.PI); };
// tapping: phase speeds up from 2 Hz to about 3.3 Hz between 8.7 and 11.2
const tapS = t => { const u = Math.max(0, t - 8.7); return Math.sin((2 * u + .25 * u * u) * 2 * Math.PI); };
const SHOTS = [
  { t: 0, pos: [0, 1.6, 5.2], pos2: [0, 1.65, 5.1], look: [0, 1.3, 0] },
  { t: 2.4, pos: [.1, 1.55, 4.9], pos2: [.15, 1.6, 4.8], look: [0, 1.25, 0] },
  { t: 5.3, pos: [-.45, 1.3, 2.7], pos2: [-.45, 1.35, 2.4], look: [-.45, 1.2, 0] },
  { t: 6.3, pos: [-.2, 1.5, 5.4], pos2: [-.2, 1.55, 5.2], look: [-.2, 1.05, 0] },
  { t: 8.7, pos: [0, 1.5, 4.6], pos2: [0, 1.55, 4.3], look: [0, 1.25, 0] },
  { t: 11.3, pos: [0, 1.6, 5.4], pos2: [0, 1.6, 5.2], look: [0, 1.3, 0] },
  { t: 13.6, pos: [.9, 1.6, 4.4], pos2: [.9, 1.65, 4.1], look: [.9, 1.5, 0] },
  { t: 15.0, pos: [.4, 1.2, 7.0], pos2: [.4, 1.25, 6.8], look: [.4, .9, -.8] },
  { t: 16.2, pos: [0, 1.5, 6.2], pos2: [0, 1.55, 6.0], look: [.4, 1.2, -1.0] },
  { t: 17.4, pos: [.3, 1.5, 7.0], pos2: [.3, 1.55, 6.8], look: [.3, 1.25, 0] },
  { t: 18.9, pos: [.2, 1.5, 6.8], pos2: [.2, 1.55, 6.6], look: [.2, 1.2, 0] },
  { t: 20.2, pos: [.3, 1.1, 5.6], pos2: [.3, 1.15, 5.4], look: [.3, 1.0, 0] },
  { t: 21.5, pos: [.3, 1.6, 7.2], pos2: [.3, 1.7, 7.0], look: [.3, 1.6, 0] },
  { t: 23.3, pos: [0, 1.4, 7.4], pos2: [0, 1.45, 7.2], look: [.3, 1.3, 0] },
  { t: 25.0, pos: [.2, 1.5, 5.2], pos2: [0, 1.5, 5.0], look: [0, 1.2, 0] },
  { t: 26.6, pos: [.5, 1.55, 3.0], pos2: [.5, 1.6, 2.8], look: [.5, 1.4, 0] },
  { t: 27.6, pos: [.1, 1.5, 4.6], pos2: [.1, 1.55, 4.4], look: [.1, 1.45, 0] },
  { t: 28.6, pos: [-.05, 1.5, 5.0], pos2: [-.05, 1.5, 4.9], look: [-.05, 1.5, 0] },
];
let kitchen, arena, crowd, kid, gran, you, champ, fin, tf, pan, pan2, champSw, flySw, hel, arrow, fx, fx2, kidStk, granStk, youStk, finStk;
// dancing: both sticks up and out beside the head, never across a face
const dancing = (P, t, ph = 0, q = {}) => P.pose({ aL: [160 + osc(t, 1, 12, ph), 36 + osc(t, 1, 10, ph), 15], aR: [160 + osc(t, 1, 12, ph), 36 + osc(t, 1, 10, ph), 15], lL: [osc(t, 1, 6, ph), 4], lR: [-osc(t, 1, 6, ph), 4], side: osc(t, 1, 8, ph), twist: osc(t, 1, 12, ph), up: osc(t, 2, .015, ph), ...q });
const SWORD = { aL: [176, -10, 0], aR: [176, -10, 0] };
// the three champion swings and the matching kitchen-style crouch
const SWINGS = [17.6, 19.4, 20.5];

export default {
  dur,
  sfx: [[4.4, 'swish'], [6.3, 'step'], [6.9, 'whoosh'], [7.7, 'whoosh'], [9.0, 'tap'], [9.5, 'tap'], [9.9, 'tap'], [10.3, 'tap'], [10.6, 'tap'], [11.7, 'clank'], [12.3, 'clank'], [12.9, 'clank'], [13.7, 'cheer'], [17.6, 'swish'], [18.7, 'step'], [19.4, 'swish'], [19.6, 'whoosh'], [20.5, 'swish'], [20.6, 'whoosh'], [21.5, 'clank'], [23.3, 'cheer'], [25.0, 'step'], [27.6, 'ding'], [28.6, 'piano', 523]],
  build(S) {
    // kitchen set: table with pancakes behind the fight
    const kg = K.kitchen(); kg.add(K.at(K.table(1.5, .8, .75, '#b9713a'), .7, 0, -1.4)); pan = K.at(K.pancakes(6), .7, .785, -1.4); kg.add(pan); kitchen = S.add(kg);
    // arena set: outdoors, crowd behind, two flags
    const ag = K.outdoors(); ag.add(K.at(K.flag('#e53935'), -3.6, 0, -3.5), K.at(K.flag('#1e88e5'), 3.6, 0, -3.5)); crowd = K.crowd(9, -2.6, 2, .92); ag.add(crowd); arena = S.add(ag);
    kid = S.add(K.person('kid'));
    gran = S.add(K.person('grandma', { apron: '#fff' }));
    you = S.add(K.person('you'));
    champ = S.add(K.person('coach'));
    fin = S.add(K.person('grandma', { apron: '#fff', size: .8 }));
    tf = K.townsfolk(2).map(p => S.add(p));
    // a raised hand has its +y pointing down, so props sit at -y (up) and the sword is flipped
    kidStk = K.stick(1.5); kid.hold(kidStk, 'R'); kidStk.position.y = -.4;
    granStk = K.stick(1); gran.hold(granStk, 'R'); granStk.position.y = -.35;
    youStk = K.stick(1); you.hold(youStk, 'R'); youStk.position.y = -.35;
    finStk = K.stick(1); fin.hold(finStk, 'R'); finStk.position.y = -.35;
    champSw = K.sword(); champ.hold(champSw, 'R'); champSw.rotation.z = Math.PI;
    flySw = S.add(K.sword());
    pan2 = K.pancakes(6); pan2.scale.setScalar(1.1); pan2.rotation.x = 1.57; fin.hold(pan2, 'L');
    hel = K.helmet('#90a4ae'); hel.position.y = .2; fin.hc.add(hel);
    arrow = S.add(K.redArrow()); fx = S.add(K.burst()); fx2 = S.add(K.burst('#ffeb3b', 14));
  },
  tick(t, S) {
    S.mood(t < 13.6 ? 'warm' : 'day');
    kitchen.visible = t < 13.6; arena.visible = t >= 13.6;
    const inArena = t >= 13.6;
    kid.root.visible = t < 11.3; gran.root.visible = t < 13.6;
    you.root.visible = (t >= 11.3 && t < 13.6) || t >= 17.4;
    champ.root.visible = t >= 13.6 && t < 24; tf.forEach(p => { p.root.visible = inArena; });
    fin.root.visible = t >= 25; pan2.visible = t >= 28.6;
    champSw.visible = t < 21.5; flySw.visible = t >= 21.5 && t < 23.0;

    // kid (6): dance, sword pose, wide side step, full spin, deep crouch, tapping
    const ku = sw(t, 7.7, .9), kTap = t >= 8.7 && t < 11.2 ? { aR: [168, -44 + 6 * tapS(t), 10] } : {};
    const kd = kid.at(-.45 - .4 * sw(t, 6.3, .6), 0, 0, kf(t, [[6.9, 0], [7.6, 360]]));
    if (t >= 4.4 && t < 5.3) kd.pose(SWORD);
    else dancing(kd, t, 0, { up: -.42 * ku, lean: 22 * ku, lL: [48 * ku, 100 * ku], lR: [48 * ku, 100 * ku], ...kTap });
    kd.face(t < 6.3 ? 'happy' : t < 8.7 ? 'focus' : 'grin', t);

    // gran: dance, sword pose, sweep over the kid's head on the duck, tapping, then three swings
    const gS = Math.max(sw(t, 11.4, .6), sw(t, 12.0, .6), sw(t, 12.6, .6));
    let gq = {};
    if (t >= 7.7 && t < 8.7) gq = { aL: [180, 90 - 150 * clamp((t - 7.7) / .9), 0] };
    else if (t >= 8.7 && t < 11.2) gq = { aL: [168, -44 + 6 * tapS(t), 10] };
    else if (t >= 11.3) gq = { aL: [172 - 75 * gS, 40, 10] };
    const gd = gran.at(.45, 0, 0, 0);
    if (t >= 4.4 && t < 5.3) gd.pose(SWORD); else dancing(gd, t, 0, gq);
    gd.face(t < 4.4 ? 'sly' : t < 7.7 ? 'grin' : t < 8.7 ? 'shock' : t < 11.3 ? 'focus' : 'angry', t);
    arrow.userData.follow(t, gd, 5.1);

    // grown you (kitchen): blocks the three swings with eyes closed
    if (t >= 11.3 && t < 13.6) you.at(-.45, 0, 0, 0).idle(t, { aR: [100 + 70 * gS, 8, 0], aL: [30, 15, 0] }).face('proud', t);

    // arena: champion, you dodge, the sword flies, crowd cheers
    if (t >= 13.6 && t < 24) {
      const cx = t < 22.9 ? .9 : .9 + 1.5 * clamp((t - 22.9) / .5);
      let cR, cL, cf;
      if (t < 15.2) { const w = 2 * Math.PI * (t - 13.6) * .9; cR = [135 + 45 * Math.sin(w), 30 * Math.cos(w), 0]; cL = [40, 30, 10]; cf = 'happy'; }
      else if (t < 17.4) { cR = [160, 15, 0]; cL = [30, 30, 10]; cf = 'happy'; }
      else if (t < 21.5) { const S = Math.max(...SWINGS.map(t0 => sw(t, t0, .5))); cR = [170 - 130 * S, 20 - 60 * S, 0]; cL = [30, 30, 10]; cf = 'angry'; }
      else { cR = [160, 30, 0]; cL = [160, -30, 0]; cf = 'shock'; }
      champ.at(cx, 0, 0, 0).idle(t, { aR: cR, aL: cL }).face(cf, t);
    }
    if (t >= 17.4) {
      const sx = -.3 - .4 * sw(t, 18.7, .6) - .2 * clamp((t - 27.6) / .8);
      const yd = sw(t, 20.6, .9);
      const yq = { up: -.42 * yd, lean: 22 * yd, lL: [48 * yd, 100 * yd], lR: [48 * yd, 100 * yd] };
      if (t >= 23.3 && t < 27.6) yq.aR = [172, 5, 0];
      const yy = you.at(sx, 0, 0, kf(t, [[19.6, 0], [20.4, 360]]));
      yy.idle(t, yq).face(t < 23.3 ? 'focus' : t < 25 ? 'grin' : t < 27.6 ? 'focus' : t < 28.6 ? 'shock' : 'grin', t);
      tf[0].at(-1.1, -.45, -1.4, 30).sit({ head: [30, 0, 0] }).face('sad', t);
      tf[1].at(1.8, -.45, -1.6, -30).sit({ head: [30, 0, 0] }).face('sad', t);
    }
    const u = clamp((t - 21.5) / 1.3);
    flySw.position.set(.7 - .3 * u, 2.0 + 1.6 * u, .1); flySw.rotation.z = (t - 21.5) * 10;
    crowd.userData.cheer(t, t >= 23.3 ? 2.2 : .8);

    // small fighter in a big helmet walks in from the right, then the helmet comes off
    if (t >= 25) {
      const xw = 2.4 - 2.0 * clamp((t - 25) / 1.4);
      const fd = fin.at(xw, 0, 0, kf(t, [[26.4, -90], [26.9, 0]]));
      if (t < 26.4) fd.walk(t, 2.2, 1);
      else if (t < 28.6) fd.idle(t);
      else fd.idle(t, { aL: [20, -20, 80], aR: [120, 10, 0] });
      fd.face(t < 26.6 ? 'focus' : t < 27.6 ? 'angry' : 'grin', t);
      const hu = clamp((t - 26.6) / 1);
      hel.visible = t < 27.6; hel.position.set(.9 * hu, .2 + 1.2 * hu, 0); hel.rotation.z = 1.6 * hu;
    }

    fx.userData.go(t, 4.4, 0, 1.4, .3, 1);
    fx2.userData.go(t, 21.5, .1, 2.2, .3, 1.2);
    K.shoot(S, t, SHOTS, dur);
  },
};
