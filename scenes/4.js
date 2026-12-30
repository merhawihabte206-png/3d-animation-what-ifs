import * as K from '../kit.js';
const { kf, osc, clamp } = K;
const dur = 29.4;

// ---- melody (Ode to Joy opening, Hz) and timing helpers: all pure functions of t ----
const TUNE = [329.6, 329.6, 349.2, 392, 392, 349.2, 329.6, 293.7, 261.6, 261.6, 293.7, 329.6, 329.6, 293.7, 293.7];
const TUNE2 = [329.6, 329.6, 349.2, 392, 392, 349.2, 329.6, 293.7];
const HL = [1.0, 2.4, 3.8, 5.2, 6.3, 7.0];   // left-hand taps on the table top
const HR = [1.7, 3.1, 4.5, 6.6];             // right-hand taps on the table top
const since = (t, arr) => { let s = 99; for (const h of arr) if (t >= h && t - h < s) s = t - h; return s; };
// after a tap the hand is on the table (elbow 0 with arm straight at 60), then it lifts back slowly
const tapElbow = s => 50 * clamp(s / .9);
const note = (t, t0, n) => { const x = (t - t0) / .27; const k = Math.floor(x); return k >= 0 && k < n ? { k, f: x - k } : null; };
// one hand snaps down onto the keys at each note; the other hovers
function play(t, t0, freqs) {
  const nn = note(t, t0, freqs.length); if (!nn) return null;
  const pr = nn.f < .3 ? 1 - nn.f / .3 : 0, act = [75, 6, 26 - 24 * pr], rest = [75, 6, 18];
  const L = nn.k % 2 === 0;
  return { aL: L ? act : rest, aR: L ? rest : act };
}
// arms only (no body): a sleeve and a hand, used for the second pair of hands
function armRig(sleeve, skin) {
  const sh = K.group(); const up = K.pill(.07, .14, sleeve, { pos: [0, -.14, 0] });
  const el = K.group(); el.position.y = -.28; el.add(K.pill(.065, .14, sleeve, { pos: [0, -.14, 0] }), K.ball(.085, skin, { pos: [0, -.32, 0] }));
  sh.add(up, el); return { sh, el };
}
const setArm = (a, s, fwd, out, elbow) => { a.sh.rotation.set(-fwd * K.THREE.MathUtils.DEG2RAD, 0, s * out * K.THREE.MathUtils.DEG2RAD); a.el.rotation.x = -elbow * K.THREE.MathUtils.DEG2RAD; };

const SHOTS = [
  { t: 0, pos: [-.1, 1.7, 4.3], pos2: [0, 1.6, 4.0], look: [-.1, 1.1, -.3], fov: 36 },
  { t: 2.4, pos: [-.45, 1.45, 1.5], pos2: [-.45, 1.4, 1.3], look: [-.45, .85, -.25], fov: 34 },
  { t: 5.2, pos: [-.45, 1.6, 2.5], pos2: [-.45, 1.5, 2.3], look: [-.45, 1.0, -.5], fov: 30 },
  { t: 7.3, pos: [-.1, 1.55, 4.0], pos2: [-.05, 1.6, 3.8], look: [.05, 1.15, -.5], fov: 36 },
  { t: 8.5, pos: [.15, 1.5, 3.9], pos2: [.2, 1.45, 3.6], look: [.2, 1.1, -.5], fov: 36 },
  { t: 10.3, pos: [.1, 4.6, .05], pos2: [.1, 4.6, .05], look: [.1, .78, 0], fov: 38 },
  { t: 12.4, pos: [-.9, 1.5, 5.2], pos2: [-.9, 1.5, 4.9], look: [-.5, 1.25, -1.3], fov: 38 },
  { t: 14.4, pos: [1.6, 1.5, 2.4], pos2: [1.5, 1.5, 2.2], look: [-.5, 1.2, -1.6] },
  { t: 16.2, pos: [-.95, 1.55, 1.9], pos2: [-.95, 1.55, 1.8], look: [-.95, 1.4, -1.4], fov: 34 },
  { t: 17.6, pos: [2.4, 1.7, -1.4], pos2: [2.3, 1.7, -1.5], look: [-.2, 1.3, -1.9], fov: 36 },
  { t: 18.9, pos: [2.6, 1.5, -1.9], pos2: [2.5, 1.5, -2.0], look: [0, 1.32, -2.2], fov: 36 },
  { t: 21.0, pos: [3.2, 1.9, 1.6], pos2: [3.0, 1.9, 1.9], look: [-.8, 1.0, -1.8], fov: 40 },
  { t: 23.6, pos: [2.0, 1.1, -.5], pos2: [1.9, 1.1, -.6], look: [.1, .85, -2.4], fov: 40 },
  { t: 27.9, pos: [.35, 1.5, 1.7], pos2: [.35, 1.6, 3.0], look: [.35, 1.35, -1.85], fov: 40 },
];

