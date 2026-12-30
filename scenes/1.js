// 1 THE MOP. dur 28.1, set K.gym() all the time, mood 'day'.
import * as K from '../kit.js';
const { kf, osc, on, clamp } = K; const D = Math.PI / 180;
const dur = 28.1;
// sound: [second, name] or [second, 'piano', Hz]
const sfx = [[.4, 'tap'], [4.3, 'clank'], [5.5, 'boing'], [8.4, 'ding'], [9.0, 'step'], [10.1, 'step'], [11.3, 'whoosh'], [12.0, 'whoosh'], [13.5, 'step'], [16.1, 'clank'], [17.2, 'swish'], [18.4, 'swish'], [19.7, 'thud'], [20.7, 'gasp'], [22.2, 'swish'], [23.2, 'ding'], [24.1, 'step'], [26.0, 'thud'], [26.4, 'piano', 523]];
// camera: hard cut at each t, slow move pos -> pos2
const SHOTS = [
  { t: 0, pos: [.25, 1.5, 6.3], pos2: [.25, 1.5, 6.0], look: [.25, 1.1, 0] },
  { t: 4.3, pos: [-.3, 1.65, 3.4], pos2: [-.3, 1.65, 3.2], look: [-.3, 1.7, .6], shake: .03 },
  { t: 5.5, pos: [-.3, 1.2, 4.6], pos2: [-.3, 1.2, 4.4], look: [-.3, 1.15, .2] },
  { t: 7.6, pos: [.9, 1.9, 1.4], pos2: [.9, 1.9, 1.2], look: [.9, 1.85, -1.2], fov: 34 },
  { t: 9.0, pos: [.2, 1.3, 5.2], pos2: [.5, 1.3, 4.8], look: [.25, 1.1, .4] },
  { t: 11.3, pos: [0, 1.4, 5.6], pos2: [0, 1.4, 5.4], look: [0, 1.3, 0] },
  { t: 13.5, pos: [0, 1.5, 6.2], pos2: [0, 1.5, 6.0], look: [0, 1.25, 0] },
  { t: 17.2, pos: [.5, 1.4, 4.8], pos2: [.4, 1.4, 4.6], look: [.2, 1.3, .2], shake: .02 },
  { t: 20.7, pos: [-2.6, 1.6, 4.8], pos2: [2.6, 1.6, 4.8], look: [0, 1.4, -2.4] },
  { t: 22.2, pos: [-.2, 1.6, 5.0], pos2: [-.2, 1.6, 4.8], look: [-.1, 1.3, 0] },
  { t: 24.1, pos: [.6, 1.5, 8.0], pos2: [.6, 1.5, 7.8], look: [.6, 1.2, 0] },
  { t: 26, pos: [.2, 1.6, 6.6], pos2: [.2, 1.6, 6.4], look: [-.2, 1.2, 0], shake: .08 },
  { t: 27, pos: [-.45, 1.6, 4.6], pos2: [-.45, 1.6, 4.4], look: [-.45, 1.6, 0] },
];
let SC, kid, dad, you, youS, strong, crowd, M0, tag0, gold, goldTag, arrow, fx;
const par = (o, p) => { if (o.parent !== p) p.add(o); };
const goldify = m => { m.traverse(o => { if (o.isMesh && o.material && o.material.color && o.material.color.getHexString() === '2f7bff') o.material.color.set('#ffb300'); }); return m; };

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
    kid = S.add(K.person('kid'));
    dad = S.add(K.person('dad'));
    youS = S.add(K.person('you', { size: .85 }));
    you = S.add(K.person('you'));
    strong = S.add(K.person('coach'));
    crowd = K.townsfolk(3).map(p => S.add(p));
    M0 = K.mop(2.3);
    tag0 = K.weightTag('32 KG');
    tag0.position.set(0, 1.95, .12);
    M0.add(tag0);
    SC.add(M0);
    gold = goldify(K.mop(1.9));
    goldTag = K.weightTag('64 KG', '#ffd54a');
    goldTag.position.set(0, 1.75, .12);
    gold.add(goldTag);
  },
  tick(t, S) {
    // ---- kid (you at 8): hands on the mop, then drags and pushes it
    const kx = kf(t, [[0, -.3], [9, -.3], [10.1, .1], [11.3, .6]]);
    kid.root.visible = t < 11.3;
    kid.at(kx, 0, .2, 0);
    let kp;
    if (t < 5.5) kp = { aL: [88, -12, 8], aR: [88, -12, 8], lean: 8 + osc(t, 2, 1.5), lL: [8, 20], lR: [-8, 20], head: [-8, 0, osc(t, 3, 4)] };
    else if (t < 7.6) kp = { aL: [96, -12, 10], aR: [96, -12, 10], lean: kf(t, [[5.5, 8], [6.2, -14], [7.6, -8]]) + osc(t, 9, 3), lL: [14, 25], lR: [-14, 25], head: [-10, 0, osc(t, 9, 6)] };
    else if (t < 9.0) kp = { aL: [96, -12, 10], aR: [96, -12, 10], lean: -8 + osc(t, 6, 1), lL: [14, 25], lR: [-14, 25] };
    else if (t < 10.1) kp = { aL: [96, -12, 12], aR: [96, -12, 12], lean: kf(t, [[9, -8], [10.1, -18]]), lL: [16, 22], lR: [-4, 22] };
    else kp = { aL: [100, -10, 10], aR: [100, -10, 10], lean: kf(t, [[10.1, -18], [10.6, 8], [11.3, 14]]), lL: [16, 24], lR: [-4, 24] };
    kid.pose(kp).face('focus', t);

    // ---- dad: arms folded at the back, then grin; walks in with the gold mop at 24.1
    dad.root.visible = t < 11.3 || t >= 24.1;
    if (t < 11.3) dad.at(.9, 0, -1.2, -20).idle(t, { aL: [62, -12, 115], aR: [62, -12, 115] }).face(t < 8.4 ? 'sly' : t < 11.3 ? 'grin' : 'proud', t);
    else { dad.at(kf(t, [[24.1, 2.6], [26, 1.1]]), 0, -.4, -90); (t < 26 ? dad.walk(t, 1.8) : dad.idle(t)).face('grin', t); }

    // ---- 'you' at 11.3 swings the mop over the head (kid version, size .85)
    youS.root.visible = on(t, 11.3, 13.5);
    youS.at(0, 0, .2, 0).pose({ aR: [180, (t - 11.3) / 2.2 * 720, 0], aL: [20, -10, 10], lean: 2 }).face('calm', t);

    // ---- grown 'you' mops calmly, lifts the mop high with one straight arm
    you.root.visible = t >= 13.5 && !on(t, 20.7, 22.1);
    you.at(-.8, 0, .2, 0);
    if (t < 22.2) you.pose({ aL: [70 + osc(t, .6, 10), -12, 22], aR: [25, 10, 30], lean: 4 + osc(t, .6, 2) }).face('calm', t);
    else you.pose({ aL: [kf(t, [[22.2, 70], [22.8, 178], [24, 178], [24.6, 60]]), kf(t, [[22.2, -12], [22.8, 8], [24, 8], [24.6, -12]]), kf(t, [[22.2, 22], [22.8, 0]])], aR: [25, 10, 30], lean: kf(t, [[22.2, 4], [22.8, -4]]) }).face(t < 26 ? 'calm' : 'shock', t);

    // ---- strong walks in from the right (13.5-16.1), grabs, pulls, slips and sits (19.7)
    strong.root.visible = t >= 13.5 && !on(t, 20.7, 22.1);
    if (t < 16.1) strong.at(kf(t, [[13.5, 4.2], [16.1, .5]]), 0, .3, -90).walk(t, 1.8, 1).face('angry', t);
    else if (t < 19.7) strong.at(.5, 0, .3, -90).pose({ aL: [90, -8, 8], aR: [90, -8, 8], lean: kf(t, [[16.1, 0], [17.2, -6], [18.4, -18], [19.2, -12], [19.7, -22]]) + (t > 17.2 ? osc(t, 3, 2) : 0), lL: [10, 12], lR: [-10, 12] }).face('angry', t);
    else { const f = kf(t, [[19.7, 0], [20.3, 1]]); strong.at(.5 + .4 * f, 0, .3, -90).pose({ aL: [60, -15, 20], aR: [60, -15, 20], lean: -22 - 40 * f, lL: [88 * f, 88 * f], lR: [88 * f, 88 * f], up: -.45 * f }).face(t < 19.7 ? 'angry' : 'shock', t); }

    // ---- gym people in a row at the back; all shock at 20.7
    crowd.forEach((c, i) => c.at(-1.6 + i * 1.6, 0, -2.4, 0).idle(t).face(t >= 20.7 ? 'shock' : 'calm', t));

    // ---- the mop: on the floor with the kid, in the swing hand, on the floor, lifted, gone
    M0.visible = !(on(t, 20.7, 22.1) || t >= 24);
    if (t < 11.3) { par(M0, SC); M0.position.set(kx, 0, .6); M0.rotation.set(0, 0, 0); }
    else if (t < 13.5) { par(M0, youS.aR.hand); M0.position.set(0, .8, 0); M0.rotation.set(0, 0, 0); }
    else if (t < 22.2) { par(M0, SC); M0.position.set(-.3 + osc(t, .6, .12), 0, .3); M0.rotation.set(0, 0, osc(t, .6, 3) * D); }
    else { par(M0, SC); M0.position.set(...kf(t, [[22.2, [-.3, 0, .3]], [22.8, [1.27, 0, .2]]])); M0.rotation.set(0, 0, kf(t, [[22.2, 0], [22.8, 47]]) * D); }
    tag0.scale.setScalar(t >= 4.3 && t < 5.5 ? kf(t, [[4.3, 1], [4.6, 1.6], [5.5, 1.6]]) : 1);

    // ---- the gold mop: on dad's shoulder, then it hits the floor at 26.0
    if (t < 24.1) { if (gold.parent) gold.parent.remove(gold); }
    else if (t < 26) { par(gold, dad.root); gold.position.set(.22, .35, -.15); gold.rotation.set(0, 0, -.35); }
    else { par(gold, SC); const f = clamp((t - 26) / .35); gold.position.set(-.1, .5 * (1 - f) * (1 - f), .35); gold.rotation.set(0, 0, (1 - f) * .6); }
    goldTag.scale.setScalar(t >= 26 ? 1.2 : 1);

    arrow.userData.follow(t, kid, 5.5);
    fx.userData.go(t, 26, -.05, .05, .35, 1);
    K.shoot(S, t, SHOTS, dur);
  }
};
