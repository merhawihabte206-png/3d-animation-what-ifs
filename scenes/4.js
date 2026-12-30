import * as K from '../kit.js';
const { kf, osc, clamp } = K;
const dur = 29.4;

// ---- melody (Ode to Joy opening, Hz) and timing helpers: all pure functions of t ----
const TUNE = [329.6, 329.6, 349.2, 392, 392, 349.2, 329.6, 293.7, 261.6, 261.6, 293.7, 329.6, 329.6, 293.7, 293.7];
const TUNE2 = [329.6, 329.6, 349.2, 392, 392, 349.2, 329.6, 293.7];
const HL = [1.0, 2.4, 3.8, 5.2, 6.3, 7.0];   // left-hand taps on the table
const HR = [1.7, 3.1, 4.5, 6.6];             // right-hand taps on the table
const since = (t, arr) => { let s = 99; for (const h of arr) if (t >= h && t - h < s) s = t - h; return s; };
const rise = s => clamp(s / .45);
const note = (t, t0, n) => { const x = (t - t0) / .27; const k = Math.floor(x); return k >= 0 && k < n ? { k, f: x - k } : null; };
const press = x => Math.max(0, 1 - x.f / .25);
// arms for one hand striking keys on each note (even notes left, odd right)
function play(t, t0, freqs, base = 70) {
  const nn = note(t, t0, freqs.length); if (!nn) return null;
  const pr = press(nn), L = nn.k % 2 === 0;
  return { aL: L ? [base - 8 * pr, 6, 34 + 22 * pr] : [base, 6, 34], aR: !L ? [base - 8 * pr, 6, 34 + 22 * pr] : [base, 6, 34] };
}

const SHOTS = [
  { t: 0, pos: [0, 1.75, 5.6], pos2: [0, 1.6, 5.0], look: [0, 1.1, -.2] },
  { t: 5.2, pos: [-.45, 1.55, 2.9], pos2: [-.45, 1.5, 2.6], look: [-.45, 1.15, -.6], fov: 30 },
  { t: 7.3, pos: [-.2, 1.55, 4.3], pos2: [-.15, 1.6, 4.1], look: [-.2, 1.15, -.5], fov: 34 },
  { t: 8.5, pos: [.1, 1.55, 3.9], pos2: [.2, 1.45, 3.5], look: [.15, 1.2, -.6], fov: 34 },
  { t: 10.3, pos: [0, 4.6, .05], pos2: [0, 4.6, .05], look: [0, .78, 0], fov: 38 },
  { t: 12.4, pos: [-1, 1.5, 5.2], pos2: [-1, 1.5, 4.8], look: [-1, 1.2, -1] },
  { t: 14.4, pos: [1.8, 1.5, 2.4], pos2: [1.6, 1.5, 2.2], look: [-.7, 1.2, -1.6] },
  { t: 16.2, pos: [-1.3, 1.5, .6], pos2: [-1.3, 1.5, .5], look: [-1.3, 1.3, -1.4], fov: 30 },
  { t: 17.6, pos: [2.2, 1.4, .6], pos2: [2.2, 1.4, .2], look: [-.2, 1.15, -1.85], fov: 34 },
  { t: 18.9, pos: [2.6, 1.5, -1.3], pos2: [2.5, 1.5, -1.5], look: [0, 1.25, -1.85], fov: 34 },
  { t: 21.0, pos: [3.2, 1.9, 1.6], pos2: [3.2, 1.9, 1.8], look: [-.4, 1.0, -1.8], fov: 38 },
  { t: 23.6, pos: [.6, 1.9, 1.4], pos2: [.4, 1.9, 1.5], look: [.3, 1.0, -2.1], fov: 40 },
  { t: 25.8, pos: [-.4, 1.8, 1.4], pos2: [-.6, 1.8, 1.5], look: [.4, 1.0, -2.2], fov: 40 },
  { t: 28.0, pos: [.2, 1.5, 1.6], pos2: [.2, 1.6, 2.7], look: [.2, 1.35, -1.85], fov: 38 },
];

const SFX = [[1.0, 'tap'], [1.7, 'tap'], [2.4, 'tap'], [3.1, 'tap'], [3.8, 'tap'], [4.5, 'tap'], [5.2, 'tap'], [6.3, 'tap'], [6.6, 'tap'], [7.0, 'tap'],
  [10.6, 'pop'], [10.9, 'pop'], [11.3, 'pop'], [11.5, 'pop'],
  [12.8, 'step'], [13.4, 'step'], [14.0, 'step'], [20.8, 'cheer'], [28.0, 'ding']];