const KX = [.05, .25, .45, .65];                  // piano-key tape positions on the table
const KC = [0xffffff, 0x1b1238, 0xffffff, 0x1b1238];
const KT = [10.6, 9.4, 8.9, 10.9];                // time each strip is placed (index 0..3)
const SFX = [[1.0, 'tap'], [1.7, 'tap'], [2.4, 'tap'], [3.1, 'tap'], [3.8, 'tap'], [4.5, 'tap'], [5.2, 'tap'], [6.3, 'tap'], [6.6, 'tap'], [7.0, 'tap'],
  [8.9, 'pop'], [9.4, 'pop'], [10.6, 'pop'], [10.9, 'pop'],
  [12.8, 'step'], [13.4, 'step'], [14.0, 'step'], [20.8, 'cheer'], [28.0, 'ding']];
const PIANO = [
  ...TUNE.map((h, i) => [18.9 + i * .27, 'piano', h]),
  ...TUNE2.map((h, i) => [25.8 + i * .27, 'piano', h]),
  [25.8, 'piano', 130.8], [26.34, 'piano', 196], [26.88, 'piano', 130.8], [27.42, 'piano', 196], [27.96, 'piano', 130.8],
];
// crowd spots on the LEFT of the kid (they come in from the left, so nobody crosses the camera)
const GS = [[-1.1, -.9], [-1.9, -1.5], [-2.6, -.7], [-1.5, -2.5]];

