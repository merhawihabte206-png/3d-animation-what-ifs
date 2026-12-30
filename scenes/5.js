import * as K from '../kit.js';
const { kf, osc, on, clamp, ease } = K;
const PI2 = Math.PI * 2, D = Math.PI / 180;
const th18 = .95 * Math.sin(PI2 * .6 * 1.7);
// swing on the bars: growing swings, then one full circle (18.0 -> 19.1)
const swing = t => { const s = t - 16.3; if (t < 18) return (.45 + .5 * clamp(s / 1.7)) * Math.sin(PI2 * .6 * s); return th18 + PI2 * ease(clamp((t - 18) / 1.1)); };
let hall, street, flash, gym, gH, yH, gS, yS, gF, gA, gB, yG, pivA, pivF, rig, holdB, bag1, bag2, arrow, fx, sign10, rd, lightPl, town = [];
const TP = [[-1.3, .2], [-1.6, -.3], [1.3, .2], [1.6, -.3], [1.35, .9]]; // townsfolk: left and right of the bars
const shots = [
  { t: 0, pos: [-.7, 1.7, 5.6], pos2: [-.7, 1.7, 5.6], look: [-.7, 1.75, 0] },
  { t: 2.4, pos: [-.4, 1.7, 5.4], pos2: [-.5, 1.7, 5.4], look: [-.6, 1.75, 0] },
  { t: 4.9, pos: [0, 2.0, 6.4], pos2: [0, 2.0, 6.4], look: [0, 2.0, 0] },
  { t: 5.4, pos: [-.7, 1.4, 4.4], pos2: [-.7, 1.4, 4.4], look: [-.7, 1.2, 0] },
  { t: 6.6, pos: [-.9, 1.2, 2.5], pos2: [-.9, 1.2, 2.5], look: [-.9, 1.0, 0] },
  { t: 7.0, pos: [-1.6, 1.5, 6.8], pos2: [-1.6, 1.5, 6.8], look: [-1.6, 1.2, 0] },
  { t: 7.8, pos: [-2.2, 1.4, 5.0], pos2: [-2.2, 1.4, 5.0], look: [-2.2, 1.0, 0] },
  { t: 8.7, pos: [-2.5, 1.2, 3.6], pos2: [-2.5, 1.2, 3.6], look: [-2.5, 1.0, 0] },
  { t: 9.8, pos: [-1.75, 1.5, 2.6], pos2: [-1.75, 1.55, 2.6], look: [-1.75, 1.3, .8] },
  { t: 10.7, pos: [-2.6, 1.5, 6.2], pos2: [-1.2, 1.5, 6.2], look: [-2.6, 1.2, 0], look2: [-1.2, 1.2, 0] },
  { t: 12.9, pos: [-.8, 1.4, 6.2], pos2: [3.2, 1.4, 6.2], look: [-.6, 1.2, 0], look2: [3.4, 1.2, 0] },
  { t: 14.5, pos: [3.7, 1.6, 5.0], pos2: [3.7, 1.6, 5.0], look: [4.0, 1.3, -.4] },
  { t: 15.3, pos: [2.2, 1.5, 3.0], pos2: [2.2, 1.5, 3.0], look: [2.9, 1.4, -1.7] },
  { t: 16.3, pos: [0, 1.9, 6.2], pos2: [0, 1.9, 6.2], look: [0, 1.9, 0] },
  { t: 17.9, pos: [-3.4, 1.6, 2.8], pos2: [-3.5, 1.6, 2.8], look: [-3.95, 1.5, .9] },
  { t: 18.7, pos: [.4, 1.8, 7.6], pos2: [.4, 1.8, 7.2], look: [.4, 1.7, 0] },
  { t: 21.2, pos: [.4, 1.9, 8.0], pos2: [.4, 1.9, 8.0], look: [.4, 1.9, -1.2] },
  { t: 23.1, pos: [0, 1.5, 5.9], pos2: [0, 1.5, 5.9], look: [0, 1.4, 1.5] },
  { t: 24.6, pos: [-.64, 1.0, 4.3], pos2: [-.64, 1.0, 4.3], look: [-.64, 1.0, 2.13] },
  { t: 26.0, pos: [0, 1.6, 4.9], pos2: [0, 1.6, 4.9], look: [0, 1.45, 1.5] },
];
export default {
  dur: 27.8,
  sfx: [[.2, 'tap'], [4.9, 'whoosh'], [5.0, 'swish'], [5.3, 'pop'], [6.9, 'tap'], [7.9, 'swish'], [9.8, 'clank'], [11.1, 'step'], [11.9, 'step'], [12.6, 'step'], [13.3, 'step'], [14.6, 'swish'], [15.2, 'gasp'], [16.6, 'whoosh'], [17.4, 'whoosh'], [18.3, 'whoosh'], [20.4, 'thud'], [21.3, 'cheer'], [23.1, 'step'], [24.6, 'ding'], [26.0, 'piano', 523], [26.5, 'gasp']],
  build(S) {
    S.mood('warm');
    // HALL (0 - 10.7)
    hall = K.group();
    hall.add(K.room('#ffd1dc', '#b98a5e'));
    hall.add(K.box(.08, 2.05, .95, '#6d3b1f', { pos: [-3.46, 1.03, -.2] })); // front door on left wall
    yH = K.person('you'); hall.add(yH.root);
    gH = K.person('grandma'); hall.add(gH.root); gH.hold(K.handbag(), 'L');
    // STREET (10.7 - 16.3)
    street = K.group();
    street.add(K.outdoors());
    street.add(K.at(K.church(), -.9, 0, -2.6, 0));
    street.add(K.at(K.tree(1), -4.8, 0, -3.4, 0), K.at(K.tree(1), 2.2, 0, -2.9, 0));
    rd = K.at(K.redDoor(), 4.1, 0, -.8, 0);
    rd.children[1].visible = false; // dark backing: the light shows when the door opens
    lightPl = new K.THREE.Mesh(new K.THREE.PlaneGeometry(1, 2), K.flat('#fff3b0'));
    lightPl.position.set(0, 1, 0); rd.add(lightPl);
    street.add(rd);
    gS = K.person('grandma'); street.add(gS.root); gS.hold(K.handbag(), 'R');
    yS = K.person('you'); street.add(yS.root);
    // FLASH (4.9 - 5.4): gran upside down on the bars
    flash = K.group();
    const bk = new K.THREE.Mesh(new K.THREE.PlaneGeometry(16, 9), K.flat('#ff6fb1')); bk.position.set(0, 2, -2.2); flash.add(bk);
    flash.add(K.bars(1.95));
    pivF = K.group(); pivF.position.set(0, 1.95, 0); flash.add(pivF);
    gF = K.person('grandma'); pivF.add(gF.root); gF.at(0, -1.5, 0, 90).pose({ aL: [180, 8, 0], aR: [180, 8, 0] }).face('happy');
    // SECRET GYM (16.3 - end)
    gym = K.group();
    gym.add(K.room('#5b3fa8', '#3a2a63', { w: 9, window: false }));
    gym.add(K.bars(1.95));
    sign10 = K.sign('10', .8, .6); sign10.position.set(0, 2.5, -2.9); gym.add(sign10);
    gym.add(K.box(.08, 2.1, 1, '#2a1d4d', { pos: [-4.46, 1.05, 1] })); // side door
    pivA = K.group(); pivA.position.set(0, 1.95, 0); gym.add(pivA);
    gA = K.person('grandma'); pivA.add(gA.root); gA.at(0, -1.5, 0, 90).pose({ aL: [180, 8, 0], aR: [180, 8, 0] });
    rig = K.group(); rig.position.set(0, 1.33, 0); gym.add(rig);
    holdB = K.group(); rig.add(holdB);
    gB = K.person('grandma'); holdB.add(gB.root); gB.root.position.set(0, -.85, 0);
    bag1 = K.gymBag('YOU'); gB.hold(bag1, 'R'); bag1.rotation.x = 80 * D;
    yG = K.person('you'); gym.add(yG.root);
    bag2 = K.gymBag('YOU'); yG.hold(bag2, 'R'); bag2.rotation.x = 80 * D;
    town = K.townsfolk(5); town.forEach(p => gym.add(p.root));
    arrow = S.add(K.redArrow());
    fx = S.add(K.burst());
    S.add(hall, street, flash, gym);
  },
  tick(t, S) {
    hall.visible = on(t, 0, 4.9) || on(t, 5.4, 10.7);
    flash.visible = on(t, 4.9, 5.4);
    street.visible = on(t, 10.7, 16.3);
    gym.visible = t >= 16.3;

    // ---- hall ----
    const hx = kf(t, [[7, -.7], [8, -2.6], [10.3, -2.6], [10.6, -3.4]]);
    const hry = t < 7 ? kf(t, [[5.6, 0], [6.6, 360]]) : t < 8 ? -90 : t < 10.3 ? 0 : -90;
    const hwalk = (t >= 7 && t < 8) || (t >= 10.3 && t < 10.6);
    const drop = t > 8.7;
    gH.at(hx, 0, .2, hry);
    if (hwalk) gH.walk(t, 1.8);
    else gH.idle(t, {
      aR: t < 7 ? [150 + osc(t, 1.2, 14), 25, 20] : (t > 7.9 && t < 8.7) ? [150 + osc(t, 1.2, 14), 25, 20] : [6, 9, 12],
      aL: drop ? [6, 9, 12] : [6 + osc(t, 1, 8), 9, 12],
      up: drop ? kf(t, [[8.7, 0], [9.8, -.4]]) : 0,
      lL: drop ? kf(t, [[8.7, [0, 0]], [9.8, [35, 75]]]) : [0, 0],
      lR: drop ? kf(t, [[8.7, [0, 0]], [9.8, [35, 75]]]) : [0, 0],
    }).face('happy', t);
    arrow.userData.follow(t, gH, 3.6);
    yH.at(-1.75, 0, .8, 0).idle(t, { aR: on(t, 7.9, 8.8) ? [150 + osc(t, 1.2, 14), 25, 20] : [6, 9, 12] }).face(t < 7.9 ? 'calm' : t < 9.8 ? 'happy' : 'shock', t);

    // ---- flash ----
    if (flash.visible) { pivF.rotation.z = Math.PI + osc(t, .8, .15); gF.face('happy', t); }

    // ---- street ----
    const sx = kf(t, [[10.7, -2.2], [12.9, -.6], [14.5, 3.4], [14.95, 4.1]]);
    const sz = kf(t, [[14.5, .2], [14.95, -.8]]);
    gS.root.visible = on(t, 10.7, 14.95);
    gS.at(sx, 0, sz, 90).walk(t, 1.8).face('calm', t);
    const yx = kf(t, [[10.7, -3.2], [12.9, -1.6], [14.5, 2.0], [14.9, 3.1]]);
    const yz = kf(t, [[14.5, -2.2], [14.9, -1.7]]);
    if (t < 14.9) yS.at(yx, 0, yz, 90).walk(t, 1.6, .8).face('calm', t);
    else yS.at(3.1, 0, -1.7, 0).idle(t, { side: -14, aR: [30, 20, 10] }).face(t < 15.3 ? 'focus' : 'shock', t);
    rd.userData.open(ease(clamp((t - 14.6) / .6)));
    lightPl.visible = t > 14.9;

    // ---- gym ----
    pivA.visible = on(t, 16.3, 19.3);
    pivA.rotation.z = swing(t);
    gA.face('grin', t);
    rig.visible = t >= 19.3;
    if (t < 20.4) {
      // let go, fly over the bars with a full turn, land in front of them
      const fl = clamp((t - 19.3) / 1.1);
      rig.position.set(1.2 * fl, 1.33 + (.85 - 1.33) * fl + 1.4 * Math.sin(Math.PI * fl), 1.5 * fl);
      rig.rotation.z = th18 * (1 - ease(fl)) - PI2 * fl;
      holdB.rotation.y = kf(t, [[19.3, 90 * D], [20.4, 0]]);
      gB.pose({ aL: [180, 8, 0], aR: [180, 8, 0] }).face('grin', t);
    } else if (t < 23.1) {
      rig.position.set(1.2, .85, 1.5); rig.rotation.z = 0; holdB.rotation.y = 0;
      gB.pose({ aL: [180, 8, 0], aR: [180, 8, 0] }).face('grin', t);
    } else if (t < 24.2) {
      rig.position.set(kf(t, [[23.1, 1.2], [24.2, .4]]), .85, 1.5); rig.rotation.z = 0;
      holdB.rotation.y = -90 * D;
      gB.walk(t, 1.8).face('grin', t);
    } else {
      rig.position.set(.4, .85, 1.5); rig.rotation.z = 0;
      holdB.rotation.y = t < 24.7 ? kf(t, [[24.2, -90 * D], [24.7, 0]]) : 0;
      gB.pose({ aL: [-20, 10, 30], aR: t < 26 ? [80, 0, 0] : [150, 40, 0] }).face('sly', t);
    }
    bag1.visible = on(t, 23.1, 24.4);
    bag2.visible = t >= 24.4;
    // you: stays at the side door during the flip, then walks in
    if (t < 21.3) yG.at(-3.95, 0, .9, 0).idle(t, { aR: [6, 9, 12] }).face(t < 17.9 ? 'focus' : 'shock', t);
    else if (t < 22.9) yG.at(kf(t, [[21.3, -3.95], [22.9, -.4]]), 0, kf(t, [[21.3, .9], [22.9, 1.5]]), 90).walk(t, 1.8).face('focus', t);
    else if (t < 23.1) yG.at(-.4, 0, 1.5, kf(t, [[22.9, 90], [23.1, 0]])).idle(t).face('grin', t);
    else yG.at(-.4, 0, 1.5, 0).idle(t, { aR: kf(t, [[24.0, [6, 9, 12]], [24.4, [80, 0, 0]]]) }).face(t < 26 ? 'grin' : 'shock', t);
    // townsfolk at the sides, cheering after 21.2
    const cheer = on(t, 21.2, 22.8);
    town.forEach((p, i) => {
      const [x, z] = TP[i];
      const jump = cheer ? Math.abs(osc(t, 1.6, .18, i * .13)) : 0;
      p.at(x, jump, z, 0).idle(t, cheer ? { aL: [170, 30, 10], aR: [170, -30, 10] } : {}).face(cheer ? 'grin' : 'calm', t);
    });
    sign10.visible = t >= 21.2;
    sign10.position.y = kf(t, [[21.2, .2], [22.2, 2.5]]);
    // burst effects (one at a time)
    if (on(t, 4.9, 5.45)) fx.userData.go(t, 4.9, 0, 1.9, .6, 1.6);
    else if (on(t, 20.4, 20.95)) fx.userData.go(t, 20.4, 1.2, .5, 1.5, 1.2);
    else if (on(t, 21.2, 21.75)) fx.userData.go(t, 21.2, 0, 2, .8, 1);
    else fx.visible = false;

    K.shoot(S, t, shots, 27.8);
  },
};
