// 1 THE MOP. dur 28.1, set K.gym() all the time, mood 'day'.
import * as K from '../kit.js';
const { kf, osc, on, clamp } = K; const D = Math.PI / 180;
const dur = 28.1;
// sound: [second, name] or [second, 'piano', Hz]
const sfx = [[.4, 'tap'], [4.4, 'clank'], [5.5, 'boing'], [8.4, 'ding'], [9.0, 'step'], [9.6, 'step'], [10.1, 'step'], [10.7, 'step'], [11.3, 'whoosh'], [11.9, 'whoosh'], [13.5, 'step'], [16.1, 'clank'], [17.2, 'swish'], [18.4, 'swish'], [19.7, 'thud'], [20.7, 'gasp'], [22.2, 'swish'], [23.2, 'ding'], [24.1, 'step'], [26.0, 'thud'], [26.4, 'piano', 523]];
// camera: hard cut at each t, slow move pos -> pos2
const SHOTS = [
  { t: 0, pos: [0, 1.75, 4.4], pos2: [0, 1.75, 4.2], look: [0, 1.6, 0] },
  { t: 2.4, pos: [.9, 1.85, 2.6], pos2: [.9, 1.85, 2.4], look: [.9, 1.75, -1.2], fov: 38 },
  { t: 4.4, pos: [-.2, 1.9, 3.4], pos2: [-.2, 1.9, 3.2], look: [-.2, 1.9, .6], shake: .03 },
  { t: 5.5, pos: [.15, 1.4, 4.4], pos2: [.15, 1.4, 4.2], look: [.1, 1.25, .2] },
  { t: 7.6, pos: [.9, 1.9, 1.4], pos2: [.9, 1.9, 1.2], look: [.9, 1.85, -1.2], fov: 34 },
  { t: 9.0, pos: [.2, 1.4, 5.2], pos2: [.3, 1.4, 4.9], look: [.1, 1.3, .2] },
  { t: 11.3, pos: [0, 2.2, 8.2], pos2: [0, 2.2, 8.0], look: [0, 2.1, 0] },
  { t: 13.5, pos: [0, 1.5, 6.9], pos2: [0, 1.5, 6.7], look: [0, 1.3, 0] },
  { t: 20.7, pos: [-2.6, 1.6, 4.8], pos2: [2.6, 1.6, 4.8], look: [0, 1.4, -2.4] },
  { t: 22.2, pos: [.2, 2.3, 8.4], pos2: [.2, 2.3, 8.2], look: [.1, 2.0, 0] },
  { t: 24.1, pos: [.6, 1.55, 6.4], pos2: [.5, 1.55, 6.2], look: [.7, 1.25, 0] },
  { t: 26, pos: [0, 1.6, 6.6], pos2: [0, 1.6, 6.4], look: [.1, 1.3, 0], shake: .08 },
  { t: 27, pos: [0, 1.7, 5.8], pos2: [0, 1.7, 5.6], look: [0, 1.65, 0] },
];
let SC, kid, dad, you, youS, strong, side, row, M0, tag0, gold, goldTag, arrow, fx, drops;
const par = (o, p) => { if (o.parent !== p) p.add(o); };
const goldify = m => { m.traverse(o => { if (o.isMesh && o.material && o.material.color && o.material.color.getHexString() === '2f7bff') o.material.color.set('#ffb300'); }); return m; };
// both hands on the handle, one arm each side of the body (kid, hold pose)
const HOLD = { aL: [88, 0, 8], aR: [88, -80, 8] };

