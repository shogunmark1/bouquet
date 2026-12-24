/* bouquet_core.js — dependency-free JS port of the ASCII tulip bouquet renderer.
   Geometry and shading mirror tulip_bouquet.py; animation mirrors
   tulip_bouquet_animated.py. Exposes window.TulipCore.create(opts). */
(function (global) {
  'use strict';

  const TAU = Math.PI * 2;
  const KNOT = [0.0, -2.30, 0.0];
  const KEY_LIGHT = norm3([-0.62, 0.55, 0.56]);

  const TULIPS = [
    [0.05, -1.05], [-1.00, -0.85], [0.98, -0.72], [-1.60, -0.15], [1.55, -0.15],
    [-0.52, -0.20], [0.55, -0.15], [-1.12, 0.62], [1.08, 0.66], [0.08, 0.62],
    [-0.45, 1.25], [0.62, 1.30],
  ];
  const TULIP_HEIGHT = 1.24, TULIP_WIDTH = 1.16, DEW_PER_PETAL = 3;
  const LEAF_COUNT = 20, SPRAY_COUNT = 40, BLOSSOMS_PER_SPRAY = 11;
  const SEED = 7;
  const TURN_ANGLE = -22.77, SWAY = 0.05, LEAN = 4.570, BREATH = 0.22;
  const CAMERA_TILT = 20.0, CAMERA_DISTANCE = 17.0, VIEW_WIDTH = 5.7, CENTER_HEIGHT = -0.55;
  const SUN_SHADOW = 0.30, SUN_SHIFT = -0.891, RAY_LIGHT = 0.30;
  const PETAL_COUNT = 30, PETAL_SIZE = [0.17, 0.30];
  const CHAR_SIZE = 9, LINE_HEIGHT = 0.95, CELL_FILL = 0.56, BRIGHTNESS = 1.55;
  const OUTLINE = 0.52, OCCLUSION = 0.62, TRANSLUCENCY = 0.42;

  const PETAL_PINK = [246, 112, 146], PETAL_DEEP = [206, 30, 86], PETAL_PALE = [255, 230, 226];
  const PETAL_BASE = [244, 226, 170], STEM_COLOR = [112, 150, 70];
  const LEAF_LIGHT = [116, 160, 66], LEAF_DARK = [22, 56, 26], TWIG_COLOR = [116, 136, 60];
  const BLOSSOM_COLORS = [[255, 246, 224], [255, 246, 224], [236, 150, 168], [188, 196, 134]];
  const PAPER_LIGHT = [250, 228, 196], PAPER_DARK = [150, 108, 76];
  const RIBBON_LIGHT = [255, 176, 180], RIBBON_DARK = [176, 78, 92];
  const SUN_COLOR = [255, 232, 198], SHADE_COLOR = [228, 184, 170];
  const ANTHER_COLOR = [92, 62, 40], PISTIL_COLOR = [222, 218, 132];

  const EMPTY_M = 0, TULIP_M = 1, STEM_M = 2, LEAF_M = 3, BLOSSOM_M = 4;
  const PAPER_M = 5, RIBBON_M = 6, PETAL_M = 7;
  const TOKENS = [
    [' ', ' ', ' '], ['(;)', 'tulip()', 'tulip{}bloom()'], ['|;', 'stem|', 'stem()'],
    [';,', 'leaf;', 'leaf()'], ['*', '*o', '@*'], [':;', 'wrap=', 'paper[]='],
    ['=-', 'bow()', 'ribbon[]'], ['~', 'petal', 'petal'],
  ];
  const CHARS = Array.from(new Set(TOKENS.flat().join(''))).sort();
  const BLANK = CHARS.indexOf(' ');
  const FLAT_TOKENS = TOKENS.flat();
  const TOKEN_LEN = FLAT_TOKENS.map(t => t.length);
  const TOKEN_CHARS = FLAT_TOKENS.map(t => Array.from(t).map(c => CHARS.indexOf(c)));
  const AMBIENT = [0, 0.50, 0.42, 0.36, 0.66, 0.42, 0.50, 0.60];
  const SHINE = [0, 0.10, 0.08, 0.12, 0.05, 0.08, 0.40, 0.10];

  // ---- small math / grid helpers ------------------------------------------

  function norm3(v) {
    const l = Math.hypot(v[0], v[1], v[2]) || 1e-9;
    return [v[0] / l, v[1] / l, v[2] / l];
  }
  function cross3(a, b) {
    return [a[1] * b[2] - a[2] * b[1], a[2] * b[0] - a[0] * b[2], a[0] * b[1] - a[1] * b[0]];
  }
  function dot3(a, b) { return a[0] * b[0] + a[1] * b[1] + a[2] * b[2]; }
  function linspace(lo, hi, n, endpoint = true) {
    const a = new Float32Array(n);
    const step = endpoint ? (hi - lo) / (n - 1) : (hi - lo) / n;
    for (let i = 0; i < n; i++) a[i] = lo + i * step;
    return a;
  }
  function bin(a, b, f) {
    if (typeof a === 'number' && typeof b === 'number') return f(a, b);
    const an = typeof a === 'number' ? 0 : a.length, bn = typeof b === 'number' ? 0 : b.length;
    const n = an || bn, o = new Float32Array(n);
    for (let i = 0; i < n; i++) o[i] = f(an ? a[i] : a, bn ? b[i] : b);
    return o;
  }
  function un(a, f) {
    if (typeof a === 'number') return f(a);
    const o = new Float32Array(a.length);
    for (let i = 0; i < a.length; i++) o[i] = f(a[i]);
    return o;
  }
  const add = (a, b) => bin(a, b, (x, y) => x + y);
  const sub = (a, b) => bin(a, b, (x, y) => x - y);
  const mul = (a, b) => bin(a, b, (x, y) => x * y);
  const div = (a, b) => bin(a, b, (x, y) => x / y);
  function pow(a, b) {
    const frac = typeof b === 'number' && Math.abs(b - Math.round(b)) > 1e-9;
    if (frac) {
      // fractional exponents: clamp tiny negative float32 artifacts to 0
      return bin(a, b, (x, y) => x < 0 ? 0 : Math.pow(x, y));
    }
    return bin(a, b, Math.pow);
  }
  const sin = a => un(a, Math.sin);
  const cos = a => un(a, Math.cos);
  const exp = a => un(a, Math.exp);
  const abs = a => un(a, Math.abs);
  const clip = (a, lo, hi) => un(a, v => Math.max(lo, Math.min(hi, v)));
  function smoothstep(lo, hi, x) {
    const arr = v => typeof v !== 'number';
    if (!arr(lo) && !arr(hi) && !arr(x)) {
      const t = Math.max(0, Math.min(1, (x - lo) / (hi - lo)));
      return t * t * (3 - 2 * t);
    }
    const n = arr(x) ? x.length : arr(lo) ? lo.length : hi.length;
    const L = broadcast(lo, n), H = broadcast(hi, n), X = broadcast(x, n);
    const o = new Float32Array(n);
    for (let i = 0; i < n; i++) {
      const t = Math.max(0, Math.min(1, (X[i] - L[i]) / (H[i] - L[i])));
      o[i] = t * t * (3 - 2 * t);
    }
    return o;
  }
  function mix(a, b, t) { return add(a, mul(sub(b, a), t)); }
  function mixRgb(ca, cb, t) { return [mix(ca[0], cb[0], t), mix(ca[1], cb[1], t), mix(ca[2], cb[2], t)]; }
  function fill(n, v) { const a = new Float32Array(n); a.fill(v); return a; }
  function broadcast(v, n) { return typeof v === 'number' ? fill(n, v) : v; }

  function surfaceGrid(x, y, z) {
    const n = typeof x === 'number' ? (typeof y === 'number' ? z.length : y.length) : x.length;
    return { x: broadcast(x, n), y: broadcast(y, n), z: broadcast(z, n), n };
  }
  function asPts(v, n) {
    if (typeof v === 'number') return new Float32Array(n * 3);
    if (Array.isArray(v) && typeof v[0] === 'number') {
      const o = new Float32Array(n * 3);
      for (let i = 0; i < n; i++) { o[i * 3] = v[0]; o[i * 3 + 1] = v[1]; o[i * 3 + 2] = v[2]; }
      return o;
    }
    if (v && v.x) {
      const o = new Float32Array(n * 3);
      for (let i = 0; i < n; i++) { o[i * 3] = v.x[i]; o[i * 3 + 1] = v.y[i]; o[i * 3 + 2] = v.z[i]; }
      return o;
    }
    return v;
  }
  function ptsAt(arr, i) { return [arr[i * 3], arr[i * 3 + 1], arr[i * 3 + 2]]; }
  function sheetNormals(g, rows, cols) {
    const out = new Float32Array(g.n * 3);
    for (let i = 0; i < rows; i++) {
      const i0 = Math.max(0, i - 1), i1 = Math.min(rows - 1, i + 1);
      for (let j = 0; j < cols; j++) {
        const j0 = Math.max(0, j - 1), j1 = Math.min(cols - 1, j + 1);
        const a = i * cols + j, a0 = i0 * cols + j, a1 = i1 * cols + j;
        const b0 = i * cols + j0, b1 = i * cols + j1;
        const d0 = [(g.x[a1] - g.x[a0]) / (i1 - i0), (g.y[a1] - g.y[a0]) / (i1 - i0), (g.z[a1] - g.z[a0]) / (i1 - i0)];
        const d1 = [(g.x[b1] - g.x[b0]) / (j1 - j0), (g.y[b1] - g.y[b0]) / (j1 - j0), (g.z[b1] - g.z[b0]) / (j1 - j0)];
        const nn = norm3(cross3(d0, d1));
        out[a * 3] = nn[0]; out[a * 3 + 1] = nn[1]; out[a * 3 + 2] = nn[2];
      }
    }
    return out;
  }
  function bezier(p, n) {
    const out = new Float32Array(n * 3), t = linspace(0, 1, n);
    for (let i = 0; i < n; i++) {
      const u = t[i], v = 1 - u;
      const b0 = v * v * v, b1 = 3 * u * v * v, b2 = 3 * u * u * v, b3 = u * u * u;
      for (let k = 0; k < 3; k++) out[i * 3 + k] = b0 * p[0][k] + b1 * p[1][k] + b2 * p[2][k] + b3 * p[3][k];
    }
    return out;
  }
  function resample(path, n) {
    const len = path.length / 3, old = linspace(0, 1, len), nu = linspace(0, 1, n), out = new Float32Array(n * 3);
    for (let k = 0; k < 3; k++) {
      let j = 0;
      for (let i = 0; i < n; i++) {
        while (j < len - 2 && old[j + 1] < nu[i]) j++;
        const t = (nu[i] - old[j]) / (old[j + 1] - old[j] || 1);
        out[i * 3 + k] = path[j * 3 + k] + t * (path[(j + 1) * 3 + k] - path[j * 3 + k]);
      }
    }
    return out;
  }
  function pathLength(path) {
    let s = 0;
    for (let i = 3; i < path.length; i += 3) s += Math.hypot(path[i] - path[i - 3], path[i + 1] - path[i - 2], path[i + 2] - path[i - 1]);
    return s;
  }
  function tube(path, radius, spacing) {
    const n = Math.max(3, Math.floor(pathLength(path) / spacing));
    const center = resample(path, n);
    const prof = Array.isArray(radius) ? radius : [radius];
    const r = new Float32Array(n);
    for (let i = 0; i < n; i++) {
      const t = i / (n - 1) * (prof.length - 1), j = Math.min(prof.length - 2, Math.floor(t));
      r[i] = prof[j] + (t - j) * (prof[j + 1] - prof[j]);
    }
    const m = Math.max(6, Math.floor(TAU * Math.max(...r) / spacing));
    const tan = new Float32Array(n * 3), side = new Float32Array(n * 3), up = new Float32Array(n * 3);
    for (let i = 0; i < n; i++) {
      const i0 = Math.max(0, i - 1), i1 = Math.min(n - 1, i + 1);
      tan[i * 3] = center[i1 * 3] - center[i0 * 3];
      tan[i * 3 + 1] = center[i1 * 3 + 1] - center[i0 * 3 + 1];
      tan[i * 3 + 2] = center[i1 * 3 + 2] - center[i0 * 3 + 2];
      const t = norm3(ptsAt(tan, i));
      const s = norm3(cross3(t, [0.31, 0.22, 0.92]));
      const u = cross3(s, t);
      side.set(s, i * 3); up.set(u, i * 3);
    }
    const pos = new Float32Array(n * m * 3), nrm = new Float32Array(n * m * 3);
    for (let i = 0; i < n; i++) {
      const sv = ptsAt(side, i), uv = ptsAt(up, i), cv = ptsAt(center, i);
      for (let j = 0; j < m; j++) {
        const a = TAU * j / m, ca = Math.cos(a), sa = Math.sin(a);
        const nx = ca * sv[0] + sa * uv[0], ny = ca * sv[1] + sa * uv[1], nz = ca * sv[2] + sa * uv[2];
        const k = (i * m + j) * 3;
        nrm[k] = nx; nrm[k + 1] = ny; nrm[k + 2] = nz;
        pos[k] = cv[0] + nx * r[i]; pos[k + 1] = cv[1] + ny * r[i]; pos[k + 2] = cv[2] + nz * r[i];
      }
    }
    return { pos, nrm, n, m };
  }
  function flowerFrame(axis, spin) {
    const ref = Math.abs(axis[1]) > 0.9 ? [0, 0, 1] : [0, 1, 0];
    const side = norm3(cross3(ref, axis));
    const other = cross3(side, axis);
    const c = Math.cos(spin), s = Math.sin(spin);
    const row = (u, v) => [c * u[0] + s * v[0], c * u[1] + s * v[1], c * u[2] + s * v[2]];
    return [row(side, other), axis, row(other, side.map(v => -v))]; // rows: side', axis, other'
  }
  function domeHeight(x, z) { return 1.55 - 0.24 * x * x - 0.62 * z; }
  function matMulVec(m, v) {
    return [dot3(m[0], v), dot3(m[1], v), dot3(m[2], v)];
  }

  // Polynomial fit for the 5 fixed petal-profile knots (precomputed inverse).
  const KNOTS = [0.0, 0.14, 0.42, 0.75, 1.0];
  const VANDER_INV = (() => {
    const V = KNOTS.map(x => [Math.pow(x, 4), Math.pow(x, 3), Math.pow(x, 2), x, 1]);
    const A = V.map((row, i) => row.concat(Array.from({ length: 5 }, (_, j) => (i === j ? 1 : 0))));
    for (let c = 0; c < 5; c++) {
      let p = c;
      for (let r = c + 1; r < 5; r++) if (Math.abs(A[r][c]) > Math.abs(A[p][c])) p = r;
      [A[c], A[p]] = [A[p], A[c]];
      const d = A[c][c];
      for (let k = 0; k < 10; k++) A[c][k] /= d;
      for (let r = 0; r < 5; r++) if (r !== c) {
        const f = A[r][c];
        for (let k = 0; k < 10; k++) A[r][k] -= f * A[c][k];
      }
    }
    return A.map(row => row.slice(5));
  })();
  function polyProfile(profile, s) {
    const c = VANDER_INV.map(row => row.reduce((acc, v, k) => acc + v * profile[k], 0));
    return c[0] * s ** 4 + c[1] * s ** 3 + c[2] * s ** 2 + c[3] * s + c[4];
  }

  function makeRng(seed) {
    let a = seed >>> 0;
    const next = () => {
      a = (a + 0x6D2B79F5) | 0;
      let t = Math.imul(a ^ (a >>> 15), 1 | a);
      t = (t + Math.imul(t ^ (t >>> 7), 61 | t)) ^ t;
      return ((t ^ (t >>> 14)) >>> 0) / 4294967296;
    };
    return {
      next,
      uniform: (lo = 0, hi = 1) => lo + (hi - lo) * next(),
      normal: (mu = 0, sigma = 1) => {
        const u = Math.max(1e-9, next()), v = next();
        return mu + sigma * Math.sqrt(-2 * Math.log(u)) * Math.cos(TAU * v);
      },
      int: n => Math.floor(next() * n),
      random: next,
    };
  }

  // ---- Bouquet geometry ---------------------------------------------------

  class Bouquet {
    constructor(spacing, duration) {
      this.spacing = spacing;
      this.duration = duration;
      this.rng = makeRng(SEED);
      this.grain = makeRng(SEED + 2);
      this.parts = [];
      this.kinds = [];
      this.curItem = 0;
      this._paper();
      this._ribbon();
      for (const [x, z] of TULIPS) this._tulip([x, domeHeight(x, z), z]);
      for (let k = 0; k < LEAF_COUNT; k++) this._leaf(k);
      for (let k = 0; k < SPRAY_COUNT; k++) this._spray(k);

      const keys = ['offset', 'local', 'opening', 'nrm', 'nrmOpen', 'color', 'material', 'item'];
      for (const key of keys) {
        const size = this.parts.reduce((s, p) => s + p[key].length, 0);
        this[key] = key === 'material' ? new Uint8Array(size)
          : key === 'item' ? new Uint16Array(size) : new Float32Array(size);
        let at = 0;
        for (const p of this.parts) { this[key].set(p[key], at); at += p[key].length; }
      }
      this.parts = [];
      this.kind = Uint8Array.from(this.kinds);
      this.count = this.material.length;

      const rng = makeRng(SEED + 17);
      const open = new Float32Array(this.kind.length), lean = new Float32Array(this.kind.length * 3);
      for (let i = 0; i < this.kind.length; i++) {
        const angle = rng.uniform(0, TAU);
        open[i] = 1.0 - BREATH * (0.5 - 0.5 * Math.cos(LEAN + angle * 0.3));
        lean[i * 3] = SWAY * Math.sin(2 * LEAN + angle);
        lean[i * 3 + 2] = SWAY * Math.cos(LEAN + angle);
      }
      this.open = open;
      this.lean = lean;
      this.bend = new Float32Array(this.count);
      this.animBend = new Float32Array(this.count);
      for (let i = 0; i < this.count; i++) {
        const m = this.material[i];
        const organic = m === TULIP_M || m === STEM_M || m === LEAF_M || m === BLOSSOM_M;
        if (!organic) continue;
        this.bend[i] = Math.min(1.3, Math.max(0, this.offset[i * 3 + 1] / 4.0)) ** 2;
        const h = this.offset[i * 3 + 1] + this.local[i * 3 + 1];
        this.animBend[i] = Math.min(1.3, Math.max(0, h / 4.2)) ** 2;
      }
      const heads = [];
      for (let i = 0; i < this.kind.length; i++) if (this.kind[i] === TULIP_M) heads.push(i);
      this.openPhase = new Float32Array(this.kind.length);
      for (let i = 0; i < heads.length; i++) this.openPhase[heads[i]] = i * 0.55 + rng.uniform(-0.22, 0.22);
    }

    _item(kind) { this.curItem = this.kinds.length; this.kinds.push(kind); }

    _add(offset, local, nrm, color, material, opened = null, nrmOpen = null, keep = null) {
      const n = nrm.length / 3;
      const off = asPts(offset, n), loc = asPts(local, n);
      const opening = opened === null ? new Float32Array(n * 3)
        : sub(asPts(opened, n), loc);
      const nrmO = nrmOpen === null ? nrm : asPts(nrmOpen, n);
      const col = new Float32Array(n * 3);
      for (let k = 0; k < 3; k++) {
        const c = broadcast(color[k], n);
        for (let i = 0; i < n; i++) col[i * 3 + k] = c[i];
      }
      const mat = new Uint8Array(n).fill(material);
      const item = new Uint16Array(n).fill(this.curItem);
      if (keep === null) this.parts.push({ offset: off, local: loc, opening, nrm, nrmOpen: nrmO, color: col, material: mat, item });
      else {
        const idx = [];
        for (let i = 0; i < n; i++) if (keep[i]) idx.push(i);
        const m = idx.length, pick = Uint32Array.from(idx);
        const src = { offset: off, local: loc, opening, nrm, nrmOpen: nrmO, color: col };
        const p = {};
        for (const key of Object.keys(src)) {
          const out = new Float32Array(m * 3);
          for (let i = 0; i < m; i++) for (let k = 0; k < 3; k++) out[i * 3 + k] = src[key][pick[i] * 3 + k];
          p[key] = out;
        }
        p.material = new Uint8Array(m).fill(material);
        p.item = new Uint16Array(m).fill(this.curItem);
        this.parts.push(p);
      }
    }

    _paper() {
      this._item(PAPER_M);
      for (let layer = 0; layer < 2; layer++) {
        const corners = layer === 0 ? 5 : 7, turn = layer === 0 ? 0.5 : 0.1;
        const na = Math.floor(TAU * 2.6 / this.spacing), ns = Math.floor(5.8 / this.spacing);
        const a = linspace(-Math.PI, Math.PI, na, false), s = linspace(0, 1, ns);
        const n = ns * na;
        const A = new Float32Array(n), S = new Float32Array(n), SIDE = new Float32Array(n);
        const FOLD = new Float32Array(n), Q = new Float32Array(n), LIP = new Float32Array(n);
        const R = new Float32Array(n), Y = new Float32Array(n), TONE = new Float32Array(n);
        for (let i = 0; i < ns; i++) for (let j = 0; j < na; j++) {
          const k = i * na + j, aa = a[j], ss = s[i], side = Math.abs(aa) / Math.PI;
          const wedge = Math.abs(((((aa / TAU * corners + turn) % 1) + 1) % 1) * 2 - 1);
          const limit = 0.35 + 0.50 * smoothstep(0, 0.55, side) + 0.10 * smoothstep(0.5, 1, side);
          const q = ss * (limit + 0.12 * wedge * smoothstep(0.05, 0.3, side) - 0.05 * layer);
          const fold = Math.sin(aa * 9 + 1.4 * layer) + 0.5 * Math.sin(aa * 16 + 2.0);
          const lip = smoothstep(0.80, 1.0, ss) * (1 - smoothstep(0.35, 0.75, side));
          let r = 0.30 + 2.35 * q ** 0.80 + 0.10 * layer * smoothstep(0.1, 0.5, q) + 0.14 * lip;
          r += 0.055 * fold * smoothstep(0, 0.2, q) * (1 - 0.6 * q);
          A[k] = aa; S[k] = ss; SIDE[k] = side; FOLD[k] = fold; Q[k] = q; LIP[k] = lip;
          R[k] = r; Y[k] = 5.0 * q - 0.16 * lip * lip;
          TONE[k] = 0.66 + 0.16 * fold * (1 - 0.6 * q) + 0.10 * ss - 0.35 * Math.exp(-((q / 0.07) ** 2));
        }
        const grid = surfaceGrid(mul(R, sin(A)), Y, mul(R, cos(A)));
        let color = mixRgb(PAPER_DARK, PAPER_LIGHT, clip(TONE, 0, 1));
        color = mixRgb(color, [255, 244, 216], mul(0.8, smoothstep(0.975, 0.99, S)));
        const keep = new Uint8Array(n);
        for (let i = 0; i < n; i++) {
          const hidden = layer === 1 && SIDE[i] > 0.62 && S[i] < 0.80;
          keep[i] = hidden ? 0 : 1;
        }
        this._add(0, grid, sheetNormals(grid, ns, na), color, PAPER_M, null, null, keep);
      }
      const na = Math.floor(TAU * 1.4 / this.spacing), ns = Math.floor(2.5 / this.spacing);
      const a = linspace(0, TAU, na, false), s = linspace(0, 1, ns), n = ns * na;
      const A = new Float32Array(n), S = new Float32Array(n), FOLD = new Float32Array(n);
      const R = new Float32Array(n), Y = new Float32Array(n), TONE = new Float32Array(n), KEEP = new Uint8Array(n);
      for (let i = 0; i < ns; i++) for (let j = 0; j < na; j++) {
        const k = i * na + j, aa = a[j], ss = s[i];
        const fold = Math.sin(aa * 7) + 0.5 * Math.sin(aa * 12 + 1.0);
        A[k] = aa; S[k] = ss; FOLD[k] = fold;
        R[k] = (0.30 + 0.72 * Math.sin(Math.PI / 2 * ss ** 0.8)) * (1 + 0.10 * fold * (1 - 0.4 * ss));
        Y[k] = -1.75 * ss + 0.05 * fold * ss;
        TONE[k] = clip(0.55 + 0.26 * fold + 0.15 * ss, 0, 1);
        KEEP[k] = Math.cos(aa) > -0.55 ? 1 : 0;
      }
      const grid = surfaceGrid(mul(R, sin(A)), Y, mul(R, cos(A)));
      this._add(0, grid, sheetNormals(grid, ns, na), mixRgb(PAPER_DARK, PAPER_LIGHT, TONE), PAPER_M, null, null, KEEP);
    }

    _ribbon() {
      this._item(RIBBON_M);
      const na = Math.floor(TAU * 0.5 / this.spacing), nh = Math.max(6, Math.floor(0.30 / this.spacing));
      const a = linspace(0, TAU, na, false), h = linspace(-1, 1, nh), n = nh * na;
      const A = new Float32Array(n), H = new Float32Array(n);
      for (let i = 0; i < nh; i++) for (let j = 0; j < na; j++) { A[i * na + j] = a[j]; H[i * na + j] = h[i]; }
      const band = surfaceGrid(mul(0.40, sin(A)), mul(0.13, H), mul(0.40, cos(A)));
      const tone = add(0.6, mul(0.3, mul(cos(mul(7, H)), 1)));
      this._add(0, band, sheetNormals(band, nh, na), mixRgb(RIBBON_DARK, RIBBON_LIGHT, tone), RIBBON_M);

      const front = [0.0, 0.02, 0.46];
      for (const sign of [-1, 1]) {
        const loop = bezier([[0, 0, 0], [sign * 1.25, 0.95, 0.20], [sign * 1.75, -0.70, 0.34], [0, 0, 0.10]], 80);
        const tail = bezier([[0, 0, 0.05], [sign * 0.35, -0.50, 0.42], [sign * 0.50, -1.15, 0.75], [sign * 1.05, -2.05, 0.80]], 60);
        for (const [path, width] of [[loop, 0.14], [tail, 0.15]]) {
          const nn = Math.floor(pathLength(path) / this.spacing * 1.2);
          const t = linspace(0, 1, nn), center = resample(path, nn);
          const nv = Math.max(7, Math.floor(2 * width / this.spacing * 1.2));
          const v = linspace(-1, 1, nv), total = nn * nv;
          const T = new Float32Array(total), V = new Float32Array(total);
          const G = new Float32Array(total * 3);
          for (let i = 0; i < nn; i++) {
            const i0 = Math.max(0, i - 1), i1 = Math.min(nn - 1, i + 1);
            const tan = norm3([center[i1 * 3] - center[i0 * 3], center[i1 * 3 + 1] - center[i0 * 3 + 1], center[i1 * 3 + 2] - center[i0 * 3 + 2]]);
            const fl = norm3(cross3(tan, [0, 0, 1]));
            const ac = norm3([0.8 * fl[0], 0.8 * fl[1], 0.8 * fl[2] + 0.5]);
            const w = width * (0.35 + 0.65 * smoothstep(0, 0.2, t[i]));
            for (let j = 0; j < nv; j++) {
              const k = i * nv + j;
              T[k] = t[i]; V[k] = v[j];
              G[k * 3] = front[0] + center[i * 3] + ac[0] * w * v[j];
              G[k * 3 + 1] = front[1] + center[i * 3 + 1] + ac[1] * w * v[j];
              G[k * 3 + 2] = front[2] + center[i * 3 + 2] + ac[2] * w * v[j];
            }
          }
          const grid = { x: new Float32Array(total), y: new Float32Array(total), z: new Float32Array(total), n: total };
          for (let k = 0; k < total; k++) { grid.x[k] = G[k * 3]; grid.y[k] = G[k * 3 + 1]; grid.z[k] = G[k * 3 + 2]; }
          const tone = clip(add(add(0.55, mul(0.35, sin(add(mul(9, T), sign)))), mul(0.25, pow(abs(V), 4))), 0, 1);
          this._add(0, grid, sheetNormals(grid, nn, nv), mixRgb(RIBBON_DARK, RIBBON_LIGHT, tone), RIBBON_M);
        }
      }
      const ball = new Float32Array(900 * 3);
      for (let i = 0; i < 900; i++) {
        const v = norm3([this.grain.normal(), this.grain.normal(), this.grain.normal()]);
        ball[i * 3] = front[0] + v[0] * 0.15;
        ball[i * 3 + 1] = front[1] + 0.08 + v[1] * 0.14;
        ball[i * 3 + 2] = front[2] + v[2] * 0.10;
      }
      const ballN = new Float32Array(900 * 3);
      for (let i = 0; i < 900; i++) {
        ballN[i * 3] = ball[i * 3] - front[0];
        ballN[i * 3 + 1] = ball[i * 3 + 1] - front[1] - 0.08;
        ballN[i * 3 + 2] = ball[i * 3 + 2] - front[2];
      }
      this._add(0, ball, ballN, RIBBON_LIGHT, RIBBON_M);
    }

    _stem(end, radius, color, material) {
      const e = sub(end, KNOT);
      const path = bezier([[0, 0, 0], mul(e, [0.15, 0.35, 0.15]), mul(e, [0.75, 0.68, 0.75]), e], 40);
      const { pos, nrm } = tube(path, radius, this.spacing);
      this._add(pos, 0, nrm, color, material);
      return path;
    }

    _tulip(base) {
      this._item(TULIP_M);
      const rng = this.rng;
      const size = rng.uniform(0.88, 1.10), deep = rng.uniform(0.0, 0.55), loose = rng.uniform(0.35, 1.0);
      const path = this._stem(base, 0.055, STEM_COLOR, STEM_M);
      const tip = ptsAt(path, path.length / 3 - 1), prev = ptsAt(path, path.length / 3 - 6);
      const axis = norm3(add(add(norm3(sub(tip, prev)), [rng.uniform(-0.20, 0.20), rng.uniform(-0.20, 0.20), rng.uniform(-0.20, 0.20)]), [0, 0, 0.12]));
      const frame = flowerFrame(axis, rng.uniform(0, TAU));
      const closed = [0.04, 0.25, 0.35, 0.27, 0.08];
      const opened = closed.map((v, i) => v + loose * ([0.04, 0.29, 0.43, 0.41, 0.35][i] - v));
      const ns = Math.floor(1.25 * TULIP_HEIGHT / this.spacing), nu = Math.floor(1.15 / this.spacing);
      const s = linspace(0, 1, ns), u = linspace(-1, 1, nu);
      const n = ns * nu;
      const S = new Float32Array(n), U = new Float32Array(n);
      for (let i = 0; i < ns; i++) for (let j = 0; j < nu; j++) { S[i * nu + j] = s[i]; U[i * nu + j] = u[j]; }
      const outline = mul(pow(sin(mul(Math.PI, add(0.15, mul(0.62, S)))), 0.65), pow(sub(1, pow(S, 6)), 0.55));
      const dew = [];
      for (let petal = 0; petal < 6; petal++) {
        const outer = petal % 2 === 0;
        const turn = rng.uniform(-0.10, 0.10), tall = rng.uniform(0.93, 1.06);
        const lean = rng.uniform(-0.03, 0.05), wave = rng.uniform(0, TAU);
        const angle = add(TAU * petal / 6 + turn, mul(mul(62 * Math.PI / 180, outline), U));
        const grids = [];
        for (const [profile, flare] of [[closed, 0.0], [opened, loose]]) {
          const pAtS = un(S, x => polyProfile(profile, x));
          let r = mul(mul(pAtS, TULIP_WIDTH), add(add(outer ? 1.07 : 0.90, mul(0.060, U)), mul(-0.07, pow(U, 2))));
          r = add(r, mul(lean * flare, pow(S, 2)));
          r = add(r, mul(0.020, mul(exp(mul(-1, pow(div(U, 0.10), 2))), sin(mul(Math.PI, S)))));
          r = add(r, mul(0.010, mul(cos(mul(U, 11)), sin(mul(Math.PI, S)))));
          r = add(r, mul(add(mul(0.012, mul(sin(add(mul(5, U), wave)), abs(U))), mul(0.05 * flare, sub(1, pow(U, 2)))), pow(S, 5)));
          const height = sub(mul(TULIP_HEIGHT * tall * (outer ? 1.0 : 1.04), S), mul(0.035 * flare, pow(S, 6)));
          const gx = mul(r, cos(angle)), gz = mul(r, sin(angle));
          const o = new Float32Array(n * 3);
          for (let k = 0; k < n; k++) {
            const p = matMulVec(frame, [gx[k] * size, height[k] * size, gz[k] * size]);
            o[k * 3] = p[0]; o[k * 3 + 1] = p[1]; o[k * 3 + 2] = p[2];
          }
          grids.push(o);
        }
        const border = add(add(add(0.70, mul(0.07, sin(add(mul(17, S), wave)))), mul(0.05, sin(add(mul(31, S), mul(2 * wave, signFn(U)))))), mul(-0.30, smoothstep(0.55, 1.0, S)));
        const flame = smoothstep(add(border, 0.20), sub(border, 0.22), abs(U));
        let color = mixRgb(PETAL_PALE, PETAL_PINK, mul(flame, add(0.55, mul(0.45, smoothstep(1.0, 0.6, S)))));
        const heart = mul(exp(mul(-1, pow(div(U, sub(0.48, mul(0.22, S))), 2))), smoothstep(0.98, 0.40, S));
        color = mixRgb(color, PETAL_DEEP, clip(add(mul(0.72, heart), mul(deep * 0.45, flame)), 0, 1));
        const vein = pow(add(0.5, mul(0.5, cos(add(mul(14, mul(U, sub(1, mul(0.2, S)))), mul(0.5, sin(add(mul(5, S), wave))))))), 3);
        color = mixRgb(color, PETAL_DEEP, mul(0.30, mul(vein, flame)));
        color = mixRgb(color, PETAL_PALE, mul(0.35, mul(exp(mul(-1, pow(div(U, 0.07), 2))), mul(smoothstep(0.95, 0.5, S), smoothstep(0.1, 0.3, S)))));
        color = mixRgb(color, PETAL_BASE, mul(0.85, mul(smoothstep(0.22, 0.02, S), 1)));
        if (!outer) {
          const dim = sub(0.92, mul(0.34, mul(smoothstep(0.35, 0.95, abs(U)), smoothstep(0.98, 0.70, S))));
          color = color.map(c => mul(c, dim));
        }
        if (outer) for (let d = 0; d < DEW_PER_PETAL; d++) {
          const ds = mul(sub(S, rng.uniform(0.25, 0.85)), TULIP_HEIGHT);
          const du = mul(sub(U, rng.uniform(-0.7, 0.7)), 0.42);
          const drop = rng.uniform(0.026, 0.040);
          color = color.map(c => mul(c, sub(1, mul(0.30, exp(mul(-1, div(add(pow(add(ds, 0.9 * drop), 2), pow(du, 2)), drop * drop)))))));
          color = mixRgb(color, [255, 255, 255], mul(0.92, exp(mul(-1, div(add(pow(ds, 2), pow(du, 2)), (0.75 * drop) ** 2)))));
        }
        this._add(tip, grids[0], sheetNormals({ x: extract(grids[0], 0), y: extract(grids[0], 1), z: extract(grids[0], 2), n }, ns, nu),
          color, TULIP_M, grids[1], sheetNormals({ x: extract(grids[1], 0), y: extract(grids[1], 1), z: extract(grids[1], 2), n }, ns, nu));
      }
      for (let j = 0; j < 7; j++) {
        const out = j === 6 ? [0, 0, 0] : [Math.cos(TAU * j / 6) * 0.13, 0, Math.sin(TAU * j / 6) * 0.13];
        const tall = j === 6 ? 0.46 : 0.50;
        const p0 = matMulVec(frame, [out[0] * 0.4 * size, 0, out[2] * 0.4 * size]);
        const p1 = matMulVec(frame, [out[0] * size, (out[1] + tall * 0.5) * size, out[2] * size]);
        const p2 = matMulVec(frame, [out[0] * 1.15 * size, (out[1] + tall) * size, out[2] * 1.15 * size]);
        const line = Float32Array.from([...p0, ...p1, ...p2]);
        const { pos, nrm, n: tn } = tube(line, j === 6 ? [0.05, 0.05, 0.07] : [0.014, 0.018, 0.036], this.spacing);
        const np = pos.length / 3, r = new Float32Array(np), g = new Float32Array(np), b = new Float32Array(np);
        for (let i = 0; i < np; i++) {
          const c = j === 6 || i / (np - 1) > 0.45 ? PISTIL_COLOR : ANTHER_COLOR;
          r[i] = c[0]; g[i] = c[1]; b[i] = c[2];
        }
        this._add(tip, pos, nrm, [r, g, b], STEM_M);
      }
    }

    _leaf(k) {
      const rng = this.rng, azimuth = TAU * k * 0.618, reach = rng.uniform(0.7, 1.75);
      const x = reach * Math.sin(azimuth), z = reach * Math.cos(azimuth) * 0.8;
      const end = sub([x, domeHeight(x, z) - rng.uniform(0.0, 0.55), z], KNOT);
      this._item(LEAF_M);
      const path = resample(bezier([[0, 0, 0], mul(end, [0.2, 0.35, 0.2]), mul(end, [0.6, 0.75, 0.6]), end], 60), Math.floor(5.0 / this.spacing));
      const np = path.length / 3, nv = Math.floor(0.55 / this.spacing);
      const ts = linspace(0, 1, np), vs = linspace(-1, 1, nv);
      const n = np * nv, T = new Float32Array(n), V = new Float32Array(n), G = new Float32Array(n * 3);
      const out = norm3([x, 0, z]);
      const side = norm3(add(cross3([0, 1, 0], out), mul(rng.uniform(-0.5, 0.5), out)));
      const width = mul(rng.uniform(0.17, 0.25), pow(sin(mul(Math.PI, pow(clip(ts, 0, 1), 1.5))), 0.8));
      for (let i = 0; i < np; i++) for (let j = 0; j < nv; j++) {
        const k2 = i * nv + j, w = width[i], vv = vs[j], ti = ts[i];
        T[k2] = ti; V[k2] = vv;
        G[k2 * 3] = path[i * 3] + side[0] * w * vv + out[0] * 0.10 * vv * vv;
        G[k2 * 3 + 1] = path[i * 3 + 1] + side[1] * w * vv + out[1] * 0.10 * vv * vv;
        G[k2 * 3 + 2] = path[i * 3 + 2] + side[2] * w * vv + out[2] * 0.10 * vv * vv;
      }
      const grid = { x: extract(G, 0), y: extract(G, 1), z: extract(G, 2), n };
      const tone = clip(add(add(add(0.20, mul(0.60, T)), mul(-0.30, exp(mul(-1, pow(div(V, 0.16), 2))))), mul(0.12, cos(mul(V, 16)))), 0, 1);
      this._add(0, grid, sheetNormals(grid, np, nv), mixRgb(LEAF_DARK, LEAF_LIGHT, tone), LEAF_M);
    }

    _spray(k) {
      const rng = this.rng, azimuth = TAU * k * 0.618;
      const reach = 1.85 * Math.sqrt((k + 0.5) / SPRAY_COUNT);
      let x = reach * Math.sin(azimuth);
      const z = reach * Math.cos(azimuth) * (Math.cos(azimuth) > 0 ? 0.55 : 0.85);
      x *= z > 0 ? 0.82 : 1.0;
      const lift = z < -0.3 ? 0.75 + 0.35 * rng.random() : 0.30 * rng.random() + 0.42;
      const end = [x, domeHeight(x, z) + lift, z];
      this._item(BLOSSOM_M);
      const path = this._stem(end, 0.014, TWIG_COLOR, STEM_M);
      const color = BLOSSOM_COLORS[rng.int(BLOSSOM_COLORS.length)];
      const nb = Math.max(30, Math.floor(0.10 / this.spacing ** 2));
      const ball = new Float32Array(nb * 3);
      for (let i = 0; i < nb; i++) {
        const v = norm3([this.grain.normal(), this.grain.normal(), this.grain.normal()]);
        ball.set(v, i * 3);
      }
      for (let j = 0; j < BLOSSOMS_PER_SPRAY; j++) {
        const idx = Math.floor(path.length / 3 * rng.uniform(0.80, 0.99));
        const root = ptsAt(path, idx);
        const dir = norm3([rng.normal(), 0.9 + rng.normal(), rng.normal()]);
        const sc = rng.uniform(0.16, 0.44);
        const tip = [root[0] + dir[0] * sc, root[1] + dir[1] * sc, root[2] + dir[2] * sc];
        const nt = Math.max(4, Math.floor(0.5 / this.spacing));
        const twig = new Float32Array(nt * 3);
        for (let i = 0; i < nt; i++) for (let c = 0; c < 3; c++) twig[i * 3 + c] = root[c] + (tip[c] - root[c]) * i / (nt - 1);
        const twigN = new Float32Array(nt * 3);
        for (let i = 0; i < nt; i++) twigN.set([0, 0.5, 0.8], i * 3);
        this._add(twig, 0, twigN, TWIG_COLOR.map(c => c * 0.9), STEM_M);
        const rad = rng.uniform(0.032, 0.054), shade = rng.uniform(0.85, 1.05);
        const bloomPos = new Float32Array(nb * 3);
        for (let i = 0; i < nb; i++) for (let c = 0; c < 3; c++) bloomPos[i * 3 + c] = tip[c] + ball[i * 3 + c] * rad;
        this._add(tip, bloomPos, ball, color.map(c => c * shade), BLOSSOM_M);
      }
    }

    animate(t) {
      const w = TAU / this.duration, n = this.kind.length;
      const openItem = new Float32Array(n);
      let bloom = 0, tulipN = 0;
      for (let i = 0; i < n; i++) {
        if (this.kind[i] !== TULIP_M) continue;
        openItem[i] = 0.14 + 0.86 * (0.5 - 0.5 * Math.cos(2 * w * t + this.openPhase[i]));
        bloom += openItem[i]; tulipN++;
      }
      this.currentBloom = bloom / (tulipN || 1);
      const opened = new Float32Array(this.count * 3);
      for (let i = 0; i < this.count; i++) {
        const v = openItem[this.item[i]];
        opened[i * 3] = v; opened[i * 3 + 1] = v; opened[i * 3 + 2] = v;
      }
      const gust = 0.78 + 0.22 * Math.sin(w * t + 0.9);
      const breeze = [0.10 * gust * (Math.sin(w * t + 0.4) + 0.30 * Math.sin(2 * w * t + 1.7)), 0,
        0.10 * gust * (0.55 * Math.cos(w * t - 0.3) + 0.20 * Math.sin(3 * w * t + 0.5))];
      const sway = new Float32Array(this.count * 3);
      for (let i = 0; i < this.count; i++) {
        const b = this.animBend[i];
        sway[i * 3] = breeze[0] * b; sway[i * 3 + 1] = 0; sway[i * 3 + 2] = breeze[2] * b;
      }
      return [opened, sway];
    }

    positions(t) {
      const [opened, sway] = t === null
        ? [(() => { const o = new Float32Array(this.count * 3); for (let i = 0; i < this.count; i++) o.fill(this.open[this.item[i]], i * 3, i * 3 + 3); return o; })(),
           (() => { const s = new Float32Array(this.count * 3); for (let i = 0; i < this.count; i++) { const it = this.item[i], b = this.bend[i]; s[i * 3] = this.lean[it * 3] * b; s[i * 3 + 2] = this.lean[it * 3 + 2] * b; } return s; })()]
        : this.animate(t);
      const pos = new Float32Array(this.count * 3);
      for (let i = 0; i < this.count * 3; i++) pos[i] = KNOT[i % 3] + this.offset[i] + this.local[i] + this.opening[i] * opened[i] + sway[i];
      return [pos, opened];
    }
  }

  function extract(flat, k) {
    const n = flat.length / 3, o = new Float32Array(n);
    for (let i = 0; i < n; i++) o[i] = flat[i * 3 + k];
    return o;
  }
  function signFn(a) { return un(a, Math.sign); }

  // ---- Loose falling petals ----------------------------------------------

  class Petals {
    constructor(duration) {
      this.duration = duration;
      const rng = makeRng(SEED + 3), n = PETAL_COUNT;
      const ROWS = 13, COLS = 10;
      const sv = linspace(0, 1, ROWS), uv = linspace(-1, 1, COLS);
      const nr = ROWS * COLS, S = new Float32Array(nr), U = new Float32Array(nr);
      for (let i = 0; i < ROWS; i++) for (let j = 0; j < COLS; j++) { S[i * COLS + j] = sv[i]; U[i * COLS + j] = uv[j]; }
      const width = mul(0.40, pow(sin(mul(Math.PI, add(0.10, mul(0.82, S)))), 0.7));
      const gx = mul(width, U), gy = add(mul(0.16, pow(U, 2)), mul(0.22, pow(sub(S, 0.5), 2))), gz = sub(S, 0.5);
      const shape = new Float32Array(nr * 3), normal = sheetNormals({ x: gx, y: gy, z: gz, n: nr }, ROWS, COLS);
      for (let i = 0; i < nr; i++) { shape[i * 3] = gx[i]; shape[i * 3 + 1] = gy[i]; shape[i * 3 + 2] = gz[i]; }
      this.shape = shape; this.normal = normal; this.nr = nr;
      let tone = mixRgb(PETAL_BASE, PETAL_PINK, mul(smoothstep(0, 0.35, S), 1));
      tone = mixRgb(tone, PETAL_PALE, mul(0.7, mul(pow(abs(U), 2), 1)));
      const rowTone = tone.map(c => c instanceof Float32Array ? c : fill(nr, c));
      this.color = new Float32Array(n * nr * 3);
      for (let i = 0; i < n; i++) {
        const shade = rng.uniform(0.82, 1.05);
        for (let k = 0; k < nr * 3; k++) this.color[i * nr * 3 + k] = rowTone[k % 3][Math.floor(k / 3)] * shade;
      }
      this.size = Float32Array.from({ length: n }, () => rng.uniform(...PETAL_SIZE));
      this.axis = new Float32Array(n * 3);
      for (let i = 0; i < n; i++) this.axis.set(norm3([rng.normal(), rng.normal(), rng.normal()]), i * 3);
      this.angle = Float32Array.from({ length: n }, () => rng.uniform(0, TAU));
      this.level = Float32Array.from({ length: n }, (_, i) => (i * 0.618) % 1.0);
      this.home = Float32Array.from({ length: n }, (_, i) => (i % 2 === 0 ? 1 : -1) * rng.uniform(0.2, 1.0) ** 0.6 * VIEW_WIDTH * 0.52);
      this.depth = Float32Array.from({ length: n }, (_, i) => (i % 4 === 0 ? 2.7 : -3.2));

      const rng2 = makeRng(SEED + 19);
      this.spin = Float32Array.from({ length: n }, () => rng2.int(5) - 2);
      for (let i = 0; i < n; i++) this.spin[i] *= TAU / duration;
      this.driftPhase = Float32Array.from({ length: n }, () => rng2.uniform(0, TAU));
      this.driftAmp = Float32Array.from({ length: n }, () => rng2.uniform(0.15, 0.45));
    }

    points(t) {
      const w = TAU / this.duration, n = this.level.length;
      const level = new Float32Array(n), angle = new Float32Array(n);
      for (let i = 0; i < n; i++) {
        level[i] = (this.level[i] + t / this.duration) % 1.0;
        angle[i] = this.angle[i] + this.spin[i] * t;
      }
      const pick = [];
      for (let i = 0; i < n; i++) {
        let size = this.size[i] * smoothstep(0, 0.03, level[i]) * smoothstep(1, 0.97, level[i]);
        const px = this.home[i] + this.driftAmp[i] * (Math.sin(w * t + this.driftPhase[i]) + 0.35 * Math.sin(2 * w * t + 2 * this.driftPhase[i]));
        const py = 5.7 - 11.6 * level[i];
        size *= (1 - smoothstep(0.2, -0.5, px) * smoothstep(-4.0, -4.7, py));
        if (size > 0.01) pick.push(i);
      }
      const m = pick.length, nr = this.nr, total = m * nr;
      const ids = new Uint32Array(total), world = new Float32Array(total * 3), normal = new Float32Array(total * 3);
      let at = 0;
      for (const i of pick) {
        const ax = ptsAt(this.axis, i), c = Math.cos(angle[i]), s = Math.sin(angle[i]);
        const px = this.home[i] + this.driftAmp[i] * (Math.sin(w * t + this.driftPhase[i]) + 0.35 * Math.sin(2 * w * t + 2 * this.driftPhase[i]));
        const py = 5.7 - 11.6 * level[i];
        const pz = this.depth[i] + 0.30 * Math.cos(w * t + this.driftPhase[i]);
        let size = this.size[i] * smoothstep(0, 0.03, level[i]) * smoothstep(1, 0.97, level[i]);
        size *= (1 - smoothstep(0.2, -0.5, px) * smoothstep(-4.0, -4.7, py));
        const K = 1 - c;
        const R = [
          [c + ax[0] * ax[0] * K, ax[0] * ax[1] * K - ax[2] * s, ax[0] * ax[2] * K + ax[1] * s],
          [ax[1] * ax[0] * K + ax[2] * s, c + ax[1] * ax[1] * K, ax[1] * ax[2] * K - ax[0] * s],
          [ax[2] * ax[0] * K - ax[1] * s, ax[2] * ax[1] * K + ax[0] * s, c + ax[2] * ax[2] * K],
        ];
        for (let k = 0; k < nr; k++) {
          const dst = (at + k) * 3, src = k * 3;
          ids[at + k] = i * nr + k;
          for (let row = 0; row < 3; row++) {
            const sv = this.shape[src], sv1 = this.shape[src + 1], sv2 = this.shape[src + 2];
            world[dst + row] = px + size * (R[row][0] * sv + R[row][1] * sv1 + R[row][2] * sv2);
            normal[dst + row] = R[row][0] * this.normal[src] + R[row][1] * this.normal[src + 1] + R[row][2] * this.normal[src + 2];
          }
        }
        at += nr;
      }
      return { ids, world: world.subarray(0, at * 3), normal: normal.subarray(0, at * 3), count: at, color: this.color };
    }
  }

  // ---- Scene --------------------------------------------------------------

  function boxBlur(field, radius, axis, rows, cols) {
    const out = new Float32Array(field.length);
    const len = axis === 1 ? cols : rows, stride = axis === 1 ? 1 : cols;
    const span = 2 * radius + 1;
    for (let line = 0; line < (axis === 1 ? rows : cols); line++) {
      const base = axis === 1 ? line * cols : line;
      for (let i = 0; i < len; i++) {
        let s = 0;
        for (let j = -radius; j <= radius; j++) s += field[base + Math.max(0, Math.min(len - 1, i + j)) * stride];
        out[base + i * stride] = s / span;
      }
    }
    return out;
  }

  class Scene {
    constructor(width, height, cellW, cellH, duration) {
      this.cellW = cellW; this.cellH = cellH;
      this.cols = Math.ceil(width / cellW); this.rows = Math.ceil(height / cellH);
      this.cx = width / 2; this.cy = height / 2;
      this.focal = width * CAMERA_DISTANCE / VIEW_WIDTH;
      this.duration = duration;
      this.bouquet = new Bouquet(0.97 * cellW / this.focal * CAMERA_DISTANCE, duration);
      this.petals = new Petals(duration);
      this.fixed = this.bouquet.count;
      const pc = this.petals.color;
      this.color = new Float32Array(this.bouquet.color.length + pc.length);
      this.color.set(this.bouquet.color, 0);
      this.color.set(pc, this.bouquet.color.length);
      this.material = this.bouquet.material;
      this.dust = makeRng(SEED + 1);
    }

    view(t) {
      const w = TAU / this.duration;
      const yaw = (TURN_ANGLE + 2.4 * Math.sin(w * t)) * Math.PI / 180;
      const tilt = (CAMERA_TILT + 1.1 * Math.sin(w * t + 0.8)) * Math.PI / 180;
      const cy = Math.cos(yaw), sy = Math.sin(yaw), cx = Math.cos(tilt), sx = Math.sin(tilt);
      // pitch @ yaw (rotated point = M @ p)
      return [
        [cy, 0, sy],
        [sx * sy, cx, -sx * cy],
        [-cx * sy, sx, cx * cy],
      ];
    }

    project(pos, out, off) {
      const depth = CAMERA_DISTANCE - pos[off + 2];
      const scale = this.focal / depth;
      out[0] = this.cx + scale * pos[off];
      out[1] = this.cy - scale * (pos[off + 1] - CENTER_HEIGHT);
      out[2] = depth;
    }

    render(t) {
      const bouquet = this.bouquet, turn = this.view(t);
      const [bpos, opened] = bouquet.positions(t);
      const lp = this.petals.points(t);
      const totalPts = this.fixed + lp.count;
      const pos = new Float32Array(totalPts * 3), nrm = new Float32Array(totalPts * 3);
      const ids = new Uint32Array(totalPts);
      const tmp = [0, 0, 0];
      for (let i = 0; i < this.fixed; i++) {
        const o = i * 3;
        const x = bpos[o], y = bpos[o + 1], z = bpos[o + 2];
        pos[o] = turn[0][0] * x + turn[0][1] * y + turn[0][2] * z;
        pos[o + 1] = turn[1][0] * x + turn[1][1] * y + turn[1][2] * z;
        pos[o + 2] = turn[2][0] * x + turn[2][1] * y + turn[2][2] * z;
        const op = opened[o];
        const nx = bouquet.nrm[o] + (bouquet.nrmOpen[o] - bouquet.nrm[o]) * op;
        const ny = bouquet.nrm[o + 1] + (bouquet.nrmOpen[o + 1] - bouquet.nrm[o + 1]) * op;
        const nz = bouquet.nrm[o + 2] + (bouquet.nrmOpen[o + 2] - bouquet.nrm[o + 2]) * op;
        nrm[o] = turn[0][0] * nx + turn[0][1] * ny + turn[0][2] * nz;
        nrm[o + 1] = turn[1][0] * nx + turn[1][1] * ny + turn[1][2] * nz;
        nrm[o + 2] = turn[2][0] * nx + turn[2][1] * ny + turn[2][2] * nz;
        ids[i] = i;
      }
      for (let i = 0; i < lp.count; i++) {
        const o = (this.fixed + i) * 3, s = i * 3;
        const x = lp.world[s], y = lp.world[s + 1], z = lp.world[s + 2];
        pos[o] = turn[0][0] * x + turn[0][1] * y + turn[0][2] * z;
        pos[o + 1] = turn[1][0] * x + turn[1][1] * y + turn[1][2] * z;
        pos[o + 2] = turn[2][0] * x + turn[2][1] * y + turn[2][2] * z;
        const nx = lp.normal[s], ny = lp.normal[s + 1], nz = lp.normal[s + 2];
        nrm[o] = turn[0][0] * nx + turn[0][1] * ny + turn[0][2] * nz;
        nrm[o + 1] = turn[1][0] * nx + turn[1][1] * ny + turn[1][2] * nz;
        nrm[o + 2] = turn[2][0] * nx + turn[2][1] * ny + turn[2][2] * nz;
        ids[this.fixed + i] = this.fixed + lp.ids[i];
      }
      const cells = this.rows * this.cols;
      const cell = new Int32Array(totalPts);
      const depth = new Float32Array(totalPts);
      const inside = new Uint8Array(totalPts);
      for (let i = 0; i < totalPts; i++) {
        this.project(pos, tmp, i * 3);
        const col = Math.floor(tmp[0] / this.cellW), row = Math.floor(tmp[1] / this.cellH);
        const ok = col >= 0 && col < this.cols && row >= 0 && row < this.rows;
        inside[i] = ok ? 1 : 0;
        cell[i] = ok ? row * this.cols + col : 0;
        depth[i] = tmp[2];
      }
      const near = new Float32Array(cells).fill(Infinity);
      for (let i = 0; i < totalPts; i++) if (inside[i] && depth[i] < near[cell[i]]) near[cell[i]] = depth[i];
      const front = [];
      for (let i = 0; i < totalPts; i++) if (inside[i] && depth[i] <= near[cell[i]] + 0.045) front.push(i);

      const sunShift = SUN_SHIFT + 0.60 * Math.sin(TAU * t / this.duration + 0.3);
      const sum = new Float32Array(cells * 3), count = new Float32Array(cells);
      const material = new Uint8Array(cells);
      const shaded = new Float32Array(front.length * 3);
      const w = TAU / this.duration;
      for (let f = 0; f < front.length; f++) {
        const i = front[f], o = i * 3, id = ids[i];
        const m = id < this.fixed ? this.material[id] : PETAL_M;
        const vx = -pos[o], vy = -pos[o + 1], vz = CAMERA_DISTANCE - pos[o + 2];
        const vl = Math.hypot(vx, vy, vz) || 1e-9;
        const v = [vx / vl, vy / vl, vz / vl];
        let nx = nrm[o], ny = nrm[o + 1], nz = nrm[o + 2];
        const facing = nx * v[0] + ny * v[1] + nz * v[2];
        if (facing < 0) { nx = -nx; ny = -ny; nz = -nz; }
        const diffuse = Math.max((nx * KEY_LIGHT[0] + ny * KEY_LIGHT[1] + nz * KEY_LIGHT[2] + 0.30) / 1.30, 0);
        const half = norm3([KEY_LIGHT[0] + v[0], KEY_LIGHT[1] + v[1], KEY_LIGHT[2] + v[2]]);
        const mirror = Math.max(nx * half[0] + ny * half[1] + nz * half[2], 0);
        const across = pos[o] * 0.80 + pos[o + 1] * 0.60 - pos[o + 2] * 0.25 + sunShift;
        const sun = smoothstep(-0.35, 0.35, Math.sin(across * 1.55 + 0.9) + 0.45);
        const through = Math.max(-(nx * KEY_LIGHT[0] + ny * KEY_LIGHT[1] + nz * KEY_LIGHT[2]), 0)
          * (m === TULIP_M || m === PETAL_M || m === LEAF_M ? 1 : 0);
        const ambient = AMBIENT[m], shine = SHINE[m];
        const light = (ambient + (1.12 - ambient) * diffuse + TRANSLUCENCY * through) * (1.0 - SUN_SHADOW * (1.0 - sun));
        const sr = SUN_COLOR[0] + (SHADE_COLOR[0] - SUN_COLOR[0]) * (1 - sun);
        const sg = SUN_COLOR[1] + (SHADE_COLOR[1] - SUN_COLOR[1]) * (1 - sun);
        const sb = SUN_COLOR[2] + (SHADE_COLOR[2] - SUN_COLOR[2]) * (1 - sun);
        const co = id * 3;
        const spec = 255 * shine * sun * mirror ** 20;
        shaded[f * 3] = this.color[co] * light * sr / 255 + spec;
        shaded[f * 3 + 1] = this.color[co + 1] * light * sg / 255 + spec;
        shaded[f * 3 + 2] = this.color[co + 2] * light * sb / 255 + spec;
        const c = cell[i];
        sum[c * 3] += shaded[f * 3]; sum[c * 3 + 1] += shaded[f * 3 + 1]; sum[c * 3 + 2] += shaded[f * 3 + 2];
        count[c]++;
        if (depth[i] === near[c]) material[c] = m;
      }
      const filled = new Float32Array(cells), loose = new Uint8Array(cells);
      for (let c = 0; c < cells; c++) { filled[c] = Number.isFinite(near[c]) && material[c] !== PETAL_M ? near[c] : 99.0; loose[c] = material[c] === PETAL_M ? 1 : 0; }
      const padded = new Float32Array((this.rows + 2) * (this.cols + 2)).fill(99.0);
      const P = this.cols + 2;
      for (let r = 0; r < this.rows; r++) for (let c = 0; c < this.cols; c++) padded[(r + 1) * P + c + 1] = filled[r * this.cols + c];
      const closest = new Float32Array(cells).fill(99.0);
      for (let r = 0; r < this.rows; r++) for (let c = 0; c < this.cols; c++) {
        closest[r * this.cols + c] = Math.min(padded[r * P + c + 1], padded[(r + 2) * P + c + 1], padded[(r + 1) * P + c], padded[(r + 1) * P + c + 2]);
      }
      const depthC = new Float32Array(cells);
      for (let c = 0; c < cells; c++) depthC[c] = Math.min(filled[c], CAMERA_DISTANCE + 3.0);
      const radius = Math.max(2, Math.round(0.16 / VIEW_WIDTH * this.cols));
      const around = boxBlur(boxBlur(depthC, radius, 1, this.rows, this.cols), Math.max(1, Math.round(radius * this.cellW / this.cellH)), 0, this.rows, this.cols);
      const contact = new Float32Array(cells);
      for (let c = 0; c < cells; c++) {
        const soft = 1.0 - OCCLUSION * smoothstep(0.02, 0.85, depthC[c] - around[c]);
        contact[c] = loose[c] ? 1.0 : soft * (1.0 - OUTLINE * smoothstep(0.06, 0.35, filled[c] - closest[c]));
      }
      const out = new Float32Array(cells * 3);
      for (let c = 0; c < cells; c++) {
        const cnt = Math.max(count[c], 1), ct = contact[c] * BRIGHTNESS;
        const r = sum[c * 3] / cnt * ct, g = sum[c * 3 + 1] / cnt * ct, b = sum[c * 3 + 2] / cnt * ct;
        const scale = 255 / Math.max(r, g, b, 255);
        out[c * 3] = Math.max(0, Math.min(255, r * scale));
        out[c * 3 + 1] = Math.max(0, Math.min(255, g * scale));
        out[c * 3 + 2] = Math.max(0, Math.min(255, b * scale));
      }
      return { color: out, material, rows: this.rows, cols: this.cols, bloom: bouquet.currentBloom, letters: 0 };
    }
  }

  global.TulipCore = {
    create: (opts = {}) => new Scene(opts.width || 540, opts.height || 960, opts.cellW || 5, opts.cellH || 8, opts.duration || 12),
    CHARS, BLANK, FLAT_TOKENS, TOKEN_LEN, TOKEN_CHARS, EMPTY_M, PETAL_M, TULIP_M,
    CELL_FILL, TULIPS, TAU,
    rayMap: (width, height) => {
      const rw = 108, rh = 192;
      const angle = new Float32Array(rw * rh), fade = new Float32Array(rw * rh), halo = new Float32Array(rw * rh);
      for (let i = 0; i < rw; i++) for (let j = 0; j < rh; j++) {
        const x = i / (rw - 1), y = j / (rh - 1) * (height / width);
        const k = j * rw + i;
        angle[k] = Math.atan2(y + 0.20, x + 0.25);
        fade[k] = smoothstep(2.0, 0.25, Math.hypot(x + 0.25, y + 0.20));
        halo[k] = Math.exp(-((x - 0.5) ** 2 / 0.16 + (y - 0.72) ** 2 / 0.30));
      }
      return { angle, fade, halo, rw, rh };
    },
  };
})(typeof window !== 'undefined' ? window : globalThis);
