(function(){
'use strict';
const main = document.getElementById('main');
const cardsEl = document.getElementById('cards');
const pins = document.getElementById('pins');
const pop = document.getElementById('pop');
const banner = document.getElementById('banner');
const KX = {
  delimiters:[{left:'\\[',right:'\\]',display:true},{left:'\\(',right:'\\)',display:false}],
  throwOnError:false
};
let pinned = [];
const LINK = '[data-term],[data-ref]';

// ---------- cross-references: "Corollary 7", "§5.2", "(V37)", "(V65–V69)" become links ----------
const refIds = new Map();
function collectRefs(){
  main.querySelectorAll('.box[id] .hd').forEach(h => {
    const m = h.textContent.trim().match(/^(Theorem|Proposition|Corollary|Lemma)\s+(\d+(?:\.\d+)?)/);
    if (m) refIds.set(m[1] + ' ' + m[2], h.closest('.box').id);
  });
  main.querySelectorAll('h2, h3').forEach(h => {
    const n = h.querySelector('.n'), host = h.tagName === 'H2' ? h.closest('section') : h;
    if (n && host && host.id) refIds.set('§' + n.textContent.trim(), host.id);
  });
  main.querySelectorAll('[data-v]').forEach((e, i) => { if (!e.id) e.id = 'eq-v' + i; e.dataset.v.split(/\s+/).forEach(v => refIds.set('V' + v, e.id)); });
}
const REF = /(Theorem|Proposition|Corollary|Lemma)\s+(\d+(?:\.\d+)?)|§\s?(\d+(?:\.\d+)?)|\(V(\d+)(?:[–-]V?(\d+))?\)/g;
function linkify(root){
  const test = new RegExp(REF.source);
  const walker = document.createTreeWalker(root, NodeFilter.SHOW_TEXT, { acceptNode(n){
    const p = n.parentElement;
    if (!p || p.closest('a, .katex, .hd, h1, h2, h3, h4, script, style, .chips, button, label, select, option, .tip, .w-sub canvas')) return NodeFilter.FILTER_REJECT;
    return test.test(n.data) ? NodeFilter.FILTER_ACCEPT : NodeFilter.FILTER_REJECT; } });
  const nodes = []; for (let n = walker.nextNode(); n; n = walker.nextNode()) nodes.push(n);
  for (const n of nodes){
    const text = n.data, frag = document.createDocumentFragment(); let last = 0, m, changed = false;
    REF.lastIndex = 0;
    while ((m = REF.exec(text))){
      const after = text.slice(m.index + m[0].length, m.index + m[0].length + 24);
      if (/^\s+(of (their|the) paper|there\b)/.test(after)) continue;      // references into other papers
      let a = null;
      if (m[1] || m[4]){
        let id = refIds.get(m[1] ? m[1] + ' ' + m[2] : 'V' + m[4]);
        for (let v = +m[4] + 1; m[5] && !id && v <= +m[5]; v++) id = refIds.get('V' + v);   // a range (Vn–Vm): first displayed member
        if (id){ a = document.createElement('a'); a.className = 'xref'; a.dataset.ref = id; a.href = '#' + id; }
        else if (m[4] && document.getElementById('card-src-V')){ a = document.createElement('a'); a.className = 'xref'; a.dataset.term = 'src-V'; a.tabIndex = 0; }
      } else {
        const id = refIds.get('§' + m[3]);
        if (id){ a = document.createElement('a'); a.className = 'secref'; a.href = '#' + id; }
      }
      if (!a) continue;
      frag.append(text.slice(last, m.index)); a.textContent = m[0]; frag.append(a); last = m.index + m[0].length; changed = true;
    }
    if (changed){ frag.append(text.slice(last)); n.replaceWith(frag); }
  }
}

function report(msg){ banner.hidden = false; const d = document.createElement('div'); d.textContent = msg; banner.appendChild(d); }
window.addEventListener('error', e => report('Script error: ' + e.message));
function math(el){ if (window.renderMathInElement){ window.renderMathInElement(el, KX); glue(el); } }
// Keep short inline formulas together with adjacent punctuation, so a lone "." or "," never starts a line.
// Only formulas that fit the narrowest column (about 220px) are glued, or a nowrap group could widen the page.
// Widths are measured in one pass before any wrapping; formulas not laid out (closed proofs, cards built off-page)
// fall back to a length test, ignoring KaTeX's zero-width characters.
function glue(root){
  const ks = [...root.querySelectorAll('.katex')].filter(k => !k.closest('.katex-display') && !k.closest('.nobr'));
  const wd = ks.map(k => [...k.getClientRects()].reduce((a, r) => a + r.width, 0));   // summed: KaTeX may break a formula after a relation
  ks.forEach((k, i) => {
    const html = k.querySelector('.katex-html'); if (!html) return;
    if (wd[i] ? wd[i] > 220 : html.textContent.replace(/[\u200b\u2061]/g, '').length > 16) return;
    // auto-render wraps each formula in a bare <span>; work with that wrapper if present
    const par = k.parentElement;
    const host = (par && par.tagName === 'SPAN' && !par.className && par.childNodes.length === 1) ? par : k;
    const nx = host.nextSibling, pv = host.previousSibling;
    const tm = nx && nx.nodeType === 3 ? nx.data.match(/^[.,;:!?)\]’”]+/) : null;
    const lm = pv && pv.nodeType === 3 ? pv.data.match(/[(\[“‘]$/) : null;
    if (!tm && !lm) return;
    const w = document.createElement('span'); w.className = 'nobr'; host.before(w);
    if (lm){ pv.data = pv.data.slice(0, -lm[0].length); w.appendChild(document.createTextNode(lm[0])); if (!pv.data) pv.remove(); }
    w.appendChild(host);
    if (tm){ nx.data = nx.data.slice(tm[0].length); w.appendChild(document.createTextNode(tm[0])); if (!nx.data) nx.remove(); }   // an empty text node would stop a following chip from being grouped
  });
}
window.SPmath = math;
function flash(el){ el.classList.remove('flash'); void el.offsetWidth; el.classList.add('flash'); }

// ---------- theme ----------
const themeBtn = document.getElementById('theme');
function setTheme(t){
  document.documentElement.dataset.theme = t;
  themeBtn.textContent = t === 'dark' ? 'Light' : 'Dark';
  themeBtn.title = t === 'dark' ? 'Light mode' : 'Dark mode';
  try { localStorage.setItem('sp8-theme', t); } catch (e) {}
  document.dispatchEvent(new CustomEvent('themechange'));
}
themeBtn.addEventListener('click', () => setTheme(document.documentElement.dataset.theme === 'dark' ? 'light' : 'dark'));

// ---------- contents ----------
function buildToc(){
  const toc = document.getElementById('toc');
  for (const sec of main.querySelectorAll(':scope > section')){
    const h = sec.querySelector(':scope > h2'); if (!h) continue;
    const li = document.createElement('li'); li.dataset.sec = sec.id;
    const a = document.createElement('a'); a.href = '#' + sec.id; a.innerHTML = h.innerHTML; li.appendChild(a);
    const subs = sec.querySelectorAll(':scope > h3[id]');
    if (subs.length){
      const ol = document.createElement('ol');
      subs.forEach(h3 => { const l = document.createElement('li'); const b = document.createElement('a'); b.href = '#' + h3.id; b.innerHTML = h3.innerHTML; l.appendChild(b); ol.appendChild(l); });
      li.appendChild(ol);
    }
    toc.appendChild(li);
  }
}
function sectionOf(el){
  // label of the nearest preceding h3/h2 inside main
  const sec = el.closest('main > section'); if (!sec) return null;
  let label = sec.querySelector(':scope > h2');
  for (const h of sec.querySelectorAll(':scope > h3[id]')) {
    if (h.compareDocumentPosition(el) & Node.DOCUMENT_POSITION_FOLLOWING) label = h;
  }
  const n = label.querySelector('.n');
  return { text: n ? '§' + n.textContent : label.textContent.trim(), target: label };
}

// ---------- glossary ----------
const key = t => t.replace(/^The\s+/, '').replace(/\\\(|\\\)|\\/g, '');
function buildGlossary(){
  const ul = document.getElementById('gloss');
  const items = [...document.querySelectorAll('template[id^="card-"]')]
    .filter(t => t.dataset.kind !== 'Source')
    .map(t => ({ key: t.id.slice(5), title: t.dataset.title }))
    .sort((a, b) => key(a.title).localeCompare(key(b.title), 'en', {sensitivity:'base'}));
  for (const it of items){
    const li = document.createElement('li');
    const a = document.createElement('a'); a.dataset.term = it.key; a.textContent = it.title; a.tabIndex = 0;
    li.appendChild(a); ul.appendChild(li);
  }
  math(ul);
  const f = document.getElementById('gloss-filter');
  f.addEventListener('input', () => {
    const q = f.value.trim().toLowerCase();
    ul.querySelectorAll('li').forEach(li => { li.hidden = q && !li.textContent.toLowerCase().includes(q); });
  });
}

// ---------- cards ----------
function lookup(key){
  const t = document.getElementById('card-' + key);
  if (t && t.tagName === 'TEMPLATE') return { kind: t.dataset.kind || '', title: t.dataset.title || key, wp: t.dataset.wp || '',
    body(full){ const d = document.createElement('div'); d.appendChild(t.content.cloneNode(true));
      if (!full) d.querySelectorAll('.more').forEach(x => x.remove());
      math(d); linkify(d); return d; },
    hasMore: !!t.content.querySelector('.more') };
  const b = document.getElementById(key);            // a numbered statement or a displayed equation in the text
  if (!b || !main.contains(b)) return null;
  const hd = b.querySelector('.hd');
  const title = hd ? hd.textContent.trim().replace(/[.:]$/, '')
    : b.dataset.v ? 'Viazovska, (' + b.dataset.v.split(/\s+/).join(') and (') + ')' : 'In the text';
  return { kind: 'In the text', title, isRef: true, target: b, hasMore: !!b.querySelector('details'),
    body(full){ const c = b.cloneNode(true); c.removeAttribute('id'); c.querySelectorAll('[id]').forEach(x => x.removeAttribute('id'));
      c.classList.remove('flash'); c.querySelectorAll('.hd').forEach(x => x.remove());
      if (!full) c.querySelectorAll('details').forEach(x => x.remove()); else c.querySelectorAll('details').forEach(x => x.open = false);
      const d = document.createElement('div'); d.appendChild(c); return d; } };
}
function usedIn(key, isRef){
  const seen = new Map();
  main.querySelectorAll(isRef ? '[data-ref="' + key + '"]' : '[data-term="' + key + '"]').forEach(a => {
    const s = sectionOf(a); if (s && !seen.has(s.text)) seen.set(s.text, a);
  });
  return seen;
}
function goTo(el){   // a jump adds a history entry, so the browser's Back returns to where the reader was (Kenny approved, 2026-12-06)
  try { history.replaceState(Object.assign({}, history.state, {y: scrollY}), ''); history.pushState({}, ''); } catch (e) {}
  const det = el.closest('details'); if (det) det.open = true; el.scrollIntoView({behavior:'smooth', block:'center'}); flash(el); }

function pin(key, from){
  hidePop();
  const existing = [...cardsEl.querySelectorAll('.card')].find(c => c.dataset.key === key);
  if (existing){ cardsEl.prepend(existing); flash(existing); pins.scrollTop = 0; return; }
  const info = lookup(key); if (!info){ report('No card for “' + key + '”'); return; }
  const card = document.createElement('article'); card.className = 'card'; card.dataset.key = key; card.dataset.title = info.title;
  const head = document.createElement('header');
  const kind = document.createElement('span'); kind.className = 'kind'; kind.textContent = info.kind;
  const h = document.createElement('h4'); h.textContent = info.title; math(h);
  const x = document.createElement('button'); x.className = 'x'; x.title = 'Unpin'; x.setAttribute('aria-label', 'Unpin'); x.textContent = '×';
  head.append(kind, h, x); card.appendChild(head);
  if (from){ const f = document.createElement('div'); f.className = 'kind'; f.style.padding = '0 .75rem'; f.textContent = 'from ' + from; math(f); card.appendChild(f); }
  const body = info.body(true); body.className = 'body'; card.appendChild(body);
  const uses = usedIn(key, info.isRef);
  if (uses.size || info.isRef || info.wp){
    const foot = document.createElement('footer');
    if (info.isRef){ const g = document.createElement('a'); g.textContent = 'go to ↗'; g.tabIndex = 0;
      g.addEventListener('click', ev => { ev.preventDefault(); goTo(info.target); }); foot.appendChild(g); }
    const lab = document.createElement('span'); lab.textContent = uses.size ? (info.isRef ? 'cited in:' : 'used in:') : ''; foot.appendChild(lab);
    for (const [label, a] of uses){ const l = document.createElement('a'); l.textContent = label; l.tabIndex = 0;
      l.addEventListener('click', ev => { ev.preventDefault(); goTo(a); }); foot.appendChild(l); }
    for (const t of (info.wp || '').split(/\s+/).filter(Boolean)){   // Wikipedia articles, from data-wp="Title Title#Section"
      const w = document.createElement('a'); w.className = 'wp'; w.href = 'https://en.wikipedia.org/wiki/' + encodeURI(t);
      w.target = '_blank'; w.rel = 'noopener'; w.textContent = 'Wikipedia: ' + t.split('#')[0].replace(/_/g, ' ') + ' ↗'; foot.appendChild(w);
    }
    card.appendChild(foot);
  }
  x.addEventListener('click', () => { card.remove(); pinned = pinned.filter(k => k !== key); sync(); });
  cardsEl.prepend(card); glue(card); pins.scrollTop = 0; pinned.push(key); flash(card); sync();   // glue again now that widths can be measured
}
function sync(){
  const n = cardsEl.querySelectorAll('.card').length;
  document.getElementById('pin-count').textContent = n ? '(' + n + ')' : '';
  pins.classList.toggle('is-empty', n === 0);
  cardsEl.querySelector('.empty').hidden = n > 0;
  try { const p = new URLSearchParams(location.search); if (pinned.length) p.set('pin', pinned.join(',')); else p.delete('pin');
        const q = p.toString(); history.replaceState(history.state, '', location.pathname + (q ? '?' + q : '') + location.hash); } catch (e) {}
}
addEventListener('popstate', e => { if (e.state && typeof e.state.y === 'number') scrollTo(0, e.state.y); });
document.getElementById('clear').addEventListener('click', () => { cardsEl.querySelectorAll('.card').forEach(c => c.remove()); pinned = []; sync(); });
document.getElementById('sheet-toggle').addEventListener('click', e => { pins.classList.toggle('collapsed'); e.target.textContent = pins.classList.contains('collapsed') ? 'show' : 'hide'; });

// ---------- hover previews ----------
let hideT = null, anchor = null;
function place(){
  if (pop.hidden || !anchor) return;
  const r = anchor.getBoundingClientRect();
  if (r.bottom < 0 || r.top > innerHeight){ hidePop(); return; }
  const w = Math.min(440, innerWidth - 16); pop.style.width = w + 'px';
  pop.style.left = Math.min(Math.max(8, r.left), innerWidth - w - 8) + 'px';
  const ph = pop.offsetHeight; let top = r.bottom + 6;
  if (top + ph > innerHeight - 8 && r.top - 6 - ph > 8) top = r.top - 6 - ph;
  pop.style.top = Math.max(8, top) + 'px';
}
function showPop(key, a){
  const info = lookup(key); if (!info) return;
  pop.replaceChildren();
  const h = document.createElement('div'); h.className = 'pv-head';
  const k = document.createElement('span'); k.className = 'kind'; k.textContent = info.kind;
  const b = document.createElement('b'); b.textContent = info.title; h.append(k, b); math(b); pop.appendChild(h);
  pop.appendChild(info.body(false));
  const hint = document.createElement('div'); hint.className = 'hint';
  hint.textContent = info.hasMore ? 'Click to pin this card, with examples and details, to the side panel.' : 'Click to pin this card to the side panel.';
  pop.appendChild(hint);
  pop.dataset.title = info.title; pop.hidden = false; anchor = a; place();
}
function hidePop(){ pop.hidden = true; anchor = null; }
document.addEventListener('pointerover', e => {
  if (e.pointerType !== 'mouse') return;
  if (pop.contains(e.target)){ clearTimeout(hideT); return; }
  const a = e.target.closest(LINK); if (!a) return;
  clearTimeout(hideT); if (a === anchor && !pop.hidden) return;
  showPop(a.dataset.term || a.dataset.ref, a);
});
document.addEventListener('pointerout', e => {
  if (e.pointerType !== 'mouse') return;
  const to = e.relatedTarget, a = e.target.closest(LINK), inPop = pop.contains(e.target);
  if (!a && !inPop) return;
  if (a && to && a.contains(to)) return;
  if (to && pop.contains(to)){ clearTimeout(hideT); return; }
  clearTimeout(hideT); hideT = setTimeout(hidePop, 220);
});
document.addEventListener('click', e => {
  const a = e.target.closest(LINK); if (!a) return;
  e.preventDefault();
  let from = null; const c = a.closest('.card');
  if (c) from = c.dataset.title; else if (pop.contains(a)) from = pop.dataset.title;
  pin(a.dataset.term || a.dataset.ref, from);
});
document.addEventListener('keydown', e => {
  if (e.key === 'Escape'){ hidePop(); return; }
  const a = e.target.closest && e.target.closest(LINK);
  if (a && (e.key === 'Enter' || e.key === ' ')){ e.preventDefault(); a.click(); }
});
addEventListener('scroll', () => requestAnimationFrame(place), {passive:true});
pins.addEventListener('scroll', () => requestAnimationFrame(place), {passive:true});
addEventListener('resize', () => requestAnimationFrame(place));

// ---------- scroll spy ----------
function spy(){
  const links = [...document.querySelectorAll('#toc a')];
  const go = () => {
    let cur = null;
    for (const l of links){ const s = document.getElementById(l.getAttribute('href').slice(1)); if (s && s.getBoundingClientRect().top < 140) cur = l; }
    links.forEach(l => l.classList.toggle('active', l === cur));
    const top = cur && cur.closest('#toc > li');
    document.querySelectorAll('#toc > li').forEach(li => li.classList.toggle('open', li === top));
    if (cur){   // keep the active entry visible inside the sidebar, without scrolling the page
      const nav = document.getElementById('nav'), nr = nav.getBoundingClientRect(), r = cur.getBoundingClientRect();
      if (r.top < nr.top + 40 || r.bottom > nr.bottom - 40) nav.scrollTop += r.top - nr.top - nav.clientHeight / 3;
    }
  };
  addEventListener('scroll', () => requestAnimationFrame(go), {passive:true}); go();
}

function validate(){
  const missing = new Set();
  document.querySelectorAll('[data-term]').forEach(a => { if (!lookup(a.dataset.term)) missing.add(a.dataset.term); });
  document.querySelectorAll('[data-ref]').forEach(a => { if (!lookup(a.dataset.ref)) missing.add('ref:' + a.dataset.ref); });
  document.querySelectorAll('template').forEach(t => t.content.querySelectorAll('[data-term]').forEach(a => { if (!lookup(a.dataset.term)) missing.add(a.dataset.term); }));
  if (missing.size) report('Missing cards: ' + [...missing].join(', '));
  if (window.renderMathInElement){
    const bad = [...main.querySelectorAll('.katex-error')].map(e => (e.title || '') + ' in “' + e.textContent.slice(0, 60) + '”');
    document.querySelectorAll('template').forEach(t => { const d = document.createElement('div'); d.appendChild(t.content.cloneNode(true)); math(d);
      d.querySelectorAll('.katex-error').forEach(e => bad.push(t.id + ': ' + (e.title || '') + ' in “' + e.textContent.slice(0, 60) + '”')); });
    if (bad.length) report('TeX errors: ' + bad.join(' | '));
  }
  const ids = new Set(); document.querySelectorAll('[id]').forEach(el => { if (ids.has(el.id)) report('Duplicate id: ' + el.id); ids.add(el.id); });
}

document.addEventListener('DOMContentLoaded', () => {
  setTheme(document.documentElement.dataset.theme || 'light');
  if (!window.renderMathInElement) report('KaTeX did not load (it is fetched from cdn.jsdelivr.net), so formulas appear as raw TeX.');
  document.querySelectorAll('[data-term]').forEach(a => { if (!a.hasAttribute('tabindex')) a.tabIndex = 0; a.setAttribute('role', 'button'); });
  buildToc(); buildGlossary();
  const nav = document.getElementById('nav'), bar = document.createElement('button');
  bar.id = 'nav-open'; bar.type = 'button'; bar.textContent = 'Contents'; bar.setAttribute('aria-controls', 'nav'); bar.setAttribute('aria-expanded', 'false');
  const setNav = o => { document.body.classList.toggle('nav-shown', o); bar.setAttribute('aria-expanded', String(o)); bar.textContent = o ? 'Close' : 'Contents'; };
  bar.addEventListener('click', () => setNav(!document.body.classList.contains('nav-shown')));
  nav.addEventListener('click', e => { if (e.target.closest('#toc a')) setNav(false); });
  document.addEventListener('click', e => { if (document.body.classList.contains('nav-shown') && !e.target.closest('#nav, #nav-open')) setNav(false); });
  document.addEventListener('keydown', e => { if (e.key === 'Escape' && document.body.classList.contains('nav-shown')) setNav(false); });
  document.body.appendChild(bar);
  main.addEventListener('toggle', e => { if (e.target.open) glue(e.target); }, true);   // proofs are laid out only once opened
  math(main); math(document.getElementById('toc')); const br = document.querySelector('#nav .brand'); if (br) math(br);
  collectRefs(); linkify(main);
  // keep each chip on the same line as the word (or short element) before it; runs after KaTeX has rendered,
  // so a text node never holds part of a formula
  const visible = e => { const c = e.cloneNode(true); c.querySelectorAll('.katex-mathml').forEach(x => x.remove()); return c.textContent; };
  document.querySelectorAll('.chip').forEach(c => {
    const pv = c.previousSibling, w = document.createElement('span'); w.className = 'nobr';
    if (pv && pv.nodeType === 3){
      const m = pv.data.match(/(\S+)\s*$/); if (!m) return;
      pv.data = pv.data.slice(0, pv.data.length - m[0].length); c.before(w); w.append(m[1], c);
    } else if (pv && pv.nodeType === 1 && !pv.classList.contains('chip') && visible(pv).length <= 30){
      c.before(w); w.append(pv, c);
    }
  });
  validate();
  const p = new URLSearchParams(location.search);
  const only = p.get('only') && document.getElementById(p.get('only'));   // ?only=ID shows just that element (for screenshots)
  if (only){
    for (let n = only; n && n !== document.body; n = n.parentElement)
      for (const s of n.parentElement.children) if (s !== n && !['SCRIPT', 'TEMPLATE'].includes(s.tagName) && s.id !== 'pop') s.style.display = 'none';
    document.querySelector('.layout').style.display = 'block';
  }
  (p.get('pin') || '').split(',').filter(Boolean).forEach(k => pin(k, null));
  if (location.hash){ const t = document.getElementById(location.hash.slice(1)); if (t) t.scrollIntoView(); }
  spy();
  if (p.get('debug')){   // ?debug=1: open all proofs and report displays wider than the column
    main.querySelectorAll('details').forEach(d => d.open = true);
    requestAnimationFrame(() => {
      const wide = [...main.querySelectorAll('.eq')].filter(e => e.scrollWidth > e.clientWidth + 1)
        .map(e => (sectionOf(e) || {}).text + ': ' + e.textContent.replace(/\s+/g, ' ').slice(0, 50) + ' (' + e.scrollWidth + '>' + e.clientWidth + ')');
      const bare = [...main.querySelectorAll('.katex-display')].filter(e => !e.closest('.eq')).map(e => (sectionOf(e) || {}).text);   // a display outside .eq cannot scroll
      const de = document.documentElement;
      report((wide.length ? 'Wide displays: ' + wide.join(' | ') : 'No wide displays.') + (bare.length ? ' Displays outside .eq: ' + bare.join(' | ') + '.' : '') + (de.scrollWidth > de.clientWidth ? ' PAGE OVERFLOWS: ' + de.scrollWidth + '>' + de.clientWidth + '.' : '') + ' Glued formulas: ' + main.querySelectorAll('.nobr').length + '. Cross-references: ' + main.querySelectorAll('a.xref').length + ' to statements/equations, ' + main.querySelectorAll('a.secref').length + ' to sections.');
    });
  }
});
})();