export default {
  dur, sfx,
  build(S) {
    SC = S.scene;
    S.mood('day');
    S.add(K.gym());
    // backdrop and floor past the gym room, so no black edge shows in the close shots
    const wall = new K.THREE.Mesh(new K.THREE.PlaneGeometry(80, 30), K.mat('#3b4a8c')); wall.position.set(0, 10, -3.6); SC.add(wall);
    const fl = new K.THREE.Mesh(new K.THREE.PlaneGeometry(80, 80), K.mat('#2d3142')); fl.rotation.x = -Math.PI / 2; fl.position.y = -.002; SC.add(fl);
    arrow = S.add(K.redArrow());
    fx = S.add(K.burst());
    kid = S.add(K.person('kid', { size: .95 }));
    // sweat drops on the kid's head, shown 5.5-7.6
    drops = [K.ball(.05, '#7fd8ff', { line: 0, shadow: false, pos: [.38, .25, .2] }), K.ball(.05, '#7fd8ff', { line: 0, shadow: false, pos: [-.4, .3, .15] })];
    drops.forEach(d => kid.hc.add(d));
    dad = S.add(K.person('dad'));
    youS = S.add(K.person('you', { size: .85 }));
    you = S.add(K.person('you'));
    strong = S.add(K.person('coach'));
    const crowd = K.townsfolk(6).map(p => S.add(p));
    side = crowd.slice(0, 2); row = crowd.slice(2);
    M0 = K.mop(2.6);
    tag0 = K.weightTag('32 KG');
    tag0.position.set(0, 2.2, .12);
    M0.add(tag0);
    SC.add(M0);
    gold = goldify(K.mop(2.1));
    goldTag = K.weightTag('64 KG', '#ffd54a');
    goldTag.position.set(0, 1.9, .12);
    gold.add(goldTag);
  },
  tick(t, S) {
    // ---- kid (you at 8): hands on the handle. Pull 5.5-7.6, drag 9-10.1 walking back, push 10.1-11.3 walking in
    const kz = kf(t, [[0, .2], [9, .2], [10.1, -.5], [11.3, .3]]);
    kid.root.visible = t < 11.3;
    kid.at(0, 0, kz, 0);
    if (t < 5.5) kid.pose({ ...HOLD, lean: 6 + osc(t, 2, 1.2), lL: [8, 20], lR: [-8, 20], head: [-8, 0, osc(t, 3, 3)] }).face('focus', t);
    else if (t < 7.6) kid.pose({ aL: [100, 0, 12], aR: [100, -80, 12], lean: kf(t, [[5.5, 6], [6.2, -8], [7.6, -4]]) + osc(t, 8, 2), side: osc(t, 9, 3), up: -.22, lL: [12, 45], lR: [-12, 45], head: [-10, 0, osc(t, 9, 6)] }).face('angry', t);
    else if (t < 9) kid.pose({ ...HOLD, lean: -4, lL: [8, 20], lR: [-8, 20] }).face('focus', t);
    else if (t < 10.1) kid.walk(t, -1.6, .85, { ...HOLD, lean: -12 }).face('focus', t);
    else kid.walk(t, 1.6, .85, { aL: [95, 0, 10], aR: [95, -80, 10], lean: 12 }).face('focus', t);
    drops.forEach(d => d.visible = on(t, 5.5, 7.6));

    // ---- dad: arms folded at the back, sly, then grin; walks in with the gold mop at 24.1
    dad.root.visible = t < 11.3 || t >= 24.1;
    if (t < 11.3) dad.at(.9, 0, -1.2, -20).idle(t, { aL: [62, -12, 115], aR: [62, -12, 115] }).face(t < 8.4 ? 'sly' : t < 11.3 ? 'grin' : 'proud', t);
    else { dad.at(kf(t, [[24.1, 2.2], [25.9, .45], [28.1, .45]]), 0, -.4, -90); (t < 25.9 ? dad.walk(t, 1.8) : dad.idle(t)).face('grin', t); }

    // ---- kid (size .85 'you') at 11.3: the mop is in the raised hand and spins like a helicopter over the head
    youS.root.visible = on(t, 11.3, 13.5);
    youS.at(0, 0, .2, 0).pose({ aR: [180, 0, 0], aL: [20, -10, 10], lean: 2 }).face('calm', t);

    // ---- grown 'you' mops calmly, then lifts the mop high in one straight arm
    you.root.visible = t >= 13.5 && !on(t, 20.7, 22.1);
    you.at(-.6, 0, .2, 0);
    if (t < 22.2) you.pose({ aL: [80 + osc(t, .6, 6), 25, 12], aR: [25, 10, 30], lean: 4 + osc(t, .6, 2) }).face('calm', t);
    else you.pose({ aL: [kf(t, [[22.2, 80], [22.8, 178], [24, 178], [24.6, 60]]), kf(t, [[22.2, 25], [22.8, 0], [24, 0], [24.6, 25]]), kf(t, [[22.2, 12], [22.8, 0]])], aR: [25, 10, 30], lean: kf(t, [[22.2, 4], [22.8, -4]]) }).face(t < 26 ? 'calm' : 'shock', t);

    // ---- strong walks in from the right, turns 3/4 to camera, both hands on the handle, pulls, slips and sits
    strong.root.visible = t >= 13.5 && t < 24 && !on(t, 20.7, 22.1);
    if (t < 16.1) {
      const sx = kf(t, [[13.5, 4.2], [15, 1.0], [16.1, .2]]), ry = kf(t, [[13.5, -90], [15, -90], [15.8, -40]]);
      strong.at(sx, 0, .3, ry).walk(t, 1.8, 1).face('angry', t);
    } else if (t < 19.7) {
      strong.at(.2, 0, .3, -40).pose({ ...HOLD, lean: kf(t, [[16.1, 0], [17.2, -6], [18.4, -18], [19.2, -12], [19.7, -22]]) + (t > 17.2 ? osc(t, 3, 2) : 0), lL: [10, 12], lR: [-10, 12] }).face('angry', t);
    } else {
      const f = kf(t, [[19.7, 0], [20.4, 1]]);
      strong.at(.2 + .35 * f, 0, .3 - .2 * f, -40).pose({ aL: [60, -15, 20], aR: [60, -15, 20], lean: -22 - 40 * f, lL: [88 * f, 88 * f], lR: [88 * f, 88 * f], up: -.45 * f }).face('shock', t);
    }

    // ---- gym people: two stand far back at the sides (hidden in the close shots); a row of four behind, 20.7-22.1
    side.forEach((c, i) => { c.root.visible = !(on(t, 2.4, 5.5) || on(t, 7.6, 9) || t >= 26); c.at(i ? 3.6 : -3.6, 0, -3.0, i ? -30 : 30).idle(t).face('calm', t); });
    row.forEach((c, i) => { c.root.visible = on(t, 20.7, 22.1); c.at(-1.65 + i * 1.1, 0, -2.4, 0).idle(t).face('shock', t); });

    // ---- the mop
    // hold: tilted handle beside the kid, grip at chest, handle clears the face
    const hz = kz + .36, bz = kf(t, [[0, .55], [9, .55], [10.1, .2], [11.3, 1.1]]);
    M0.visible = !(on(t, 20.7, 22.1) || t >= 24);
    if (t < 11.3) { par(M0, SC); M0.position.set(-.35, 0, hz); M0.rotation.set(0, 0, .12); }
    else if (t < 13.5) { par(M0, youS.aR.hand); M0.position.set(0, -1.3, 0); M0.rotation.set(0, (t - 11.3) * 2.2 * 2 * Math.PI, 0); }
    else if (t < 22.2) { par(M0, SC); M0.position.set(-.1 + osc(t, .6, .1), 0, .55); M0.rotation.set(0, 0, osc(t, .6, 2.5) * D); }
    else { par(M0, you.aL.hand); M0.position.set(0, -1.3, 0); M0.rotation.set(0, 0, 0); }
    tag0.visible = t >= 4.4;
    tag0.scale.setScalar(t >= 4.4 && t < 5.5 ? kf(t, [[4.4, .2], [4.7, 1.6], [5.5, 1.6]]) : 1);

    // ---- the gold mop: on dad's shoulder, then it hits the floor at 26.0
    if (t < 24.1) { if (gold.parent) gold.parent.remove(gold); }
    else if (t < 26) { par(gold, dad.root); gold.position.set(.22, .35, -.15); gold.rotation.set(0, 0, -.35); }
    else { par(gold, SC); const f = clamp((t - 26) / .35); gold.position.set(0, .5 * (1 - f) * (1 - f), .35); gold.rotation.set(0, 0, (1 - f) * .6); }
    goldTag.scale.setScalar(t >= 26 ? 1.2 : 1);

    arrow.userData.follow(t, kid, 4.3);
    fx.userData.go(t, 26, 0, .05, .35, 1);
    K.shoot(S, t, SHOTS, dur);
  }
};
