(function(){
'use strict';
const SVGNS = 'http://www.w3.org/2000/svg';
const css = name => getComputedStyle(document.documentElement).getPropertyValue(name).trim();
function el(tag, attrs, parent){ const e = document.createElementNS(SVGNS, tag); for (const k in attrs) e.setAttribute(k, attrs[k]); if (parent) parent.appendChild(e); return e; }
function fmt(v){
  if (!isFinite(v)) return '—';
  if (v === 0) return '0';
  const a = Math.abs(v);
  if (a >= 1e-3 && a < 1e5) return String(+v.toPrecision(6)).replace(/^-/, '−');
  return v.toExponential(4).replace('e', '×10^').replace(/\^\+?(-?)(\d+)/, (m, s, d) => sup(s + d)).replace(/^-/, '−');
}
function sup(s){ const m = {'-':'⁻','0':'⁰','1':'¹','2':'²','3':'³','4':'⁴','5':'⁵','6':'⁶','7':'⁷','8':'⁸','9':'⁹'}; return s.split('').map(c => m[c] || c).join(''); }
function niceTicks(a, b, n){
  const span = b - a; if (!(span > 0)) return [a];
  const step0 = span / n, mag = Math.pow(10, Math.floor(Math.log10(step0))), r = step0 / mag;
  const step = (r < 1.5 ? 1 : r < 3 ? 2 : r < 7 ? 5 : 10) * mag;
  const out = []; for (let t = Math.ceil(a / step) * step; t <= b + 1e-9 * span; t += step) out.push(+t.toPrecision(12));
  return out;
}
function tickLabel(t){ const a = Math.abs(t); const s = a >= 1e4 ? (t / 1000) + 'K' : String(+t.toPrecision(6)); return s.replace('-', '−'); }

// ---------------------------------------------------------------- line chart
const keyBg = s => s.dash ? `repeating-linear-gradient(90deg, ${s.color} 0 5px, transparent 5px 8px)` : s.color;
function lineChart(host, legendHost, cfg){
  const tip = document.createElement('div'); tip.className = 'tip'; tip.hidden = true; host.appendChild(tip);
  let view = cfg.view, idx = null, svg = null, geom = null;
  // legend: one checkbox per series, line key mirrors the mark
  cfg.series.forEach(s => {
    const lab = document.createElement('label'); const cb = document.createElement('input'); cb.type = 'checkbox'; cb.checked = s.on;
    const key = document.createElement('span'); key.className = 'key'; key.style.background = keyBg(s);
    const t = document.createElement('span'); t.textContent = s.label;
    cb.addEventListener('change', () => { s.on = cb.checked; render(); });
    lab.append(cb, key, t); legendHost.appendChild(lab); s.lab = lab;
  });
  function render(){
    const V = cfg.views[view], xs = V.x || cfg.x;   // a view may have its own x-axis
    const shown = s => !s.views || s.views.includes(view);   // and a series may belong to some views only
    cfg.series.forEach(s => { if (s.lab) s.lab.style.display = shown(s) ? '' : 'none'; });
    const W = Math.max(320, host.clientWidth), H = Math.round(Math.max(240, Math.min(360, W * 0.52)));
    const m = {l: 64, r: 14, t: 22, b: 44}, pw = W - m.l - m.r, ph = H - m.t - m.b;
    let i0 = xs.findIndex(x => x >= V.x0); let i1 = xs.length - 1; while (i1 > 0 && xs[i1] > V.x1) i1--;
    const on = cfg.series.filter(s => s.on && shown(s));
    const tr = (s, i) => V.f(xs[i], s.y[i]);
    let y0 = V.y0, y1 = V.y1;
    if (y0 === undefined){
      y0 = Infinity; y1 = -Infinity;
      for (const s of on) for (let i = i0; i <= i1; i++){ const v = tr(s, i); if (isFinite(v)){ if (v < y0) y0 = v; if (v > y1) y1 = v; } }
      if (!isFinite(y0)){ y0 = -1; y1 = 1; }
      const pad = (y1 - y0) * 0.06 || 1; y0 -= pad; y1 += pad;
    }
    const X = x => m.l + (x - V.x0) / (V.x1 - V.x0) * pw, Y = y => m.t + (y1 - y) / (y1 - y0) * ph;
    geom = {X, Y, i0, i1, m, pw, ph, W, H};
    if (svg) svg.remove();
    svg = el('svg', {viewBox: `0 0 ${W} ${H}`, height: H, tabindex: 0, role: 'img', 'aria-label': cfg.aria});
    host.insertBefore(svg, tip);
    const cid = 'clip-' + host.id;
    el('rect', {x: m.l, y: m.t, width: pw, height: ph}, el('clipPath', {id: cid}, el('defs', {}, svg)));
    const grid = el('g', {class: 'grid'}, svg), axis = el('g', {class: 'axis'}, svg);
    for (const t of niceTicks(y0, y1, 5)){
      el('line', {x1: m.l, x2: m.l + pw, y1: Y(t), y2: Y(t)}, grid);
      const tx = el('text', {x: m.l - 6, y: Y(t) + 4, 'text-anchor': 'end'}, axis); tx.textContent = tickLabel(t);
    }
    for (const t of niceTicks(V.x0, V.x1, 7)){
      const tx = el('text', {x: X(t), y: m.t + ph + 18, 'text-anchor': 'middle'}, axis); tx.textContent = tickLabel(t);
    }
    el('line', {x1: m.l, x2: m.l + pw, y1: m.t + ph, y2: m.t + ph}, axis);
    if (y0 < 0 && y1 > 0) el('line', {x1: m.l, x2: m.l + pw, y1: Y(0), y2: Y(0), style: 'stroke:var(--axis)'}, svg);
    const xl = el('text', {x: m.l + pw / 2, y: H - 4, 'text-anchor': 'middle'}, axis); xl.textContent = V.xlabel || cfg.xlabel;
    const yl = el('text', {x: 0, y: 0, 'text-anchor': 'middle', transform: `translate(12 ${m.t + ph / 2}) rotate(-90)`}, axis); yl.textContent = V.ylabel;
    const vg = el('g', {class: 'vl'}, svg);
    for (const v of (V.vlines || [])){
      if (v.x < V.x0 || v.x > V.x1) continue;
      el('line', {x1: X(v.x), x2: X(v.x), y1: m.t, y2: m.t + ph}, vg);
      const t = el('text', {x: X(v.x), y: m.t - 6, 'text-anchor': 'middle'}, vg); t.textContent = v.label;
    }
    const sg = el('g', {class: 'series', 'clip-path': `url(#${cid})`}, svg);
    for (const s of on){
      let d = '', pen = false;
      for (let i = i0; i <= i1; i++){
        const v = tr(s, i);
        if (!isFinite(v)){ pen = false; continue; }
        const yy = Math.max(-1e4, Math.min(1e4, Y(v)));
        d += (pen ? 'L' : 'M') + X(xs[i]).toFixed(1) + ' ' + yy.toFixed(1); pen = true;
      }
      el('path', {d, style: 'stroke:' + s.color + (s.dash ? ';stroke-dasharray:' + s.dash : '')}, sg);
    }
    const cross = el('g', {class: 'cross', visibility: 'hidden'}, svg);
    el('line', {y1: m.t, y2: m.t + ph}, cross);
    on.forEach(s => el('circle', {r: 4, style: 'fill:' + s.color}, cross));
    const hit = el('rect', {x: m.l, y: m.t, width: pw, height: ph, fill: 'transparent'}, svg);
    const show = i => {
      idx = Math.max(i0, Math.min(i1, i));
      const x = X(xs[idx]); cross.setAttribute('visibility', 'visible');
      const ln = cross.querySelector('line'); ln.setAttribute('x1', x); ln.setAttribute('x2', x);
      const cs = cross.querySelectorAll('circle');
      tip.replaceChildren();
      const hx = document.createElement('div'); hx.className = 'x'; hx.textContent = (V.xname || cfg.xname) + ' = ' + (+xs[idx].toFixed(4)); tip.appendChild(hx);
      on.forEach((s, k) => {
        const v = tr(s, idx), raw = s.y[idx];
        if (isFinite(v)){ cs[k].setAttribute('cx', x); cs[k].setAttribute('cy', Math.max(m.t, Math.min(m.t + ph, Y(v)))); cs[k].setAttribute('visibility', 'visible'); }
        else cs[k].setAttribute('visibility', 'hidden');
        const row = document.createElement('div'); row.className = 'row';
        const key = document.createElement('span'); key.className = 'key'; key.style.background = keyBg(s);
        const b = document.createElement('b'); b.textContent = fmt(V.tipRaw ? raw : v);
        const lab = document.createElement('span'); lab.style.color = 'var(--ink2)'; lab.textContent = s.label;
        row.append(key, b, lab); tip.appendChild(row);
      });
      tip.hidden = false;
      const hb = host.getBoundingClientRect(), sc = hb.width / W;
      let left = x * sc + 12; if (left + tip.offsetWidth > hb.width) left = Math.max(0, x * sc - tip.offsetWidth - 12);
      tip.style.left = left + 'px'; tip.style.top = (m.t * sc + 4) + 'px';
    };
    const nearest = px => { const hb = svg.getBoundingClientRect(); const x = V.x0 + ((px - hb.left) * (W / hb.width) - m.l) / pw * (V.x1 - V.x0);
      let lo = i0, hi = i1; while (hi - lo > 1){ const mid = (lo + hi) >> 1; if (xs[mid] < x) lo = mid; else hi = mid; }
      return (x - xs[lo] < xs[hi] - x) ? lo : hi; };
    hit.addEventListener('pointermove', e => show(nearest(e.clientX)));
    hit.addEventListener('pointerleave', () => { cross.setAttribute('visibility', 'hidden'); tip.hidden = true; });
    svg.addEventListener('keydown', e => {
      const step = Math.max(1, Math.round((i1 - i0) / 200));
      if (e.key === 'ArrowRight' || e.key === 'ArrowLeft'){ e.preventDefault(); show((idx === null ? i0 : idx) + (e.key === 'ArrowRight' ? step : -step)); }
      if (e.key === 'Escape'){ cross.setAttribute('visibility', 'hidden'); tip.hidden = true; }
    });
    svg.addEventListener('blur', () => { cross.setAttribute('visibility', 'hidden'); tip.hidden = true; });
    if (cfg.onRender) cfg.onRender(view);
  }
  render();
  let rt = null, lastW = host.clientWidth; new ResizeObserver(() => { if (host.clientWidth === lastW) return; lastW = host.clientWidth; clearTimeout(rt); rt = setTimeout(render, 60); }).observe(host);
  return { setView(v){ view = v; render(); }, render };
}

function segmented(container, onPick){
  const bs = [...container.querySelectorAll('button')];
  bs.forEach(b => b.addEventListener('click', () => { bs.forEach(x => x.setAttribute('aria-pressed', String(x === b))); onPick(b.dataset.view); }));
}

// ---------------------------------------------------------------- g and g-hat
function gWidget(){
  const D = window.SPDATA; if (!D) return;
  const shells = []; for (let n = 1; n <= 10; n++) shells.push({x: Math.sqrt(2 * n), label: n === 2 ? '2' : n === 8 ? '4' : '√' + (2 * n)});
  const ser = [
    {key: 'g', label: 'g', y: D.g, color: 'var(--s1)', on: true},
    {key: 'gh', label: 'ĝ', y: D.gh, color: 'var(--s2)', on: true},
    {key: 'P', label: 'P = (g+ĝ)/2, the +1 eigenfunction', y: D.P, color: 'var(--s3)', on: false},
    {key: 'Q', label: 'Q = (ĝ−g)/2, the −1 eigenfunction', y: D.Q, color: 'var(--s4)', on: false}];
  const caps = {
    overview: 'Both curves start at 1. \\(g\\) crosses zero at \\(\\sqrt2\\) and stays \\(\\le0\\) beyond it; \\(\\widehat g\\) touches zero there and stays \\(\\ge0\\). Beyond \\(r\\approx2\\) both are below \\(10^{-5}\\), so the remaining zeros are invisible at this scale.',
    tail: 'Each curve is multiplied by \\(r^{7/2}e^{2\\pi r}\\), which undoes the decay. For \\(r&gt;\\sqrt2\\) the curves oscillate between double zeros at every \\(\\sqrt{2n}\\): \\(g\\) never rises above 0 and \\(\\widehat g\\) never drops below 0. For large \\(r\\), \\(Q\\) is much larger than \\(P\\), so \\(g=P-Q\\) and \\(\\widehat g=P+Q\\) are nearly mirror images. Hover to see the unscaled values.'};
  const capEl = document.getElementById('g-cap');
  const ch = lineChart(document.getElementById('g-chart'), document.getElementById('g-legend'), {
    x: D.r, series: ser, xlabel: 'r = |x|', xname: 'r', aria: 'Plot of g and its Fourier transform against the radius',
    view: 'overview',
    views: {
      overview: {x0: 0, x1: 2.6, f: (x, y) => y, ylabel: '', vlines: shells},
      tail: {x0: 1.3, x1: 4.6, f: (x, y) => y * Math.pow(x, 3.5) * Math.exp(2 * Math.PI * x), ylabel: 'rescaled', vlines: shells, tipRaw: true}},
    onRender: v => { capEl.innerHTML = caps[v]; if (window.SPmath) window.SPmath(capEl); }
  });
  segmented(document.querySelector('#w-g .seg'), v => ch.setView(v));
  // table view
  const tb = document.createElement('table');
  tb.innerHTML = '<thead><tr><th>r</th><th>g(r)</th><th>ĝ(r)</th><th>P(r)</th><th>Q(r)</th></tr></thead>';
  const body = document.createElement('tbody');
  const rows = [0, 0.25, 0.5, 0.75, 1, 1.25, Math.SQRT2, 1.75, 2, 2.25, Math.sqrt(6), 2.75, Math.sqrt(8), 3.25, Math.sqrt(12), 4, 4.5];
  for (const r of rows){
    let i = 0, best = Infinity; D.r.forEach((x, k) => { const d = Math.abs(x - r); if (d < best){ best = d; i = k; } });
    const tr = document.createElement('tr');
    for (const v of [D.r[i], D.g[i], D.gh[i], D.P[i], D.Q[i]]){ const td = document.createElement('td'); td.textContent = fmt(v); tr.appendChild(td); }
    body.appendChild(tr);
  }
  tb.appendChild(body); document.getElementById('g-table').appendChild(tb);
  const note = document.createElement('p'); note.style.margin = '.3rem 0 0';
  note.textContent = 'Rows near √2, √6, √8, √12 use the nearest grid point (spacing 0.0025), so the values there are small but not exactly 0.';
  document.getElementById('g-table').appendChild(note);
}

// ---------------------------------------------------------------- A and B
function abWidget(){
  const D = window.SPDATA; if (!D) return;
  const ser = [
    {key: 'km', label: 'k₋(t)  (negative)', y: D.A.map(v => v * Math.PI / 2160), color: 'var(--s1)', on: true, views: ['lin', 'log']},
    {key: 'kp', label: 'k₊(t)  (positive)', y: D.B.map(v => v * Math.PI / 2160), color: 'var(--s2)', on: true, dash: '6 4', views: ['lin', 'log']},
    {key: 'fg', label: 'F(iy)/G(iy)', y: D.FG, color: 'var(--s2)', on: true, views: ['fg']},
    {key: 'lim', label: '18/π²', y: D.y.map(() => 18 / Math.PI ** 2), color: 'var(--muted)', on: true, dash: '5 4', views: ['fg']},
    {key: 'gap', label: '18/π² − F(iy)/G(iy)', y: D.gap, color: 'var(--s2)', on: true, views: ['gap']}];
  const caps = {
    lin: 'The line \\(t=1\\) is the fixed point of \\(t\\mapsto1/t\\), which exchanges the expansions at \\(t=0\\) (in powers of \\(e^{-\\pi/t}\\)) and at \\(t=\\infty\\) (in powers of \\(e^{-\\pi t}\\)). For large \\(t\\), \\(k_-\\approx-\\frac{e^{2\\pi t}}{30\\pi}\\) and \\(k_+\\approx4t-\\frac6\\pi\\) (§6.3).',
    fg: 'As \\(y\\to0\\), \\(F/G\\) rises to \\(\\frac{18}{\\pi^2}\\approx1.8238\\) (dashed). Below about \\(y=0.5\\) the two curves merge at this scale.',
    gap: 'The gap \\(\\frac{18}{\\pi^2}-F/G\\) on a log scale: positive throughout, though below \\(10^{-60}\\) at the left edge.',
    log: 'For small \\(t\\) both kernels have size about \\(\\frac{512}{3\\pi}t^2e^{-\\pi/t}\\), with opposite signs, so the two curves coincide (\\(k_+\\) is dashed). Neither changes sign anywhere.'};
  const capEl = document.getElementById('ab-cap');
  const ch = lineChart(document.getElementById('ab-chart'), document.getElementById('ab-legend'), {
    x: D.t, series: ser, xlabel: 't', xname: 't', aria: 'Plot of the kernels k₋ and k₊', view: 'lin',
    views: {
      lin: {x0: 0, x1: 1.6, y0: -23.5, y1: 6.6, f: (x, y) => y, ylabel: 'k(t)', vlines: [{x: 1, label: 't = 1'}]},
      log: {x0: 0.05, x1: 3, f: (x, y) => Math.log10(Math.abs(y)), ylabel: 'log₁₀ |k(t)|', vlines: [{x: 1, label: 't = 1'}], tipRaw: true},
      fg: {x: D.y, x0: 0, x1: 3, y0: 0, y1: 2, f: (x, y) => y, ylabel: 'F/G', xlabel: 'y', xname: 'y'},
      gap: {x: D.y, x0: 0.04, x1: 1.5, f: (x, y) => Math.log10(y), ylabel: 'log₁₀(18/π² − F/G)', xlabel: 'y', xname: 'y', tipRaw: true}},
    onRender: v => { if (capEl){ capEl.innerHTML = caps[v]; if (window.SPmath) window.SPmath(capEl); } }
  });
  segmented(document.querySelector('#w-ab .seg'), v => ch.setView(v));
}

// ---------------------------------------------------------------- fundamental domain explorer
function fdWidget(){
  const cv = document.getElementById('fd-canvas'), out = document.getElementById('fd-out');
  const X0 = -1.75, X1 = 1.75, Y0 = 0, Y1 = 2.1;
  let path = null, img = null, W = 0, H = 0, dpr = 1;
  function reduce(x, y){
    const pts = [[x, y]], ops = [];
    for (let it = 0; it < 200; it++){
      const n = Math.round(x);
      if (n !== 0){ x -= n; ops.push(['T', -n]); pts.push([x, y]); }
      const r2 = x * x + y * y;
      if (r2 < 1 - 1e-12){ x = -x / r2; y = y / r2; ops.push(['S']); pts.push([x, y]); }
      else break;
    }
    return {pts, ops, x, y};
  }
  function paintTiles(){
    const ctx = cv.getContext('2d');
    const im = ctx.createImageData(cv.width, cv.height), d = im.data;
    const hex = h => { h = h.replace('#', ''); return [parseInt(h.slice(0, 2), 16), parseInt(h.slice(2, 4), 16), parseInt(h.slice(4, 6), 16)]; };
    const A = hex(css('--tile-a')), B = hex(css('--tile-b')), G = hex(css('--axis'));
    for (let py = 0; py < cv.height; py++){
      const y0 = Y1 - (py + 0.5) / cv.height * (Y1 - Y0);
      for (let px = 0; px < cv.width; px++){
        let x = X0 + (px + 0.5) / cv.width * (X1 - X0), y = y0, c = G;
        if (y > 0.004){
          let it = 0;
          for (; it < 60; it++){ x -= Math.round(x); const r2 = x * x + y * y; if (r2 < 1){ x = -x / r2; y = y / r2; } else break; }
          if (it < 60) c = x < 0 ? A : B;
        }
        const k = 4 * (py * cv.width + px); d[k] = c[0]; d[k + 1] = c[1]; d[k + 2] = c[2]; d[k + 3] = 255;
      }
    }
    img = im;
  }
  function draw(){
    const ctx = cv.getContext('2d');
    ctx.putImageData(img, 0, 0);
    ctx.save(); ctx.scale(dpr, dpr);
    const X = x => (x - X0) / (X1 - X0) * W, Y = y => (Y1 - y) / (Y1 - Y0) * H, s = W / (X1 - X0);
    // fundamental domain: wash + outline
    ctx.beginPath(); ctx.moveTo(X(-0.5), Y(Y1)); ctx.lineTo(X(-0.5), Y(Math.sqrt(3) / 2));
    ctx.arc(X(0), Y(0), s, -2 * Math.PI / 3, -Math.PI / 3, false);
    ctx.lineTo(X(0.5), Y(Y1)); ctx.closePath();
    ctx.fillStyle = css('--fd'); ctx.fill(); ctx.strokeStyle = css('--s1'); ctx.lineWidth = 2; ctx.stroke();
    // special points and axis labels
    ctx.font = '12px ' + css('--sans'); ctx.fillStyle = css('--ink2'); ctx.textAlign = 'center';
    for (const [x, y, l, al, dx] of [[0, 1, 'i', 'center', 0], [-0.5, Math.sqrt(3) / 2, 'ρ', 'right', -6], [0.5, Math.sqrt(3) / 2, 'ρ+1', 'left', 6]]){   // ρ, ρ+1 beside the vertical sides, not on them
      ctx.beginPath(); ctx.arc(X(x), Y(y), 3, 0, 2 * Math.PI); ctx.fill(); ctx.textAlign = al; ctx.fillText(l, X(x) + dx, Y(y) - 7);
    }
    ctx.textAlign = 'center';
    ctx.fillStyle = css('--surface'); ctx.globalAlpha = 0.85; ctx.fillRect(0, H - 17, W, 17); ctx.globalAlpha = 1;
    ctx.fillStyle = css('--muted');
    for (const t of [-1.5, -1, -0.5, 0, 0.5, 1, 1.5]) ctx.fillText(String(t).replace('-', '−'), X(t), H - 5);
    ctx.fillText('𝓕', X(0), Y(1.55));
    // reduction path
    if (path){
      const P = path.pts;
      ctx.strokeStyle = css('--s2'); ctx.lineWidth = 2; ctx.lineJoin = 'round';
      ctx.beginPath(); P.forEach(([x, y], k) => { const yy = Math.min(y, Y1 * 3); k ? ctx.lineTo(X(x), Y(yy)) : ctx.moveTo(X(x), Y(yy)); }); ctx.stroke();
      for (let k = 0; k + 1 < P.length; k++){   // arrowhead at the middle of each step
        const ax = X(P[k][0]), ay = Y(Math.min(P[k][1], Y1 * 3)), bx = X(P[k + 1][0]), by = Y(Math.min(P[k + 1][1], Y1 * 3));
        const L = Math.hypot(bx - ax, by - ay); if (L < 14) continue;
        const ux = (bx - ax) / L, uy = (by - ay) / L, mx = (ax + bx) / 2, my = (ay + by) / 2;
        ctx.beginPath(); ctx.moveTo(mx + 6 * ux, my + 6 * uy); ctx.lineTo(mx - 5 * ux + 4 * uy, my - 5 * uy - 4 * ux); ctx.lineTo(mx - 5 * ux - 4 * uy, my - 5 * uy + 4 * ux); ctx.closePath();
        ctx.fillStyle = css('--s2'); ctx.fill();
      }
      P.forEach(([x, y], k) => {
        const end = k === P.length - 1, start = k === 0;
        ctx.beginPath(); ctx.arc(X(x), Y(y), start || end ? 5 : 3.5, 0, 2 * Math.PI);
        ctx.fillStyle = start ? css('--surface') : css('--s2'); ctx.fill(); ctx.lineWidth = 2; ctx.strokeStyle = start ? css('--s2') : css('--surface'); ctx.stroke();
      });
      ctx.font = 'italic 13px ' + css('--sans'); ctx.fillStyle = css('--ink'); ctx.textAlign = 'left';
      const [sx, sy] = P[0], [ex, ey] = P[P.length - 1];
      ctx.fillText('z', X(sx) + 8, Y(Math.min(sy, Y1 * 3)) - 6); ctx.fillText('w', X(ex) + 8, Y(ey) - 6);
    }
    ctx.restore();
  }
  function describe(z0){
    const r = reduce(z0[0], z0[1]); path = r;
    let M = [[1, 0], [0, 1]]; const words = [];
    const mul = (A, B) => [[A[0][0] * B[0][0] + A[0][1] * B[1][0], A[0][0] * B[0][1] + A[0][1] * B[1][1]], [A[1][0] * B[0][0] + A[1][1] * B[1][0], A[1][0] * B[0][1] + A[1][1] * B[1][1]]];
    for (const op of r.ops){
      if (op[0] === 'T'){ M = mul([[1, op[1]], [0, 1]], M); words.push('T' + (op[1] === 1 ? '' : sup(String(op[1])))); }
      else { M = mul([[0, -1], [1, 0]], M); words.push('S'); }
    }
    if (M[1][0] < 0 || (M[1][0] === 0 && M[1][1] < 0)) M = M.map(row => row.map(v => -v));
    const zs = (x, y) => x.toFixed(3).replace('-', '−') + (y >= 0 ? ' + ' : ' − ') + Math.abs(y).toFixed(3) + 'i';
    const nS = r.ops.filter(o => o[0] === 'S').length;
    out.replaceChildren();
    const p1 = document.createElement('div');
    p1.textContent = 'z = ' + zs(z0[0], z0[1]) + '   →   ' + (words.length ? words.join(', then ') : '(already in 𝓕)') + '   →   w = ' + zs(r.x, r.y);
    const p2 = document.createElement('div'); p2.style.color = 'var(--ink2)';
    p2.innerHTML = 'So \\(w=\\gamma z\\) with \\(\\gamma=\\begin{pmatrix}' + M[0][0] + '&amp;' + M[0][1] + '\\\\' + M[1][0] + '&amp;' + M[1][1] + '\\end{pmatrix}\\in\\mathrm{SL}_2(\\mathbb Z)\\). ' +
      nS + ' inversion' + (nS === 1 ? '' : 's') + '; Im z went from ' + z0[1].toFixed(4) + ' to ' + r.y.toFixed(4) + '.';
    out.append(p1, p2); if (window.SPmath) window.SPmath(p2);
    draw();
  }
  let last = [1.493, 0.21];
  function setup(){
    W = cv.clientWidth || 600; H = Math.round(W * (Y1 - Y0) / (X1 - X0)); dpr = Math.min(2, window.devicePixelRatio || 1);
    cv.style.height = H + 'px'; cv.width = Math.round(W * dpr); cv.height = Math.round(H * dpr);
    paintTiles(); describe(last);
  }
  cv.addEventListener('click', e => {
    const b = cv.getBoundingClientRect();
    const x = X0 + (e.clientX - b.left) / b.width * (X1 - X0), y = Y1 - (e.clientY - b.top) / b.height * (Y1 - Y0);
    if (y <= 0.004) return; last = [x, y]; describe(last);
  });
  setup();
  let rt = null, lastW = cv.clientWidth; new ResizeObserver(() => { if (cv.clientWidth === lastW) return; lastW = cv.clientWidth; clearTimeout(rt); rt = setTimeout(setup, 80); }).observe(cv);
  document.addEventListener('themechange', () => { if (W) { paintTiles(); draw(); } });
}

// ---------------------------------------------------------------- E8 brute-force count
function e8Widget(){
  const sel = document.getElementById('e8-max'), go = document.getElementById('e8-go'), tbody = document.querySelector('#e8-table tbody'), tm = document.getElementById('e8-time');
  function count(maxNorm){
    const c = new Array(maxNorm / 2 + 1).fill(0);
    const m = Math.floor(Math.sqrt(maxNorm));
    (function rec(i, nrm, sum){
      if (i === 8){ if ((sum & 1) === 0) c[nrm / 2]++; return; }
      for (let v = -m; v <= m; v++){ const nn = nrm + v * v; if (nn <= maxNorm) rec(i + 1, nn, sum + v); }
    })(0, 0, 0);
    const L = 4 * maxNorm, M = Math.floor(Math.sqrt(L));     // doubled coordinates y = 2x, all odd
    (function rec(i, n2, sum){
      if (i === 8){ if (((sum % 4) + 4) % 4 === 0) c[n2 / 8]++; return; }
      for (let y = -M; y <= M; y++){ if ((y & 1) === 0) continue; const nn = n2 + y * y; if (nn + (7 - i) <= L) rec(i + 1, nn, sum + y); }
    })(0, 0, 0);
    return c;
  }
  const sigma3 = n => { let s = 0; for (let d = 1; d <= n; d++) if (n % d === 0) s += d * d * d; return s; };
  function run(){
    const maxNorm = +sel.value, t0 = performance.now(), c = count(maxNorm), dt = performance.now() - t0;
    tbody.replaceChildren();
    for (let k = 1; k <= maxNorm / 2; k++){
      const tr = document.createElement('tr'), pred = 240 * sigma3(k);
      for (const v of [k, 2 * k, c[k].toLocaleString('en'), pred.toLocaleString('en'), c[k] === pred ? '✓' : '✗']){ const td = document.createElement('td'); td.textContent = v; tr.appendChild(td); }
      tbody.appendChild(tr);
    }
    tm.textContent = 'enumerated in ' + dt.toFixed(0) + ' ms';
  }
  go.addEventListener('click', run); sel.addEventListener('change', run); run();
}


// ---------------------------------------------------------------- the coordinate q = e^{2 pi i z}
function qWidget(){
  const L = document.getElementById('q-left'), R = document.getElementById('q-right'), out = document.getElementById('q-out');
  if (!L || !R) return;
  const W = 300, H = 250, x0 = -0.6, x1 = 1.6, yMax = 0.72, pad = 16, bot = 24;
  const X = x => pad + (x - x0) / (x1 - x0) * (W - 2 * pad), Y = y => H - bot - y / yMax * (H - bot - 14);
  const cx = W / 2, cy = 112, Rad = 100;
  const Q = (x, y) => { const r = Rad * Math.exp(-2 * Math.PI * y), a = 2 * Math.PI * x; return [cx + r * Math.cos(a), cy - r * Math.sin(a)]; };
  const heights = [[0.05, '--s1'], [0.1, '--s2'], [0.2, '--s3'], [0.4, '--s4']];
  const txt = (parent, x, y, s, anchor = 'middle') => { const t = el('text', {x, y, 'text-anchor': anchor}, parent); t.textContent = s; return t; };
  for (const sv of [L, R]){ sv.setAttribute('viewBox', `0 0 ${W} ${H}`); }
  // left panel: the strip 0 <= Re z < 1, vertical lines every 1/4, horizontal lines at four heights
  el('rect', {x: X(0), y: Y(yMax), width: X(1) - X(0), height: Y(0) - Y(yMax), style: 'fill:var(--fd)'}, L);
  for (let x = -0.5; x <= 1.5 + 1e-9; x += 0.25){
    const edge = Math.abs(x) < 1e-9 || Math.abs(x - 1) < 1e-9;
    el('line', {x1: X(x), x2: X(x), y1: Y(0), y2: Y(yMax), style: edge ? 'stroke:var(--ink2);stroke-width:1.6' : 'stroke:var(--axis);stroke-width:1'}, L);
  }
  for (const [y, c] of heights) el('line', {x1: X(x0), x2: X(x1), y1: Y(y), y2: Y(y), style: `stroke:var(${c});stroke-width:2.2`}, L);
  el('line', {x1: X(x0), x2: X(x1), y1: Y(0), y2: Y(0), style: 'stroke:var(--ink2);stroke-width:1'}, L);
  txt(L, X(0), H - 8, '0'); txt(L, X(1), H - 8, '1'); txt(L, X(-0.5), H - 8, '−½'); txt(L, X(1.5), H - 8, '3/2');
  txt(L, X(0.5), Y(yMax) + 12, 'Im z → ∞ (the cusp)');
  // right panel: unit circle, rays at angles 0, 90, 180, 270 degrees, circles |q| = e^{-2 pi y}
  el('circle', {cx, cy, r: Rad, style: 'fill:var(--fd);stroke:var(--ink2);stroke-width:1.2'}, R);
  for (const x of [0.25, 0.5, 0.75]){ const [ex, ey] = Q(x, 0); el('line', {x1: cx, y1: cy, x2: ex, y2: ey, style: 'stroke:var(--axis)'}, R); }
  { const [ex, ey] = Q(0, 0); el('line', {x1: cx, y1: cy, x2: ex, y2: ey, style: 'stroke:var(--ink2);stroke-width:1.6'}, R); }
  for (const [y, c] of heights) el('circle', {cx, cy, r: Rad * Math.exp(-2 * Math.PI * y), style: `fill:none;stroke:var(${c});stroke-width:2.2`}, R);
  el('circle', {cx, cy, r: 3.5, style: 'fill:var(--surface);stroke:var(--ink);stroke-width:1.4'}, R);
  txt(R, cx, cy + Rad + 22, 'centre q = 0: the cusp');
  // markers
  const zs = [-1, 0, 1].map(k => el('circle', {r: k ? 4 : 5, style: k ? 'fill:var(--surface);stroke:var(--ink);stroke-width:2' : 'fill:var(--ink);stroke:var(--surface);stroke-width:1.5'}, L));
  const qd = el('circle', {r: 5, style: 'fill:var(--ink);stroke:var(--surface);stroke-width:1.5'}, R);
  let z = [0.45, 0.15];
  function update(){
    const [x, y] = z;
    zs.forEach((c, i) => { const xx = x + i - 1, vis = xx >= x0 && xx <= x1; c.setAttribute('cx', X(xx)); c.setAttribute('cy', Y(y)); c.setAttribute('visibility', vis ? 'visible' : 'hidden'); });
    const [qx, qy] = Q(x, y); qd.setAttribute('cx', qx); qd.setAttribute('cy', qy);
    const r = Math.exp(-2 * Math.PI * y), deg = ((x % 1) + 1) % 1 * 360;
    out.innerHTML = '\\(z=' + x.toFixed(3) + '+' + y.toFixed(3) + 'i\\): \\(|q|=e^{-2\\pi\\cdot' + y.toFixed(3) + '}=' + r.toFixed(4) +
      '\\) and \\(\\arg q=2\\pi\\cdot' + x.toFixed(3) + '\\equiv' + deg.toFixed(1) + '^\\circ\\). The translates \\(z\\pm1\\) give the same \\(q\\).';
    if (window.SPmath) window.SPmath(out);
  }
  const pick = e => {
    const b = L.getBoundingClientRect(), px = (e.clientX - b.left) / b.width * W, py = (e.clientY - b.top) / b.height * H;
    const x = x0 + (px - pad) / (W - 2 * pad) * (x1 - x0), y = (H - bot - py) / (H - bot - 14) * yMax;
    if (y > 0.012 && y <= yMax && x >= x0 && x <= x1){ z = [x, y]; update(); }
  };
  L.addEventListener('pointermove', pick); L.addEventListener('pointerdown', pick);
  update();
}

// ---------------------------------------------------------------- Gaussians with complex width (§5.1)
function gzWidget(){
  const L = document.getElementById('gz-left'), R = document.getElementById('gz-right'), out = document.getElementById('gz-out'), tbox = document.getElementById('gz-t');
  if (!L || !R) return;
  const W = 300, H = 250;
  const txt = (parent, x, y, s, anchor = 'middle') => { const t = el('text', {x, y, 'text-anchor': anchor}, parent); t.textContent = s; return t; };
  for (const sv of [L, R]) sv.setAttribute('viewBox', `0 0 ${W} ${H}`);
  // left panel: the half-plane to scale, -2 <= Re z <= 2
  const pad = 14, bot = 22, u = (W - 2 * pad) / 4, yTop = (H - bot - 8) / u;
  const X = x => W / 2 + x * u, Y = y => H - bot - y * u;
  el('line', {x1: X(-2.1), x2: X(2.1), y1: Y(0), y2: Y(0), style: 'stroke:var(--ink2);stroke-width:1'}, L);
  el('line', {x1: X(0), x2: X(0), y1: Y(0), y2: Y(yTop), style: 'stroke:var(--axis);stroke-width:1'}, L);
  el('path', {d: `M ${X(-1)} ${Y(0)} A ${u} ${u} 0 0 1 ${X(1)} ${Y(0)}`, style: 'fill:none;stroke:var(--axis);stroke-width:1.2;stroke-dasharray:4 4'}, L);
  for (const t of [-2, -1, 0, 1, 2]) txt(L, X(t), H - 6, String(t).replace('-', '−'));
  txt(L, X(0.74) + 4, Y(0.74) - 4, '|z| = 1', 'start');
  const dot = (fill, stroke) => el('circle', {r: 5, style: `fill:${fill};stroke:${stroke};stroke-width:2`}, L);
  const tDot = dot('var(--surface)', 'var(--s3)'), wDot = dot('var(--surface)', 'var(--s2)'), zDot = dot('var(--ink)', 'var(--surface)');
  const zLab = txt(L, 0, 0, 'z', 'start'), wLab = txt(L, 0, 0, '−1/z', 'start'), tLab = txt(L, 0, 0, 'z+1', 'start');
  for (const t of [zLab, wLab, tLab]) t.setAttribute('style', 'font-style:italic;fill:var(--ink)');
  // right panel: G_z above, its Fourier transform z^-4 G_{-1/z} below, for 0 <= r <= 3
  const ml = 34, mr = 8, r1 = 3, N = 600, areas = [{t: 8, b: 106}, {t: 124, b: 222}];
  const RX = r => ml + r / r1 * (W - ml - mr);
  const ticks = [1, 2, 3, 4].map(n => Math.sqrt(2 * n));
  const scaleLabs = [];
  areas.forEach((A, k) => {
    el('rect', {x: ml, y: A.t, width: W - ml - mr, height: A.b - A.t, style: 'fill:none;stroke:var(--line)'}, R);
    el('line', {x1: ml, x2: W - mr, y1: (A.t + A.b) / 2, y2: (A.t + A.b) / 2, style: 'stroke:var(--axis)'}, R);
    for (const r of ticks) el('line', {x1: RX(r), x2: RX(r), y1: A.b - 6, y2: A.b, style: 'stroke:var(--ink2);stroke-width:1.2'}, R);
    scaleLabs.push([txt(R, ml - 4, A.t + 9, '', 'end'), txt(R, ml - 4, A.b - 2, '', 'end')]);
    const lab = el('text', {x: W - mr - 4, y: A.t + 13, 'text-anchor': 'end', style: 'fill:var(--ink)'}, R);
    lab.textContent = k ? 'transform  z⁻⁴𝒢' : '𝒢';
    const sb = el('tspan', {'baseline-shift': 'sub', 'font-size': '9px'}, lab); sb.textContent = k ? '−1/z' : 'z';
  });
  for (const r of [0, 1, 2, 3]) txt(R, RX(r), H - 9, String(r));
  const path = (style, parent = R) => el('path', {style: 'fill:none;' + style}, parent);
  const curves = areas.map((A, k) => {
    const c = k ? 'var(--s2)' : 'var(--s1)';
    return {env: path('stroke:var(--muted);stroke-width:1'), tre: k ? null : path('stroke:var(--s3);stroke-width:1.4'),
            re: path(`stroke:${c};stroke-width:1.8`), im: path(`stroke:${c};stroke-width:1.4;stroke-dasharray:4 3`)};
  });
  // c(r) = s * exp(pi i r^2 (x + i y)) with a complex scale s = [sr, si]
  function trace(A, M, x, y, sr, si){
    const mid = (A.t + A.b) / 2, half = (A.b - A.t) / 2 * 0.9, YY = v => (mid - v / M * half).toFixed(1);
    let re = '', im = '', envU = '', envD = '';
    for (let i = 0; i <= N; i++){
      const r = i / N * r1, a = Math.PI * r * r, e = Math.exp(-a * y), c = Math.cos(a * x) * e, s = Math.sin(a * x) * e;
      const vr = sr * c - si * s, vi = sr * s + si * c, md = Math.hypot(vr, vi), px = RX(r).toFixed(1), op = i ? 'L' : 'M';
      re += op + px + ' ' + YY(vr); im += op + px + ' ' + YY(vi); envU += op + px + ' ' + YY(md); envD += op + px + ' ' + YY(-md);
    }
    return {re, im, env: envU + envD};
  }
  let z = [0.3, 0.5];
  function place(c, lab, x, y){
    const inside = Math.abs(x) <= 2.1 && y <= yTop;
    c.setAttribute('cx', X(Math.max(-2.1, Math.min(2.1, x)))); c.setAttribute('cy', Y(Math.min(y, yTop)));
    lab.setAttribute('x', X(Math.max(-2.1, Math.min(2.1, x))) + (x > 1.6 ? -8 : 8)); lab.setAttribute('y', Y(Math.min(y, yTop)) + (y > yTop - 0.3 ? 14 : -7));
    lab.setAttribute('text-anchor', x > 1.6 ? 'end' : 'start');
    c.style.opacity = inside ? 1 : 0.45;
  }
  function update(){
    const [x, y] = z, n2 = x * x + y * y, wx = -x / n2, wy = y / n2;
    const showT = tbox && tbox.checked;
    place(zDot, zLab, x, y); place(wDot, wLab, wx, wy); place(tDot, tLab, x + 1, y);
    tDot.setAttribute('visibility', showT ? 'visible' : 'hidden'); tLab.setAttribute('visibility', showT ? 'visible' : 'hidden');
    const top = trace(areas[0], 1, x, y, 1, 0);
    const M = Math.pow(n2, -2), th = -4 * Math.atan2(y, x);
    const low = trace(areas[1], M, wx, wy, M * Math.cos(th), M * Math.sin(th));
    [top, low].forEach((T, k) => { curves[k].re.setAttribute('d', T.re); curves[k].im.setAttribute('d', T.im); curves[k].env.setAttribute('d', T.env); });
    curves[0].tre.setAttribute('d', showT ? trace(areas[0], 1, x + 1, y, 1, 0).re : '');
    const lab = v => (+v.toPrecision(3)).toString();
    scaleLabs[0][0].textContent = '1'; scaleLabs[0][1].textContent = '−1';
    scaleLabs[1][0].textContent = lab(M); scaleLabs[1][1].textContent = '−' + lab(M);
    const zs = (a, b) => a.toFixed(3) + (b >= 0 ? '+' : '-') + Math.abs(b).toFixed(3) + 'i';
    out.innerHTML = '\\(z=' + zs(x, y) + '\\), \\(-1/z=' + zs(wx, wy) + '\\). Widths: \\(\\operatorname{Im}z=' + y.toFixed(3) +
      '\\) and \\(\\operatorname{Im}(-1/z)=\\operatorname{Im}z/|z|^2=' + wy.toFixed(3) + '\\). The lower plot is scaled by \\(|z|^{-4}=' + lab(M) + '\\).';
    if (window.SPmath) window.SPmath(out);
  }
  function set(x, y){
    x = Math.max(-2, Math.min(2, x)); y = Math.max(0.15, Math.min(yTop, y));
    const r = Math.hypot(x, y); if (r < 0.3){ x *= 0.3 / r; y *= 0.3 / r; }
    z = [x, y]; update();
  }
  const pick = e => {
    const b = L.getBoundingClientRect(), px = (e.clientX - b.left) / b.width * W, py = (e.clientY - b.top) / b.height * H;
    const x = (px - W / 2) / u, y = (H - bot - py) / u;
    if (y > 0.05 && y <= yTop && Math.abs(x) <= 2.05) set(x, y);
  };
  L.addEventListener('pointermove', pick); L.addEventListener('pointerdown', pick);
  L.addEventListener('keydown', e => {
    const d = {ArrowLeft: [-0.05, 0], ArrowRight: [0.05, 0], ArrowUp: [0, 0.05], ArrowDown: [0, -0.05]}[e.key];
    if (d){ e.preventDefault(); set(z[0] + d[0], z[1] + d[1]); }
  });
  if (tbox) tbox.addEventListener('change', update);
  update();
}

// ---------------------------------------------------------------- the contour figure of §5.3, interactive
function contourWidget(){
  const fig = document.getElementById('w-contour'), out = document.getElementById('contour-out');
  if (!fig) return;
  const svg = fig.querySelector('svg'), O = [280, 290], u = 130, yMax = 275 / 130;
  const X = x => O[0] + x * u, Y = y => O[1] - y * u;
  const name = {L: 'the arc from \\(-1\\) to \\(i\\)', R: 'the arc from \\(1\\) to \\(i\\)', seg: 'the segment from \\(0\\) to \\(i\\)', ray: 'the shared ray from \\(i\\) upward'};
  const partner = {L: 'R', R: 'L', seg: 'ray', ray: 'seg'};
  const els = {}; svg.querySelectorAll('[data-path]').forEach(p => { els[p.dataset.path] = p; });
  const zDot = el('circle', {r: 5.5, style: 'fill:var(--ink);stroke:var(--surface);stroke-width:2', visibility: 'hidden'}, svg);
  const wDot = el('circle', {r: 5.5, style: 'fill:var(--surface);stroke:var(--s2);stroke-width:2.5', visibility: 'hidden'}, svg);
  // nearest point of each path to (x, y), and its parameter
  const onPath = {
    L: (x, y) => { const t = Math.max(Math.PI / 2, Math.min(Math.PI, Math.atan2(Math.max(y, 0), x))); return [Math.cos(t), Math.sin(t)]; },
    R: (x, y) => { const t = Math.max(0, Math.min(Math.PI / 2, Math.atan2(Math.max(y, 0), x))); return [Math.cos(t), Math.sin(t)]; },
    seg: (x, y) => [0, Math.max(0.05, Math.min(1, y))],
    ray: (x, y) => [0, Math.max(1, Math.min(yMax, y))],
  };
  let cur = null;   // [path, x, y]
  const zs = (a, b) => (Math.abs(a) < 5e-4 ? '0' : a.toFixed(3)) + (b >= 0 ? '+' : '-') + Math.abs(b).toFixed(3) + 'i';
  function show(p, x, y){
    cur = [p, x, y];
    const n2 = x * x + y * y, wx = -x / n2, wy = y / n2, q = partner[p];
    zDot.setAttribute('cx', X(x)); zDot.setAttribute('cy', Y(y)); zDot.setAttribute('visibility', 'visible');
    wDot.setAttribute('cx', X(wx)); wDot.setAttribute('cy', Y(Math.min(wy, yMax))); wDot.setAttribute('visibility', 'visible');
    for (const k in els) els[k].classList.toggle('hot', k === p || k === q);
    out.innerHTML = '\\(z=' + zs(x, y) + '\\) on ' + name[p] + '; \\(-1/z=' + zs(wx, wy) + '\\) on ' + name[q] + (wy > yMax ? ', above the figure' : '') + '.';
    if (window.SPmath) window.SPmath(out);
  }
  function hide(){ cur = null; zDot.setAttribute('visibility', 'hidden'); wDot.setAttribute('visibility', 'hidden'); for (const k in els) els[k].classList.remove('hot'); }
  svg.addEventListener('pointermove', e => {
    const b = svg.getBoundingClientRect(), sc = 560 / b.width, px = (e.clientX - b.left) * sc, py = (e.clientY - b.top) * sc;
    const x = (px - O[0]) / u, y = (O[1] - py) / u;
    let best = null;
    for (const p in onPath){
      const [qx, qy] = onPath[p](x, y), d = Math.hypot(X(qx) - px, Y(qy) - py);
      if (!best || d < best[0]) best = [d, p, qx, qy];
    }
    if (best[0] < 30) show(best[1], best[2], best[3]); else hide();
  });
  svg.addEventListener('pointerleave', hide);
  // keyboard: left/right choose the path, up/down move along it
  const order = ['L', 'seg', 'R', 'ray'], start = {L: [-0.707, 0.707], seg: [0, 0.5], R: [0.707, 0.707], ray: [0, 1.6]};
  svg.addEventListener('keydown', e => {
    if (e.key === 'Escape'){ hide(); return; }
    if (!['ArrowLeft', 'ArrowRight', 'ArrowUp', 'ArrowDown'].includes(e.key)) return;
    e.preventDefault();
    if (!cur || e.key === 'ArrowLeft' || e.key === 'ArrowRight'){
      const i = cur ? (order.indexOf(cur[0]) + (e.key === 'ArrowLeft' ? 3 : 1)) % 4 : 0, p = order[i];
      show(p, ...start[p]); return;
    }
    const [p, x, y] = cur, s = e.key === 'ArrowUp' ? 1 : -1;
    if (p === 'L' || p === 'R'){
      const t = Math.atan2(y, x) + (p === 'L' ? -s : s) * 0.05;   // up = towards i
      show(p, ...onPath[p](Math.cos(t), Math.sin(t)));
    } else show(p, ...onPath[p](0, y + s * 0.05));
  });
}

document.addEventListener('DOMContentLoaded', () => {
  for (const f of [fdWidget, qWidget, e8Widget, gzWidget, contourWidget, gWidget, abWidget]){
    try { f(); } catch (e) { const b = document.getElementById('banner'); b.hidden = false; const d = document.createElement('div'); d.textContent = 'Widget error: ' + e.message; b.appendChild(d); }
  }
  // ?click=SEL|SEL clicks elements after load (used for screenshots of non-default views)
  (new URLSearchParams(location.search).get('click') || '').split('|').filter(Boolean).forEach(sel => { const e = document.querySelector(sel); if (e) e.click(); });
});
})();
