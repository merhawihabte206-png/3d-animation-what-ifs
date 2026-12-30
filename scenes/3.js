import * as K from '../kit.js';
const { kf, osc, on, clamp, ease } = K;
const { Vector3 } = K.THREE;
const D = Math.PI / 180;
const dur = 26.9;

// stairs: step i top is at y = .2*(i+1), x = -.42*i (after the stairs group turns 90 deg)
const sy = x => (x > .21 ? 0 : .2 * (Math.min(15, Math.round(-x / .42)) + 1));
const up = (t, a, b) => clamp((t - a) / (b - a));
const lerp = (a, b, p) => a + (b - a) * p;
const lerp3 = (a, b, p) => a.map((v, i) => lerp(v, b[i], p));
const cam = (S, p, l, fov = 38) => { S.cam.position.set(...p); S.cam.fov = fov; S.cam.lookAt(...l); S.cam.updateProjectionMatrix(); };

let kid, kidBasket, gp, you, sold, bp, rockG, arrow, pathG, campG, topG, stairs, bigBasket;

export default {
  dur,
  sfx: [[1.0, 'step'], [2.6, 'step'], [4.2, 'step'], [5.7, 'cheer'], [7.0, 'thud'], [9.1, 'pop'], [9.8, 'pop'], [10.5, 'pop'],
    [12.1, 'thud'], [14.5, 'whoosh'], [16.2, 'thud'], [16.85, 'thud'], [17.3, 'thud'], [17.75, 'thud'], [18.4, 'boing'],
    [19.4, 'step'], [19.7, 'step'], [20.0, 'step'], [20.3, 'step'], [20.6, 'step'], [20.9, 'step'], [22.4, 'gasp'], [23.4, 'ding'], [25.9, 'thud']],

  build(S) {
    S.mood('day');
    // sets: exactly one visible at any moment
    stairs = K.stairs(16, 1.4); stairs.rotation.y = 90 * D; // climbs toward -x (camera's left)
    pathG = S.add(K.group(K.outdoors(), stairs,
      K.at(K.tree(1.3), -5.6, 0, -3.6), K.at(K.tree(1), 2.9, 0, -3.2), K.at(K.house(), 3.7, 0, -2.4, -20)));
    campG = S.add(K.group(K.outdoors({ ground: '#a5d66f' }),
      K.at(K.tent(), -3.1, 0, -2.0, 20), K.at(K.tent('#558b2f'), 3.1, 0, -2.4, -15), K.at(K.flag('#e53935'), -4.0, 0, -1.6)));
    bigBasket = K.basket(); bigBasket.scale.setScalar(2.6); bigBasket.position.set(.9, 0, -1.3);
    [[-.22, .6, .05, 0], [.16, .63, .12, 1], [0, .8, -.08, 0], [-.14, .95, .1, 1], [.2, .93, -.06, 0], [0, 1.1, .02, 1], [-.05, 1.25, 0, 0]]
      .forEach(([x, y, z, c]) => { const r = K.rock(.22, c ? '#90a4ae' : '#b0bec5'); r.position.set(x, y, z); bigBasket.add(r); });
    topG = S.add(K.group(K.outdoors({ ground: '#8fd46a' }), K.box(3.6, .5, 2.4, '#9e9e9e', { pos: [.9, .25, 0] }),
      K.at(K.flag('#1e88e5'), -3.3, 0, -2.2), bigBasket));

    // people and props (visibility set in tick)
    kid = S.add(K.person('kid'));
    kidBasket = K.basket(); kid.torso.add(kidBasket); kidBasket.position.set(0, .05, -.45);
    gp = S.add(K.person('grandpa'));
    you = S.add(K.person('you', { hood: 0, top: '#558b2f', cap: '#33691e' }));
    sold = [0, 1, 2].map(i => S.add(K.person('you', { hood: 0, top: '#558b2f', cap: '#33691e', skin: ['#a9dcff', '#ffb3a7', '#a8efc0'][i] })));
    bp = S.add(K.backpack('#5d4037', 1.3));
    rockG = S.add(K.rock(.26, '#8d8d99'));
    arrow = S.add(K.redArrow());
  },

  tick(t, S) {
    // sets
    pathG.visible = t < 12.7 || (t >= 19.2 && t < 21.8);
    campG.visible = on(t, 12.7, 19.2);
    topG.visible = t >= 21.8;
    // who is on screen
    kid.root.visible = t < 12.7;
    gp.root.visible = t < 12.7 || t >= 21.8;
    you.root.visible = t >= 12.7;
    sold.forEach(s => { s.root.visible = on(t, 12.7, 21.8); });
    rockG.visible = on(t, 11.3, 12.7);
    arrow.userData.follow(t, kid, 5.6);

    // ---- kid: climbs with the basket, drops it, grows it, sinks ----
    if (t < 5.5) {
      const kx = -6.3 * (t / 5.5), ky = sy(kx);
      kid.at(kx, ky, 0, -90).walk(t, 1.5, 1, { lean: 12 }).face('focus', t);
      cam(S, [kx - 3.2, ky + 1.6, 3.8], [kx, ky + 1.1, 0]);
    } else if (t < 7.7) {
      const ry = kf(t, [[5.5, -90], [5.9, 0]]);
      const dip = kf(t, [[6.9, 0], [7.05, -.16], [7.5, -.04]]);
      const armUp = kf(t, [[5.5, [6, 9, 12]], [5.9, [140, 25, 20]], [6.8, [140, 25, 20]], [7.2, [6, 9, 12]]]);
      kid.at(-6.3, 3.2, 0, ry).idle(t, { up: dip, aR: armUp }).face(t < 5.9 ? 'focus' : 'happy', t);
      kidBasket.position.y = kf(t, [[6.9, .05], [7.1, -.12], [7.6, -.12]]);
      cam(S, [-6.3, 4.4, 4.7], [-6.3, 4.3, 0]);
    } else if (t < 11.3) {
      const sink = kf(t, [[9.0, 0], [9.15, .08], [9.8, .08], [9.95, .16], [10.5, .16], [10.65, .24]]);
      const sc = kf(t, [[9.0, 1], [9.1, 1.35], [9.8, 1.35], [9.9, 1.7], [10.5, 1.7], [10.6, 2.05]]);
      kid.at(-1.6, sy(-1.6), 0, -90).walk(t, 1.2, .5, { lean: 12, up: -sink }).face(t < 9 ? 'focus' : 'sad', t);
      kidBasket.scale.setScalar(sc);
      cam(S, [-6.5, 1.3, 5.0], [-1.6, 2.0, 0]);
    } else if (t < 12.7) {
      kid.at(-1.6, 1.0, 0, -90).idle(t, { up: -.24 }).face('sad', t);
      kidBasket.scale.setScalar(2.05);
      cam(S, [2.6, 2.3, 3.4], [-0.9, 1.9, 0]);
    }

    // ---- grandpa: waves, sneaks up the stairs, drops the rock, then sits at the top ----
    if (t < 12.7) {
      const p = up(t, 6, 10.8);
      const gx = t < 6 ? .7 : t < 10.8 ? lerp(.7, -.45, p) : -.45;
      const gz = t < 6 ? .9 : t < 10.8 ? lerp(.9, 0, p) : 0;
      const gy = sy(gx);
      const gry = kf(t, [[5.6, 0], [6.0, -90], [10.8, -90], [11.2, 90]]);
      gp.at(gx, gy, gz, gry);
      if (t < 5.6) {
        gp.idle(t, { aR: [140, 15, 60 + osc(t, 2.2, 30)] }).face('sly', t);
      } else if (t < 10.8) {
        gp.walk(t, 1.4, .9, { lean: 8 }).face('sly', t);
      } else {
        const ar = kf(t, [[10.8, [6, 9, 12]], [11.3, [6, 9, 12]], [11.6, [95, 10, 30]], [12.0, [95, 10, 30]], [12.3, [40, 5, 70]]]);
        const al = kf(t, [[12.0, [6, 9, 12]], [12.3, [70, 0, 120]]]);
        gp.pose({ aR: ar, aL: al }).face('sly', t);
      }
    } else if (t >= 21.8) {
      const ry = kf(t, [[21.8, 180], [23.2, 180], [23.6, 0]]);
      gp.at(.9, .1, 0, ry).sit({ aL: [30, 10, 30], aR: [30, 10, 30] }).face(t < 23.5 ? 'sly' : 'grin', t);
    }

    // ---- you: camp salute, backpack, run up, top ----
    if (t >= 12.7 && t < 17.8) {
      const sal = kf(t, [[12.6, [6, 9, 12]], [12.9, [160, 12, 135]], [16.2, [160, 12, 135]], [16.5, [6, 9, 12]]]);
      you.at(-.425, 0, 0, 0).pose({ aR: sal }).face(t < 16.4 ? 'proud' : 'calm', t);
    } else if (t >= 17.8 && t < 19.2) {
      const shrug = kf(t, [[18.4, 0], [18.7, .04], [19.0, 0]]);
      you.at(-.425, 0, 0, 0).pose({
        aR: kf(t, [[17.6, [6, 9, 12]], [18.0, [70, 42, 10]]]),
        aL: kf(t, [[18.4, [6, 9, 12]], [18.7, [25, 35, 60]], [19.0, [6, 9, 12]]]),
        head: kf(t, [[17.8, [0, 0, 0]], [18.3, [22, 0, 0]]]), up: shrug,
      }).face('calm', t);
    } else if (t >= 19.2 && t < 21.8) {
      const s = up(t, 19.2, 21.8), x = .4 - 6.7 * s;
      you.at(x, sy(x), 0, -90).walk(t, 2.6, 1.3, { lean: 14 }).face('focus', t);
    } else if (t >= 21.8 && t < 22.3) {
      const x = lerp(-2.6, -.8, up(t, 21.8, 22.3));
      you.at(x, 0, 0, 90).walk(t, 2.6, 1.3, { lean: 14 }).face('happy', t);
    } else if (t >= 22.3) {
      const ry = kf(t, [[22.3, 90], [22.6, 0]]);
      const head = kf(t, [[24.2, [0, 0, 0]], [24.8, [-28, 0, 0]]]);
      you.at(-.8, 0, 0, ry).pose({ aR: [80, 10, 12], aL: [6, 9, 12], head }).face(t < 22.45 ? 'happy' : 'shock', t);
    }

    // soldiers: salute, then tip over backwards one after another, then stand far behind
    sold.forEach((s, k) => {
      if (t < 19.2) {
        const fall = kf(t, [[16.4 + .45 * k, 0], [16.85 + .45 * k, -90]]);
        s.at([-1.275, .425, 1.275][k], -fall / 90 * .18, 0, 0);
        s.root.rotation.x = fall * D;
        s.pose(t < 16.4 ? { aR: [160, 12, 135] } : {}).face('proud', t);
      } else {
        s.at(2.4 + .8 * k, 0, .3, 0);
        s.root.rotation.x = 0;
        s.idle(t).face('calm', t);
      }
    });

    // the giant backpack: falls onto you, then you hold it out in one hand
    bp.visible = t >= 14.5;
    if (t >= 14.5) {
      let p3;
      if (t < 16.2) {
        const p = up(t, 14.5, 16.2);
        p3 = [-.425, 2.4 + 4.1 * (1 - p * p), 0];
      } else if (t < 17.8) {
        p3 = [-.425, 2.4, 0];
      } else {
        const hand = you.aR.hand.getWorldPosition(new Vector3());
        const target = [hand.x, hand.y - .02, hand.z + .02];
        p3 = lerp3([-.425, 2.4, 0], target, ease(up(t, 17.8, 18.6)));
      }
      bp.position.set(...p3);
    }

    // grandpa's rock: from his hand into the kid's basket
    if (on(t, 11.3, 12.7)) {
      const hw = gp.aR.hand.getWorldPosition(new Vector3());
      const bw = kidBasket.getWorldPosition(new Vector3());
      const sc = kidBasket.scale.x * kid.root.scale.x;
      const target = [bw.x, bw.y + .75 * sc, bw.z];
      const p3 = t < 11.9 ? [hw.x, hw.y, hw.z] : lerp3([hw.x, hw.y, hw.z], target, ease(up(t, 11.9, 12.3)));
      rockG.position.set(...p3);
    }

    // ---- camera ----
    if (t < 5.5) {
      // handled above for the kid's climb
    } else if (t < 7.7) {
      // front view of the kid at the top
    } else if (t < 11.3) {
      // low camera up the long stairs
    } else if (t < 12.7) {
      // behind the kid, grandpa in front
    } else if (t < 17.8) {
      cam(S, [0, 1.3, 8.2], [0, 1.05, 0]);
    } else if (t < 19.2) {
      cam(S, [-.425, 1.5, 4.0], [-.425, 1.3, 0]);
    } else if (t < 21.8) {
      const s = up(t, 19.2, 21.8), x = .4 - 6.7 * s, y = sy(x);
      cam(S, [x + .6, y + 1.5, 5.0], [x, y + 1.1, 0]);
    } else if (t < 23.3) {
      cam(S, [0, 1.5, 6.2], [-.1, 1.25, 0]);
    } else if (t < 24.4) {
      cam(S, [.1, 1.6, 5.0], [0, 1.35, 0]);
    } else {
      const p = ease(up(t, 24.4, 26.9));
      cam(S, lerp3([.1, 1.6, 5.0], [.6, 2.8, 11.5], p), lerp3([0, 1.35, 0], [.6, 1.8, -.5], p));
    }
  },
};
