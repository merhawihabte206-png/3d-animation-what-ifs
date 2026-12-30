import * as K from '../kit.js';
const { kf, osc, clamp } = K;
const dur = 30.4;
// sw(t, t0, d): 0 before t0, a smooth bump from t0 to t0+d, 0 after
const sw = (t, t0, d = .5) => { const u = (t - t0) / d; return u < 0 || u > 1 ? 0 : Math.sin(u * Math.PI); };
// tapping gets faster: phase speeds up from 2 Hz to about 3.3 Hz
const tapS = t => { const u = Math.max(0, t - 8.7); return Math.sin((2 * u + .25 * u * u) * 2 * Math.PI); };
const SHOTS = [
  { t: 0, pos: [0, 1.55, 4.3], pos2: [.2, 1.6, 4.0], look: [0, 1.2, 0] },
  { t: 5.3, pos: [-.45, 1.3, 2.7], pos2: [-.45, 1.35, 2.4], look: [-.45, 1.2, 0] },
  { t: 6.3, pos: [0, 1.5, 4.6], pos2: [0, 1.55, 4.3], look: [0, 1.05, 0] },
  { t: 8.7, pos: [0, 1.5, 4.6], pos2: [0, 1.55, 4.3], look: [0, 1.25, 0] },
  { t: 11.3, pos: [0, 1.6, 4.8], pos2: [0, 1.6, 4.5], look: [0, 1.3, 0] },
  { t: 13.6, pos: [.5, 1.6, 5.6], pos2: [.5, 1.65, 5.3], look: [.5, 1.55, 0] },
  { t: 17.4, pos: [0, 1.5, 6.2], pos2: [0, 1.6, 6.0], look: [0, 1.25, 0] },
  { t: 21.5, pos: [.5, 1.7, 3.6], pos2: [.5, 1.75, 3.3], look: [.5, 1.5, 0] },
  { t: 23.3, pos: [0, 1.4, 6.4], pos2: [0, 1.45, 6.2], look: [0, 1.3, 0] },
  { t: 25.0, pos: [.2, 1.5, 5.2], pos2: [0, 1.5, 5.0], look: [0, 1.2, 0] },
  { t: 26.6, pos: [.15, 1.55, 3.0], pos2: [.15, 1.6, 2.8], look: [.15, 1.4, 0] },
  { t: 27.6, pos: [0, 1.5, 4.6], pos2: [0, 1.55, 4.4], look: [0, 1.5, 0] },
  { t: 28.6, pos: [0, 1.5, 4.0], pos2: [0, 1.5, 3.8], look: [0, 1.5, 0] },
];
let kitchen, arena, crowd, kid, gran, you, champ, fin, tf, pan, pan2, champSw, flySw, hel, arrow, fx, fx2, kidStk, granStk, youStk, finStk;
// dancing in step: both arms up with sticks, sway and twist
const dancing = (P, t, ph = 0, q = {}) => P.pose({ aL: [125 + osc(t, 1, 35, ph), 28 + osc(t, 1, 18, ph), 15], aR: [125 + osc(t, 1, 35, ph), 28 + osc(t, 1, 18, ph), 15], lL: [osc(t, 1, 6, ph), 4], lR: [-osc(t, 1, 6, ph), 4], side: osc(t, 1, 8, ph), twist: osc(t, 1, 12, ph), up: osc(t, 2, .015, ph), ...q });
const SWORD = { aL: [150, -15, 0], aR: [150, -15, 0] };

