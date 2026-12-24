// Kolam core. Dots sit on grid points; a "gap" lies between two neighbouring dots: 1 = the line crosses, 0 = it turns back.
(function (root) {
  const D = [[-1, 0], [0, 1], [1, 0], [0, -1]];                 // sides: N E S W as (row, col)
  function shape(kind, m, n) {                                   // -> list of [row, col]
    const a = [];
    if (kind === 'diamond') { const r = m - 1; for (let i = -r; i <= r; i++) for (let j = -r; j <= r; j++) if (Math.abs(i) + Math.abs(j) <= r) a.push([i + r, j + r]); }
    else if (kind === 'cross') { const r = m; for (let i = -r; i <= r; i++) for (let j = -r; j <= r; j++) if (Math.abs(i) <= 1 || Math.abs(j) <= 1) a.push([i + r, j + r]); }
    else if (kind === 'steps') { for (let i = 0; i < m; i++) for (let j = -i; j <= i; j++) a.push([i, j + m - 1]); }
    else if (kind === 'ring') { const r = m; for (let i = -r; i <= r; i++) for (let j = -r; j <= r; j++) if (Math.max(Math.abs(i), Math.abs(j)) >= r - 1) a.push([i + r, j + r]); }
    else for (let i = 0; i < m; i++) for (let j = 0; j < n; j++) a.push([i, j]);
    return a;
  }
  function grid(dots) {
    const ix = new Map(dots.map((d, i) => [d + '', i])), gaps = [], side = dots.map(() => [-1, -1, -1, -1]), nb = dots.map(() => [-1, -1, -1, -1]);
    dots.forEach((d, i) => D.forEach((v, s) => { const j = ix.get([d[0] + v[0], d[1] + v[1]] + ''); if (j === undefined) return; nb[i][s] = j;
      if (s === 1 || s === 2) { side[i][s] = side[j][(s + 2) % 4] = gaps.length; gaps.push([i, j, s]); } }));
    const cw = dots.map(d => (d[0] + d[1]) % 2 === 0);           // chessboard: even dots clockwise, odd dots anticlockwise
    return { dots, ix, gaps, side, nb, cw, N: dots.length, E: gaps.length };
  }
  // Each dot has 4 quarter-arcs; quarter q runs between side q and side q+1. Returns loops as lists of dot*4+q in travel order.
  function next(g, on, a) {
    const d = a >> 2, q = a & 3, s = g.cw[d] ? (q + 1) % 4 : q, e = g.side[d][s];
    return e >= 0 && on[e] ? g.nb[d][s] * 4 + (q + 2) % 4 : d * 4 + (g.cw[d] ? (q + 1) % 4 : (q + 3) % 4);
  }
  function trace(g, on) {
    const seen = new Uint8Array(g.N * 4), out = [];
    for (let a = 0; a < seen.length; a++) if (!seen[a]) { const L = []; let b = a; do { seen[b] = 1; L.push(b); b = next(g, on, b); } while (b !== a); out.push(L); }
    return out;
  }
  function arrows(g) {                                            // out[gap] = [[next gap, dot travelled around], ...]
    const out = Array.from({ length: g.E }, () => []);
    g.dots.forEach((_, d) => { let L = [0, 1, 2, 3].map(s => g.side[d][s]).filter(e => e >= 0); if (!g.cw[d]) L.reverse(); L.forEach((e, k) => out[e].push([L[(k + 1) % L.length], d])); });
    return out;
  }
  function connected(g) { if (g.N < 2) return false; const s = new Set([0]), q = [0]; while (q.length) for (const v of g.nb[q.pop()]) if (v >= 0 && !s.has(v)) { s.add(v); q.push(v); } return s.size === g.N; }
  // Exact number of single-line kolams on any connected dot set: determinant modulo many primes, joined by the Chinese remainder theorem.
  function count(g) {
    const n = g.E - 1, out = arrows(g); if (n < 1) return 1n; const isP = x => { for (let d = 3; d * d <= x; d += 2) if (x % d === 0) return false; return true; };
    let p = 67108863, M = 1n, R = 0n; const need = 1n << BigInt(g.E);
    while (M <= need) {
      do p -= 2; while (!isP(p));
      const A = Array.from({ length: n }, () => new Float64Array(n)); for (let i = 0; i < n; i++) { A[i][i] = 2; for (const [j] of out[i]) if (j < n) A[i][j] = (A[i][j] + p - 1) % p; }
      let det = 1; for (let c = 0; c < n && det; c++) { let r = c; while (r < n && !A[r][c]) r++; if (r === n) { det = 0; break; } if (r !== c) { [A[r], A[c]] = [A[c], A[r]]; det = p - det; } det = det * A[c][c] % p;
        let a = A[c][c], b = p, x = 1, y = 0; while (b) { const q = Math.floor(a / b); [a, b] = [b, a - q * b]; [x, y] = [y, x - q * y]; } const inv = (x % p + p) % p;
        for (r = c + 1; r < n; r++) if (A[r][c]) { const f = p - A[r][c] * inv % p, U = A[c], T = A[r]; for (let k = c; k < n; k++) if (U[k]) T[k] = (T[k] + f * U[k]) % p; } }
      const P = BigInt(p); let e = P - 2n, b = M % P, iv = 1n; while (e) { if (e & 1n) iv = iv * b % P; b = b * b % P; e >>= 1n; } R += M * ((((BigInt(det) - R) % P + P) % P) * iv % P); M *= P;
    }
    return R;
  }
  // Crossings that form a random tree on the dots: exactly one dot in every enclosed space, always a single line.
  function randomTree(g, rnd = Math.random) {
    const on = new Uint8Array(g.E), T = new Uint8Array(g.N), pick = new Int8Array(g.N); T[Math.floor(rnd() * g.N)] = 1;
    for (let i = 0; i < g.N; i++) { let u = i; while (!T[u]) { const S = [0, 1, 2, 3].filter(s => g.nb[u][s] >= 0); pick[u] = S[Math.floor(rnd() * S.length)]; u = g.nb[u][pick[u]]; } u = i; while (!T[u]) { T[u] = 1; on[g.side[u][pick[u]]] = 1; u = g.nb[u][pick[u]]; } }
    return on;
  }
  // Uniformly random single-line kolam on any connected dot set: Wilson's algorithm for a random tree, then the BEST correspondence.
  function randomSingle(g, rnd = Math.random) {
    const out = arrows(g);
    const E = g.E, inTree = new Uint8Array(E), pick = new Uint8Array(E), r = Math.floor(rnd() * E); inTree[r] = 1;
    for (let i = 0; i < E; i++) { let u = i; while (!inTree[u]) { pick[u] = rnd() < .5 ? 0 : 1; u = out[u][pick[u]][0]; } u = i; while (!inTree[u]) { inTree[u] = 1; u = out[u][pick[u]][0]; } }
    // walk the circuit: at each gap leave by the non-tree arrow first and by the tree arrow last
    const on = new Uint8Array(E), left = new Uint8Array(E); let u = r, k = 0, steps = 0; const firstDot = out[r][0][1]; left[r] = 1;
    for (;;) {
      const [v, dot] = out[u][k]; steps++;
      if (v === r && left[r] === 2) { on[r] = dot === firstDot ? 0 : 1; break; }
      k = v === r ? 1 : left[v] === 0 ? 1 - pick[v] : pick[v]; left[v]++;
      if (out[v][k][1] !== dot) on[v] = 1; u = v;                 // leaves around the other dot = crosses
    }
    if (steps !== 2 * E) throw Error('circuit missed an arrow');
    return on;
  }
  const SYM = { half: (r, c, h, w) => [h - r, w - c], quarter: (r, c, h) => [c, h - r], mirror: (r, c, h, w) => [r, w - c], both: null, diagonal: (r, c) => [c, r] };
  function orbits(g, maps) {                                      // group gaps that symmetry forces to be equal
    const h = Math.max(...g.dots.map(d => d[0])), w = Math.max(...g.dots.map(d => d[1])), p = g.gaps.map((_, i) => i), f = x => { while (p[x] !== x) x = p[x] = p[p[x]]; return x; };
    for (const M of maps) g.gaps.forEach(([a, b], e) => { const A = g.ix.get(M(...g.dots[a], h, w) + ''), B = g.ix.get(M(...g.dots[b], h, w) + ''); if (A === undefined || B === undefined) throw Error('shape lacks this symmetry');
      const s = g.nb[A].indexOf(B); p[f(e)] = f(g.side[A][s]); });
    const o = new Map(); p.forEach((_, e) => { const k = f(e); o.has(k) ? o.get(k).push(e) : o.set(k, [e]); }); return [...o.values()];
  }
  root.Kolam = { D, shape, grid, trace, next, randomSingle, randomTree, connected, count, orbits, SYM };
})(typeof module === 'object' ? module.exports : self);
