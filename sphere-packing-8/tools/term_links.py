r"""List card terms that a subsection of site/index.html uses in prose but never links.

The page's rule (decisions.md): link the first use of a term in each subsection, if the term appeared in an
earlier subsection; where it first appears, the text introduces it. A section's text before its first subsection
counts as a subsection. The rule as approved says "earlier section"; "subsection" is the reading of the proposal's
own example, "Laplace transforms" in §5.4, introduced in §5.2 (Claude's reading, 2026-12-06; reviewed by Kenny: no).

A card's surface forms are its data-title and every link text already used for it (in the main text and in
cards) that shares a substantive word with the title, lowercased with formulas removed; plurals match too. A title
with a formula is not a form itself, since removing the formula leaves generic words ("The kernel \(\psi_I\)").
(The sharing rule drops generic link texts such as "card", "even" or "kernel".) A use counts only in prose: text outside
formulas, headings, links, comments and proof labels (<summary>). Overlapping forms match longest first, so "cusp form" does not also
count as "modular form". Source cards (src-*) are citations, not terms, and are skipped.

For each subsection (or each section, with --h2) the script prints every card that is used there but not linked
there, with the line number and context of its first use: the candidates for a link. Not every candidate should
be linked; a reviewer decides. Left unlinked so far: a match that is not the term ("radial" in "radial Fourier
transform", §6.4), and a term mentioned only to set it aside (the Sturm bound in §7.3).
The page header and §9 (the source list) are skipped. --forms prints the surface forms used.
Run: python3 tools/term_links.py [--h2] [--forms] [--min-len 4]"""
import html, os, re, sys
from html.parser import HTMLParser

PAGE = os.path.join(os.path.dirname(os.path.abspath(__file__)), '..', 'site', 'index.html')
MATH = re.compile(r'\\\(.*?\\\)|\\\[.*?\\\]', re.S)
STOP = {'even', 'form', 'forms', 'function', 'functions', 'kernel', 'kernels', 'proof', 'card', 'with', 'from', 'that', 'this'}
SKIP = ('top', 'Sources')


def norm(s):
    return ' '.join(html.unescape(MATH.sub(' ', s)).lower().split())


class Walk(HTMLParser):
    """Collect prose text runs with their line, section and link state, and the links themselves."""

    def __init__(self, sub):
        super().__init__(convert_charrefs=True)
        self.sub = sub
        self.stack, self.section, self.runs, self.links = [], 'top', [], []
        self.heading, self.link_key, self.link_text = None, None, ''

    def handle_starttag(self, tag, attrs):
        a = dict(attrs)
        if tag in ('h2', 'h3'):
            self.heading = (tag, '')
        if tag == 'a' and a.get('data-term'):
            self.link_key, self.link_text = a['data-term'], ''
        if tag == 'template':
            self.stack.append(('template', a.get('id', '')))
        elif tag not in ('br', 'img', 'input', 'meta', 'link'):
            self.stack.append((tag, ''))

    def handle_endtag(self, tag):
        if self.heading and tag == self.heading[0]:
            text = ' '.join(self.heading[1].split())
            if tag == 'h2' or self.sub:
                self.section = text
            self.heading = None
        if tag == 'a' and self.link_key:
            self.links.append((self.link_key, self.link_text, self.in_template(), self.section))
            self.link_key = None
        while self.stack:
            t, _ = self.stack.pop()
            if t == tag:
                break

    def in_template(self):
        return any(t == 'template' for t, _ in self.stack)

    def handle_data(self, data):
        if self.heading:
            self.heading = (self.heading[0], self.heading[1] + data)
            return
        if self.link_key:
            self.link_text += data
            return
        if any(t in ('a', 'summary') for t, _ in self.stack) or self.in_template():
            return
        tags = {t for t, _ in self.stack}
        if 'main' in tags and not tags & {'script', 'style'}:
            self.runs.append((self.getpos()[0], self.section, data, 'details' in tags))


def main():
    sub = '--h2' not in sys.argv
    min_len = int(sys.argv[sys.argv.index('--min-len') + 1]) if '--min-len' in sys.argv else 4
    src = open(PAGE, encoding='utf-8').read()
    cards = dict(re.findall(r'<template id="card-([^"]+)" data-title="([^"]*)"', src))
    w = Walk(sub)
    w.feed(src)

    forms = {}
    for key, title in cards.items():
        if key.startswith('src-'):
            continue
        t = re.sub(r'\s*\(.*?\)\s*', ' ', norm(title)).strip()
        head = {x for x in re.findall(r'[a-zà-ÿ’\'-]{4,}', t) if x not in STOP}
        fs = ({t} if not MATH.search(title) else set()) | {re.sub(r'\s*\(.*?\)\s*', ' ', norm(x)).strip() for k, x, _, _ in w.links if k == key}
        forms[key] = {f for f in fs if len(f) >= min_len and (f == t or head & set(re.findall(r'[a-zà-ÿ’\'-]{4,}', f)))}
    if '--forms' in sys.argv:
        for k in sorted(forms):
            print(f'{k:22s} {sorted(forms[k])}')
        return
    patterns = sorted(((f, k) for k, fs in forms.items() for f in fs), key=lambda p: -len(p[0]))

    # Prose with formulas blanked out, run by run, keeping the formula state across runs.
    uses, in_math = [], False
    for line, section, data, in_proof in w.runs:
        out, i = [], 0
        while i < len(data):
            if not in_math and data.startswith(('\\(', '\\['), i):
                in_math, i = True, i + 2
            elif in_math and data.startswith(('\\)', '\\]'), i):
                in_math, i = False, i + 2
            else:
                out.append(' ' if in_math else data[i])
                i += 1
        text = ''.join(out).lower()
        taken = [False] * len(text)
        for f, key in patterns:
            for m in re.finditer(r'\b' + re.escape(f) + r'(?:s|es)?\b', text):
                if not any(taken[m.start():m.end()]):
                    taken[m.start():m.end()] = [True] * (m.end() - m.start())
                    ctx = ' '.join(data[max(0, m.start() - 50): m.end() + 30].split())
                    uses.append((section, key, f, line, in_proof, ctx))

    linked = {(s, k) for k, _, in_t, s in w.links if not in_t}
    # The rule covers terms met in an earlier unit: where a term first appears, the text itself introduces it.
    order = {s: i for i, s in enumerate(dict.fromkeys([r[1] for r in w.runs] + [l[3] for l in w.links if not l[2]]))}
    first = {}
    for s, key, *_ in uses:
        first[key] = min(first.get(key, len(order)), order[s])
    for k, _, in_t, s in w.links:
        if not in_t:
            first[k] = min(first.get(k, len(order)), order[s])
    sections = [s for s in dict.fromkeys(s for s, *_ in uses) if not s.endswith(SKIP)]
    total = 0
    for s in sections:
        seen, rows = set(), []
        for s2, key, f, line, in_proof, ctx in uses:
            if s2 == s and (s, key) not in linked and key not in seen and order[s] > first[key]:
                seen.add(key)
                n = sum(1 for u in uses if u[0] == s and u[1] == key)
                rows.append(f'  line {line:5d}  {key:22s} {n:2d}x  {"(proof) " if in_proof else ""}…{ctx}…')
        if rows:
            print(f'## {s}: {len(rows)} terms used but not linked')
            print('\n'.join(rows))
            total += len(rows)
    never = sorted(k for k in forms if not any(k == k2 and not in_t for k2, _, in_t, _ in w.links))
    print(f'\n{total} candidates. Cards never linked from the main text: {", ".join(never) or "none"}')


if __name__ == '__main__':
    main()