export default {
  dur,
  sfx: [[4.4, 'swish'], [6.3, 'step'], [6.9, 'whoosh'], [7.7, 'whoosh'], [9.0, 'tap'], [9.5, 'tap'], [9.9, 'tap'], [10.3, 'tap'], [10.6, 'tap'], [11.7, 'clank'], [12.3, 'clank'], [12.9, 'clank'], [13.7, 'cheer'], [17.6, 'swish'], [18.7, 'whoosh'], [19.6, 'whoosh'], [20.6, 'whoosh'], [21.5, 'clank'], [23.3, 'cheer'], [25.0, 'step'], [27.6, 'ding'], [28.6, 'piano', 523]],
  build(S) {
    // kitchen set: table with pancakes behind the fight
    const kg = K.kitchen(); kg.add(K.at(K.table(1.5, .8, .75, '#b9713a'), .7, 0, -1.4)); pan = K.at(K.pancakes(6), .7, .785, -1.4); kg.add(pan); kitchen = S.add(kg);
    // arena set: outdoors, crowd behind, two flags
    const ag = K.outdoors(); ag.add(K.at(K.flag('#e53935'), -3.6, 0, -3.5), K.at(K.flag('#1e88e5'), 3.6, 0, -3.5)); crowd = K.crowd(9, -4.5, 2, .92); ag.add(crowd); arena = S.add(ag);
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
    pan2 = K.pancakes(7); pan2.scale.setScalar(1.3); pan2.rotation.x = 1.57; fin.hold(pan2, 'L');
    hel = K.helmet('#90a4ae'); hel.position.y = .2; fin.hc.add(hel);
    arrow = S.add(K.redArrow()); fx = S.add(K.burst()); fx2 = S.add(K.burst('#ffeb3b', 14));
  },
  tick(t, S) {
    S.mood(t < 13.6 ? 'warm' : 'day');
    kitchen.visible = t < 13.6; arena.visible = t >= 13.6;
    const inArena = t >= 13.6;
    kid.root.visible = t < 11.3; gran.root.visible = t < 13.6; you.root.visible = t >= 11.3;
    champ.root.visible = t >= 13.6 && t < 25; tf.forEach(p => { p.root.visible = inArena; });
    fin.root.visible = t >= 25; pan2.visible = t >= 28.6;
    champSw.visible = t < 21.5; flySw.visible = t >= 21.5 && t < 23.4;

    // kid (6 years old): dance, sword pose, step, spin, duck, tapping
    const ku = sw(t, 7.7, .9), kTap = t >= 8.7 && t < 11.3 ? { aR: [140, -48 + 10 * tapS(t), 10] } : {};
    const kd = kid.at(-.45 - .35 * sw(t, 6.3, .6), 0, 0, kf(t, [[6.9, 0], [7.6, 360]]));
    if (t >= 4.4 && t < 5.3) kd.pose(SWORD);
    else dancing(kd, t, 0, { up: -.3 * ku, lL: [25 * ku, 60 * ku], lR: [25 * ku, 60 * ku], ...kTap });
    kd.face(t < 6.3 ? 'happy' : t < 8.7 ? 'focus' : 'grin', t);

    // gran: dance, sword pose, sweep over the kid's head, tapping, then three swings
    const gS = Math.max(sw(t, 11.4, .6), sw(t, 12.0, .6), sw(t, 12.6, .6));
    let gq = {};
    if (t >= 7.7 && t < 8.7) gq = { aL: [180, 90 - 120 * clamp((t - 7.7) / .9), 0] };
    else if (t >= 8.7 && t < 11.3) gq = { aL: [140, -48 + 10 * tapS(t), 10] };
    else if (t >= 11.3) gq = { aL: [170 - 80 * gS, 10, 10] };
    const gd = gran.at(.45, 0, 0, 0);
    if (t >= 4.4 && t < 5.3) gd.pose(SWORD); else dancing(gd, t, 0, gq);
    gd.face(t < 4.4 ? 'sly' : t < 7.7 ? 'grin' : t < 8.7 ? 'shock' : t < 11.3 ? 'focus' : 'angry', t);
    arrow.userData.follow(t, gd, 5.1);

    // grown you (kitchen): blocks the three swings with eyes closed
    if (t >= 11.3 && t < 13.6) you.at(-.45, 0, 0, 0).idle(t, { aR: [100 + 65 * gS, 15, 0], aL: [30, 15, 0] }).face('proud', t);

    // arena: champion, you dodge, sword flies away, crowd cheers
    if (inArena) {
      const yd = sw(t, 20.6, .7);
      const yq = { up: -.3 * yd, lL: [25 * yd, 60 * yd], lR: [25 * yd, 60 * yd] };
      if (t >= 23.3) yq.aR = [172, 5, 0];
      const yy = you.at(-.5 - .3 * sw(t, 18.7, .6), 0, 0, kf(t, [[19.6, 0], [20.4, 360]]));
      yy.idle(t, yq).face(t < 23.3 ? 'focus' : t < 25 ? 'grin' : t < 27.6 ? 'focus' : t < 28.6 ? 'shock' : 'grin', t);
      tf[0].at(-.35, -.25, -1.0, 20).sit({ head: [30, 0, 0] }).face('sad', t);
      tf[1].at(1.35, -.25, -1.2, -20).sit({ head: [30, 0, 0] }).face('sad', t);
    }
    if (t >= 13.6 && t < 25) {
      const cA = t < 17.4 ? [172, 4, 0] : t < 21.5 ? [175 - 140 * sw(t, 17.6, .55), 4, 0] : [160, 30, 0];
      const cL = t < 21.5 ? [30, 30, 10] : [160, -30, 0];
      champ.at(.5, 0, 0, 0).idle(t, { aR: cA, aL: cL }).face(t < 17.4 ? 'proud' : t < 21.5 ? 'angry' : 'shock', t);
    }
    const u = clamp((t - 21.5) / 1.5);
    flySw.position.set(.12 - .5 * u, 2.0 + 3.2 * u, .1); flySw.rotation.z = (t - 21.5) * 11;
    crowd.userData.cheer(t, t >= 23.3 ? 2.2 : .8);

    // small fighter in a big helmet walks in from the right, then the helmet comes off
    if (t >= 25) {
      const xw = 2.4 - 2.25 * clamp((t - 25) / 1.4);
      const fd = fin.at(xw, 0, 0, kf(t, [[26.4, -90], [26.9, 0]]));
      if (t < 26.4) fd.walk(t, 2.2, 1);
      else if (t < 28.6) fd.idle(t);
      else fd.idle(t, { aL: [100, -8, 25], aR: [120, 10, 0] });
      fd.face(t < 26.6 ? 'focus' : t < 27.6 ? 'angry' : 'grin', t);
      const hu = clamp((t - 26.6) / 1);
      hel.visible = t < 27.6; hel.position.set(.9 * hu, .2 + 1.2 * hu, 0); hel.rotation.z = 1.6 * hu;
    }

    fx.userData.go(t, 4.4, 0, 1.4, .3, 1);
    fx2.userData.go(t, 21.5, .1, 2.2, .3, 1.2);
    K.shoot(S, t, SHOTS, dur);
  },
};