const PIANO = [
  ...TUNE.map((h, i) => [18.9 + i * .27, 'piano', h]),
  ...TUNE2.map((h, i) => [25.8 + i * .27, 'piano', h]),
  [25.8, 'piano', 130.8], [26.34, 'piano', 196], [26.88, 'piano', 130.8], [27.42, 'piano', 196], [27.96, 'piano', 130.8],
];

const G = [[-3.1, -.2], [-2.6, -2.4], [2.4, -2.4], [2.9, -.5]]; // crowd spots around the piano

export default {
  dur, sfx: [...SFX, ...PIANO],
  build(S) {
    S.mood('warm');
    // set 1: kitchen with table and tablecloth; a hidden box lifts the kid behind the table
    const A = K.group(K.kitchen(), K.table(1.5, .8, .75, '#b9713a'), K.box(1.56, .72, .84, '#f4f1ea', { pos: [0, .36, 0] }), K.box(.5, .21, .4, '#b9713a', { pos: [-.45, .105, -.6] }));
    // set 2: train station with red piano and the wall clock
    const clock = K.at(K.wallClock(), -2.6, 2.4, -3.42);
    const B = K.group(K.room('#b8d4e8', '#8d99ae', { w: 9, d: 7 }), K.at(K.sign('TRAIN STATION', 2.2, .5), -1.5, 2.8, -3.42), clock, K.at(K.piano(), 0, 0, -2.6), K.at(K.chair('#e0a458'), 0, 0, -1.85), K.at(K.chair('#e0a458'), .8, 0, -1.85));
    this.setA = A; this.setB = B; this.clock = clock;
    S.add(A, B);
    this.kid = S.add(K.person('kid'));
    this.mom = S.add(K.person('mom'));
    this.you = S.add(K.person('you'));
    this.momS = S.add(K.person('mom'));
    this.tow = K.townsfolk(4).map(p => S.add(p));
    this.arrow1 = S.add(K.redArrow());
    this.arrow2 = S.add(K.redArrow());
  },
  tick(t, S) {
    const { kid, mom, you, momS, tow, arrow1, arrow2 } = this;
    const st = t >= 12.4;
    this.setA.visible = !st; this.setB.visible = st;
    S.mood(st ? 'day' : 'warm');
    this.clock.userData.set(t * .05);

    // ---- kitchen: kid taps the table, mom puts tape down ----
    const showKid = t < 10.3;
    kid.root.visible = showKid; mom.root.visible = showKid;
    kid.at(-.45, .21, -.6, 0).idle(t, {
      head: [0, kf(t, [[7.3, 0], [7.9, 35], [8.6, 35], [9.0, 0]]), 0],
      aL: [60, 5, 22 + 26 * rise(since(t, HL))],
      aR: [60, 5, 22 + 26 * rise(since(t, HR))],
    }).face(t >= 7.3 && t < 8.6 ? 'grin' : 'sly', t);
    arrow1.userData.follow(t, kid, 5.2);
    mom.at(.5, 0, -.6, 0).idle(t, {
      lean: kf(t, [[8.4, 0], [9.0, 20], [10.0, 20], [10.4, 0]]),
      aR: [kf(t, [[8.4, 30], [9.1, 72], [9.9, 80]]), 10, kf(t, [[8.4, 20], [9.1, 50], [10, 40]])],
      aL: [60, 8, 30],
    }).face(t < 8.4 ? 'happy' : t < 10.3 ? 'focus' : 'proud', t);
    // tape strips appear on the words: white 10.6, black 10.9, white 11.3, black 11.5 (the 'pop' sounds)
    if (!this.keys) { this.keys = [[-.36, 0xffffff, 10.6], [-.12, 0x1b1238, 10.9], [.12, 0xffffff, 11.3], [.36, 0x1b1238, 11.5]].map(([x, c]) => { const s = K.box(.2, .014, .6, c, { pos: [x, .79, -.02], r: .006, line: .006 }); this.setA.add(s); return s; }); }
    this.keys.forEach((k, i) => { const t0 = [10.6, 10.9, 11.3, 11.5][i]; k.visible = t >= t0; const p = clamp((t - t0) / .18); k.scale.set(1, Math.max(.01, p), 1); k.position.y = .79 + .03 * (1 - p); });

    // ---- station: grown-up you walks by, sits, plays ----
    you.root.visible = st;
    const sitting = t >= 18.2;
    const playing = t >= 18.9 && t < 23.3;
    if (st) {
      if (t < 14.4) {
        const x = kf(t, [[12.4, -3.2], [14.4, -1.3]]);
        you.at(x, 0, -1.4, 90).walk(t).face('calm', t);
      } else if (t < 17.3) {
        you.at(-1.3, 0, -1.4, kf(t, [[14.4, 90], [16.0, 90], [16.4, 0]])).idle(t, { head: [0, kf(t, [[14.4, 0], [15.1, -30], [16.0, -30], [16.4, 0]]), 0] }).face(t < 16.2 ? 'focus' : 'sad', t);
      } else if (!sitting) {
        const x = kf(t, [[17.3, -1.3], [18.2, 0]]), z = kf(t, [[17.3, -1.4], [18.2, -1.85]]), ry = kf(t, [[17.3, 0], [17.8, 90], [18.2, 180]]);
        you.at(x, 0, z, ry).walk(t).face('calm', t);
      } else {
                const a = t < 23.3 && t >= 18.9 ? play(t, 18.9, TUNE, 72) : null;
        const b = t >= 25.8 && t < 28 ? play(t, 25.8, TUNE2, 72) : null;
        const arms = { ...(a || b || { aL: [40, 8, 30], aR: [40, 8, 30] }), head: [0, playing ? -70 : 0, 0] };
        const yr = t < 28 ? 180 : kf(t, [[28, 180], [28.6, 0]]);
        you.at(0, -.12, -1.85, yr).sit(arms);
        let f = 'happy';
        if (t >= 18.9 && t < 23.3) f = t < 19.9 ? 'shock' : 'grin';
        if (t >= 28) f = t < 28.9 ? 'shock' : 'grin';
        you.face(f, t);
      }
      arrow2.visible = t < 15; if (t < 15) arrow2.userData.follow(t, you, 14.9);
    } else { arrow2.visible = false; }

    // mom (grown) walks in from the side, sits next to you, plays the other half
    momS.root.visible = t >= 23.6;
    if (t >= 23.6) {
      if (t < 24.8) {
        const x = kf(t, [[23.6, 2.8], [24.8, .8]]), z = kf(t, [[23.6, -.6], [24.8, -1.85]]), ry = kf(t, [[23.6, -100], [24.8, -180]]);
        momS.at(x, 0, z, ry).walk(t);
      } else {
        const yr = t < 28 ? 180 : kf(t, [[28, 180], [28.6, 0]]);
        const b = t >= 25.8 && t < 28 ? play(t, 25.8, TUNE2, 72) : null;
        momS.at(.8, -.12, -1.85, yr).sit(b || { aL: [40, 8, 30], aR: [40, 8, 30] });
      }
      momS.face(t < 28 ? 'happy' : 'grin', t);
    }

    // passers-by cross the station, then stop and gather around the piano, happy
    tow.forEach((P, i) => {
      if (t < 12.4) { P.root.visible = false; return; }
      P.root.visible = true;
      if (t < 15.8) {
        P.at(kf(t, [[12.4, -4.2 - 1.3 * i], [15.8, 4.2 + .2 * i]]), 0, -.9 + .12 * i, 90).walk(t, 1.6 + .1 * i).face('calm', t);
      } else if (t < 19.2) {
        P.root.visible = false;
      } else if (t < 20.8) {
        const x = kf(t, [[19.2, 4.2 + .2 * i], [20.8, G[i][0]]]), z = kf(t, [[19.2, -.9 + .12 * i], [20.8, G[i][1]]]);
        P.at(x, 0, z, -90).walk(t, 1.8).face('calm', t);
      } else {
        const ry = kf(t, [[20.8, -90], [21.2, 0]]);
        P.at(G[i][0], Math.abs(osc(t, 1.6, .035, i * .2)), G[i][1], ry).idle(t).face(t < 22 ? 'happy' : 'grin', t);
      }
    });

    // ---- camera ----
    K.shoot(S, t, SHOTS, dur);
  },
};