export default {
  dur, sfx: [...SFX, ...PIANO],
  build(S) {
    S.mood('warm');
    // set 1: kitchen, a real table with legs; a narrow box lifts the kid behind the back legs
    const A = K.group(K.kitchen(), K.table(1.5, .8, .75, '#b9713a'), K.box(.34, .21, .3, '#b9713a', { pos: [-.45, .105, -.55] }));
    // set 2: train station with red piano and the wall clock
    const clock = K.at(K.wallClock(), -2.6, 2.4, -3.42);
    const B = K.group(K.room('#b8d4e8', '#8d99ae', { w: 9, d: 7 }), K.at(K.sign('TRAIN STATION', 2.2, .5), -1.5, 2.8, -3.42), clock, K.at(K.piano(), 0, 0, -2.6), K.at(K.chair('#e0a458'), 0, 0, -1.85), K.at(K.chair('#e0a458'), .7, 0, -1.85));
    this.setA = A; this.setB = B; this.clock = clock;
    S.add(A, B);
    // tape strips (kitchen set): drawn once, shown from their placement time
    this.keys = KX.map((x, i) => { const s = K.box(.16, .014, .6, KC[i], { pos: [x, .79, -.02], r: .006, line: .006 }); A.add(s); return s; });
    this.kid = S.add(K.person('kid'));
    this.mom = S.add(K.person('mom'));
    this.you = S.add(K.person('you'));
    this.momS = S.add(K.person('mom'));
    this.tow = K.townsfolk(4).map(p => S.add(p));
    this.arrow1 = S.add(K.redArrow());
    this.arrow2 = S.add(K.redArrow());
    // second pair of hands (arms only, red sleeves) for 23.6-27.9
    this.mL = armRig('#e0245e', '#ffb3a7'); this.mR = armRig('#e0245e', '#ffb3a7');
    this.mA = S.add(K.group(this.mL.sh, this.mR.sh));
  },
  tick(t, S) {
    const { kid, mom, you, momS, tow, arrow1, arrow2, mL, mR, mA } = this;
    const st = t >= 12.4;
    this.setA.visible = !st; this.setB.visible = st;
    S.mood(st ? 'day' : 'warm');
    this.clock.userData.set(t * .05);

    // ---- kitchen: kid taps the table top with both hands; mom puts tape down ----
    const showKid = t < 10.3;
    kid.root.visible = showKid; mom.root.visible = showKid;
    kid.at(-.45, .21, -.55, 0).idle(t, {
      head: [0, kf(t, [[7.3, 0], [7.9, 35], [8.6, 35], [9.0, 0]]), 0],
      aL: [60, 5, tapElbow(since(t, HL))],
      aR: [60, 5, tapElbow(since(t, HR))],
    }).face(t >= 7.3 && t < 8.6 ? 'grin' : 'sly', t);
    arrow1.userData.follow(t, kid, 5.2);
    mom.at(.5, 0, -.6, 0).idle(t, {
      lean: kf(t, [[8.4, 0], [9.0, 20], [10.0, 20], [10.4, 0]]),
      aR: [kf(t, [[8.4, 40], [8.9, 62], [9.4, 66], [10, 40]]), -10, kf(t, [[8.4, 20], [9.0, 40], [10.0, 30]])],
      aL: [60, 8, 30],
    }).face(t < 8.4 ? 'happy' : t < 10.3 ? 'sly' : 'happy', t);
    // strips: each drops onto the table at its time (pops)
    this.keys.forEach((k, i) => {
      const t0 = KT[i]; k.visible = t >= t0;
      const p = clamp((t - t0) / .25);
      k.scale.set(1, Math.max(.01, p), 1); k.position.y = .79 + .35 * (1 - p);
    });

    // ---- station: grown-up you walks by, stops, looks at the piano, sits and plays ----
    you.root.visible = st;
    const sitting = t >= 18.2;
    if (st) {
      if (t < 14.4) {
        you.at(kf(t, [[12.4, -1.2], [14.4, -.7]]), 0, -1.4, 90).walk(t).face('calm', t);
      } else if (t < 16.2) {
        you.at(-.7, 0, -1.4, kf(t, [[14.4, 90], [15.8, 90], [16.2, 0]])).idle(t, { head: [0, kf(t, [[14.4, 0], [15.1, -30], [15.8, -30], [16.2, 0]]), 0] }).face('focus', t);
      } else if (t < 17.3) {
        // looking down at raised hands, facing the camera
        you.at(-.7, 0, -1.4, 0).idle(t, { head: [-22, 0, 0], aL: [90, 8, 60], aR: [90, -8, 60] }).face('sad', t);
      } else if (!sitting) {
        const x = kf(t, [[17.3, -.7], [18.2, 0]]), z = kf(t, [[17.3, -1.4], [18.2, -1.85]]), ry = kf(t, [[17.3, 0], [17.8, 90], [18.2, 180]]);
        you.at(x, 0, z, ry).walk(t).face('calm', t);
      } else {
        const playing = t >= 18.9 && t < 23.3;
        const a = playing ? play(t, 18.9, TUNE) : null;
        const b = t >= 25.8 && t < 27.9 ? play(t, 25.8, TUNE2) : null;
        const arms = { ...(a || b || { aL: [40, 8, 30], aR: [40, 8, 30] }), head: [0, playing ? -75 : 0, 0] };
        let yr = 180, hy = arms.head[1];
        if (t >= 28) { // kid looks at mom first, then turns to the camera
          hy = kf(t, [[28, 0], [28.4, -80], [28.8, -80], [29.2, 0]]);
          yr = kf(t, [[28, 180], [28.9, 0]]);
          arms.head = [0, hy, 0];
        }
        you.at(0, -.12, -1.85, yr).sit(arms);
        let f = 'happy';
        if (playing) f = t < 19.9 ? 'shock' : 'grin';
        if (t >= 28) f = t < 28.9 ? 'shock' : 'grin';
        you.face(f, t);
      }
      arrow2.visible = t < 15; if (t < 15) arrow2.userData.follow(t, you, 14.9);
    } else { arrow2.visible = false; }

    // second pair of hands: sleeves come in from the right and play; no body, no hair
    mA.visible = t >= 23.6 && t < 27.9;
    if (mA.visible) {
      const sx = t < 24.8 ? kf(t, [[23.6, 1.1], [24.8, .7]]) : .7;
      mL.sh.position.set(sx + .17, .97, -1.85); mR.sh.position.set(sx - .17, .97, -1.85);
      const b = t >= 25.8 ? play(t, 25.8, TUNE2) : null;
      const pa = b || { aL: [70, 8, 22], aR: [70, -8, 22] };
      setArm(mL, 1, pa.aL[0], pa.aL[1], pa.aL[2]); setArm(mR, -1, pa.aR[0], pa.aR[1], pa.aR[2]);
    }
    // the second player sits in full only from 27.9 on, turns to camera
    momS.root.visible = t >= 27.9;
    if (t >= 27.9) {
      const yr = kf(t, [[27.9, 180], [28.9, 0]]);
      momS.at(.7, -.12, -1.85, yr).sit({ aL: [70, 8, 22], aR: [70, -8, 22], head: [0, 0, 0] });
      momS.face(t < 28.9 ? 'happy' : 'grin', t);
    }

    // passers-by stay out of sight until 19.2, then walk in from the left and gather around the kid
    tow.forEach((P, i) => {
      if (t < 12.4 || t < 19.2) { P.root.visible = false; return; }
      P.root.visible = true;
      const [gx, gz] = GS[i], ry = Math.atan2(0 - gx, -1.85 - gz) * 180 / Math.PI;
      if (t < 20.8) {
        const x = kf(t, [[19.2, -4.6 - .5 * i], [20.8, gx]]), z = kf(t, [[19.2, -.6 + .2 * i], [20.8, gz]]);
        P.at(x, 0, z, 90).walk(t, 1.8).face('calm', t);
      } else {
        P.at(gx, Math.abs(osc(t, 1.6, .035, i * .2)), gz, ry).idle(t).face(t < 22 ? 'happy' : 'grin', t);
      }
    });

    // ---- camera ----
    K.shoot(S, t, SHOTS, dur);
  },
};
