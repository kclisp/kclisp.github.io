"""Engraves the page's examples: the bars as the NBA prints them and as the sources have them, ornaments left out.

    python3 scripts/engrave.py <mscore>      writes figures/*.svg (MuseScore 4; the MusicXML in between goes to a temporary folder)

Notation below: voices of a bar, notes separated by spaces, [ ] a beam. A note: pitches joined by +, a colon, the length (4 8 16 32, "." dotted),
"~" tied to the next note of the voice, "!" the note in question (drawn in blue on a shaded band), "?" the band without the blue (a note is missing
there); after a pitch, "*" an accidental the print repeats, "^" drawn in the upper staff; R a bar's rest, r a rest (r@B5: drawn higher); x silence that isn't drawn.
"""
import os
import re
import subprocess
import sys
import tempfile
from fractions import Fraction as F

HERE = os.path.dirname(os.path.abspath(__file__))
OUT = os.path.join(HERE, "..", "figures")
BLUE = "#0b57d0"
BLACK = "#010101"                                               # (a marked note that stays black, for the band)
TYPE = {1: "whole", 2: "half", 4: "quarter", 8: "eighth", 16: "16th", 32: "32nd"}
PX = 7.5                                                        # pixels to a staff space
DIV = 32                                                        # divisions of a quarter


def example_807(first):
    """BWV 807 Prelude, mm. 62-63; first: the inner voice's first note in m. 63. The inner voice in the upper staff, as the NBA has it."""
    return dict(key=0, time=(3, 4), first=62, bars=[
        [(1, "up", "[G4:8 B3:8] [B3:16 C4:16 B3:8] [B3:8 B3:8]"), (1, "down", "r:8 G3:8 [G3:8 G3:8] [G3:8 G3:8]"),
         (2, None, "[E3:8 E2:8] r:16 [E2:16 G2:16 B2:16] [E3:16 D3:16 C3:16 B2:16]")],
        [(1, "up", "[C4:8 A3:8] [A3:16 B3:16 A3:8] [A3:8 A3:8]"), (1, "down", f"[{first}:8! F#3:8] [F#3:8 F#3:8] [F#3:8 F#3:8]"),
         (2, None, "A2:4 r:16 [D2:16 F#2:16 A2:16] [D3:16 C3:16 B2:16 A2:16]")]])


def example_807_parallel():
    """The same, mm. 55-56: m. 56 is m. 63 a fourth higher, note for note."""
    return dict(key=0, time=(3, 4), first=55, bars=[
        [(1, "up", "[A4:8 E4:8] [E4:16 F4:16 E4:8] [E4:8 E4:8]"), (1, "down", "r:8 C4:8 [C4:8 C4:8] [C4:8 C4:8]"),
         (2, None, "A2:4 r:16 [A2:16 C3:16 E3:16] [A3:16 G3:16 F3:16 E3:16]")],
        [(1, "up", "[F4:8 D4:8] [D4:16 E4:16 D4:8] [D4:8 D4:8]"), (1, "down", "[C4:8! B3:8] [B3:8 B3:8] [B3:8 B3:8]"),
         (2, None, "D3:4 r:16 [G2:16 B2:16 D3:16] [G3:16 F3:16 E3:16 D3:16]")]])


def example_808(chord):
    """BWV 808 Prelude, mm. 5-7; chord: m. 6, beat 2."""
    return dict(key=-2, time=(3, 8), first=5, bars=[
        [(1, "up", "[D5:16 C5:16 D5:16 E5:16 F#5:16 D5:16]"), (2, "up", "[D4^:8 A3:8 A3:8]"), (2, "down", "[F#3+A3:8 D3+F#3:8 D3+F#3:8]")],
        [(1, None, "[G5:16 F#5:16 G5:16 A5:16 Bb5:16 G5:16]"), (2, "up", f"[Bb2+D3+G3:8 {chord} G2+Bb2+D3:8]")],
        [(1, None, "[A5:16 G5:16 F#5:16 E5:16 D5:16 C5:16]"), (2, None, "D2+F#2+A2+D3:4 r:8")]])


def example_808_33(first, bar):
    """The same, mm. 32-33 or their repeat, mm. 212-213; bar: the last bar's voices in the upper staff."""
    return dict(key=-2, time=(3, 8), first=first, bars=[
        [(1, "up", "[Bb4:16 A4:16 A4:8. G4:16]"), (1, "down", "G4:8 F#4:4"), (2, None, "[C3:8 D3:8 D2:8]")],
        bar + [(2, None, "G2:4 r:8")]])


def example_813(beat3):
    """BWV 813 Allemande, m. 7; beat3: the lower voice's third beat."""
    return dict(key=-2, time=(4, 4), first=7, bars=[[
        (1, "up", "[C5:16 F#5:32 G5:32 A5:16 D5:16] [Eb5:8 D5:8] [Bb4*:8. Eb5:16] [A4:16 C5:32 B4:32 C5:8]"),
        (1, "down", f"F#4:8 r:8 r:16 [C5:8 A4:16~] {beat3} [G4:8. F#4:16]"),
        (2, None, "[D3:8 D2:8] r:8 F#3:8 [G3:8 C3:8] [D3:8 D2:8]")]])


def example_813_16(beat3):
    """The same, m. 16; beat3: the lower voice's third beat."""
    return dict(key=-2, time=(4, 4), first=16, bars=[[
        (1, "up", "[Ab4:16 B4:32 C5:32 D5:8~] [D5:16 G4:16 C5:8~] [C5:16 A4:32 Bb4:32 C5:16 F#4*:16] [G4:8 Bb4:8]"),
        (1, "down", f"[F4:8. F4:16] [Eb4:8. A4:16] {beat3} r:16 [D4:8 Db4:16]"),
        (2, None, "[B2:8 G2:8] [C3:16 D3:16 Eb3:16 C3:16] [D3:8 A2:8] [Bb2:16 D3:16 G3:16 F3*:16]")]])


def example_814(beat2):
    """BWV 814 Sarabande, m. 8; beat2: the A3 F#3 on the second beat. Left out: the A3's second stem, a dotted eighth tied into beat 3, and the A3 there."""
    return dict(key=2, time=(3, 4), first=8, bars=[[
        (1, "up", "[D4:8. A3:16] D4:2"),
        (2, "up", "r:16 [E3:16 F#3:8~] F#3:8 x:8 x:4"),
        (2, "down", "D3:4~ [D3:8. D3:16] [A2:16 F#2:16 D2:8]"),
        (2, "up", f"x:4 r@B5:16 {beat2} F#3:4")]])


def example_810(tie):
    """BWV 810 Gigue, mm. 11-12; tie: whether the soprano's B4 in m. 12 is tied to the alto's (MuseScore ties within a voice only, so finish() draws it)."""
    return dict(key=1, tie=tie, time=(3, 8), first=11, bars=[
        [(1, "up", "[A4:8 F#5:8 G4:8~]"), (1, "down", "[D#4:16 F#4:16 D#4:16 B3:16 E4:16 D4*:16]"), (2, None, "R:4.")],
        [(1, "up", "[G4:16 B4:16! D#5:16 E5:16~ E5:16 F#5:16]"), (1, "down", "[C4:8 B4:8! A4:8]"), (2, None, "R:4.")]])


def example_811_2(tie):
    """BWV 811 Prelude, mm. 1-2; tie: whether m. 2's bass is tied to m. 1's (drawn by finish()). Left out: the F3 and A3 the editor adds in small print on m. 2's second beat."""
    return dict(key=-1, tie=tie, time=(9, 8), first=1, bars=[
        [(1, "up", "r:4. [D4:8 F4:8 A4:8] [C#4:8 G4:8 Bb4:8]"), (1, "down", "x:4. D4:4. C#4:4."), (1, "down", "x:4. x:8 F4:4 x:8 G4:4"),
         (2, "up", "r@B3:8 [F3:8 A3:8~] A3:4. E3+G3:4."), (2, "down", "D3:2.~ D3:4.!"), (2, "down", "x:8 F3:4~ F3:4. x:4.")],
        [(1, "up", "A4:4 D4:8 [F4:8 A4:8 D5:8~] [D5:8 E5:8 C#5:8]"), (1, "down", "D4:4 D4:8~ D4+F4:4. E4:4."), (1, "down", "x:4. x:8 A4:4 x:4."),
         (2, "up", "r@B3:8 A3:4 x:4. G3+Bb3:4."), (2, "down", "D3:2.~! D3:4."), (2, "up", "F3:4. x:4. x:4.")]])


def example_811_20(upper):
    """The same, m. 20; upper: the upper voice's first beat. The lower voice keeps the A3 held into beat 2, which one source has."""
    return dict(key=-1, time=(9, 8), first=20, bars=[
        [(1, "up", f"{upper} [C4:8 E4:8 A4:8~] [A4:8 B4:8 G#4:8]"), (1, "down", "A3:4 A3:8~! A3+C4:4. B3:4."), (1, "down", "x:4. x:8 E4:4 x:4."),
         (2, "up", "r@A3:8 E3:4~ E3:4. D3+F3:4."), (2, "down", "A2:2.~ A2:4."), (2, "up", "C3:4.~ C3:4. x:4.")]])


def example_806(last):
    """BWV 806 Courante II, m. 21; last: the middle voice's last quarter."""
    return dict(key=3, time=(3, 2), first=21, bars=[
        [(1, None, "G#4:4. F#4:8 E4:4 [B4:8 C#5:16 D5:16] C#5:4. B4:8"), (2, "up", f"B3:2. G#3:4 A3:4 {last}"), (2, "down", "E3:4 F#3:4 G#3:4 E3:4 A3:4 B3:4!")]])


def example_807_sarabande(agrements, ties):
    """BWV 807 mm. 21-24, the Sarabande or its Agréments; ties: how the G5 (mm. 21-22) and the F5 (mm. 23-24) are held over the bar line, "solid", "dashed" or None (drawn by finish()).
    Left out: the rest under m. 21. (The rests in mm. 22 and 24 come out about an octave above the pitch asked for.)"""
    m21, m22, m23, m24 = (("[G5:8. A5:32 Bb5:32]", "[G5:16! E5:16 G5:16 F5:16]", "[F5:8. G5:32 A5:32]", "[F5:16! E5:16 D5:16 F5:32 E5:32]") if agrements else
                          ("[G5:8 A5:8]", "[G5:8! F5:8]", "[F5:8 G5:8]", "[F5:8! E5:8]"))
    return dict(key=0, pairs=ties, page=5200, time=(3, 4), first=21, bars=[       # (a wide page, or MuseScore stretches the line to fill it)
        [(1, "up", m21 + " G5:2!"), (1, "down", "r:4 r:8 [F5*:8 E5:8 D5:8]"), (2, None, "E3:4 F3:4 G3:4")],
        [(1, "up", m22 + " C#5+G5:2"), (1, "down", "r@F3:8 Bb4:8 [A4:8 G4:8 F4:8 E4:8]"), (1, "up", "C#5:4 x:2"), (2, None, "A3:4 r:4 r:4")],
        [(1, "up", m23 + " F5:2!"), (1, "down", "r:4 r:8 [E5:8 D5:8 C5:8]"), (1, "down", "D4:4 x:2"), (2, None, "D3:4 E3:4 F3:4")],
        [(1, "up", m24 + " B4+F5:2"), (1, "down", "r@A3:8 A4:8 [G4:8 F4:8 E4:8 D4:8]"), (1, "up", "B4:4 x:2"), (2, None, "G3:4 r:4 r:4")]])


def example_812(chord):
    """BWV 812 Courante, m. 14; chord: the lower notes under the D5, and what is left of their half note."""
    return dict(key=-1, time=(3, 2), first=14, bars=[[
        (1, "up", "Eb5:4 [D5:8 C5:8] D5:4. G4:8 F#4*:4. G4:8"), (1, "down", f"C5:2 {chord} x:2"),
        (2, None, "C3:2~ [C3:8 A2:8 Bb2:8 D3:8] [Eb3:8 C3:8 A3:8 Bb3:8]")]])


def example_812_sarabande(bar, eighth):
    """BWV 812 Sarabande, m. 3 or 6; eighth: the eighth that the later version splits, m. 3's last or m. 6's second."""
    upper, alto, tenor, bass = {3: ("[Bb4:8 A4:8 G4:8 E5:8 A4:8 %s]", "E4:4 E4:4 E4:4", "[G3:8 E3:8] A3:4 A3:4", "C#3:4 C#3:4 C#3:4"),
                                6: ("[G4:8 %s A4:8 G4:8 F4*:8 E4:8]", "C#4:4 C#4:4 C#4:4", "A3:4 E3:4 [A3:8 G3:8]", "A2:4 A2:4 A2:4")}[bar]
    return dict(key=-1, time=(3, 4), first=bar, bars=[[(1, "up", upper % eighth), (1, "down", alto), (2, "up", tenor), (2, "down", bass)]])


def example_815(last):
    """BWV 815 Gigue, m. 20; last: the right hand's last three notes."""
    return dict(key=-3, time=(6, 8), first=20, bars=[
        [(1, None, f"[C5:8 D5:8 Eb5:8] F4:4 {last}"), (2, None, "[Bb3:8 A3:8 G3:8] [A3:8 G3:8 F3:8]")]])


def example_816(upbeat):
    """BWV 816 Courante, the upbeat to m. 17 (it completes m. 16) and m. 17; upbeat: the left hand's sixteenth. rest: the band goes behind the first rest."""
    return dict(key=1, time=(3, 4), first=16, upbeat=F(1, 4), rest=upbeat[0] == "r", bars=[
        [(1, None, "F#5:16"), (2, None, upbeat)],
        [(1, "up", "F#5:4 r:8 [D5:16 E5:16] [F#5:16 G5:16 A5:16 F#5:16]"), (1, "down", "A4+D5:4 x:2"),
         (2, None, "[D4:8 C4*:16 B3:16] [A3:16 G3:16 F#3:16 E3:16] [D3:16 A3:16 C3:16 A3:16]")]])


def example_816_1(length):
    """BWV 816 Courante, the upbeat (m. 0) and m. 1; length: the first chord's notes under the G5, "4" or "8"; the sources write rests after the eighths."""
    rest = "" if length == "4" else "r:8 "
    return dict(key=1, time=(3, 4), first=0, upbeat=F(1, 4), bars=[
        [(1, None, "G5:16"), (2, None, "r:16")],
        [(1, "up", "[G5:8 F#5:16 E5:16] [D5:16 C5:16 B4:16 A4:16] [B4:16 D5:16 A4:16 C5:16]"), (1, "down", f"G4+B4+D5:{length}! {rest}x:2"),
         (2, "down", f"G3:{length}! {rest}r:8 D4:8 [G4:8 F#4:8]"), (2, "up", f"B3+D4:{length}! {rest and 'x:8 '}x:2")]])


EXAMPLES = {
    "807-nba": example_807("A3"), "807-sources": example_807("G3"), "807-parallel": example_807_parallel(),
    "808-nba": example_808("G2+Bb2+D3:8?"), "808-sources": example_808("G2+Bb2+D3+G3!:8"),
    "808-33-nba": example_808_33(32, [(1, "up", "[G4:16! A4:16 Bb4:16 G4:16 F#4:16 G4:16]"), (1, "down", "G4:4! x:8")]),
    "808-33-sources": example_808_33(32, [(1, None, "[G4:16! A4:16 Bb4:16 G4:16 F#4:16 G4:16]")]),
    "808-213-nba": example_808_33(212, [(1, "up", "G4:4! r@B4:8"), (1, "down", "G4:4! x:8")]),
    "816-1-nba": example_816_1("4"), "816-1-sources": example_816_1("8"),
    "816-nba": example_816("r:16"), "816-sources": example_816("D4:16!"),
    "813-nba": example_813("[A4:8! G4:32! F#4*:32! G4:16~!]"), "813-sources": example_813("[A4:16! G4:32! F#4*:32! G4:8~!]"),
    "813-16-nba": example_813_16("F#4:4!"), "813-16-sources": example_813_16("F#4:8! r:8"),
    "815-nba": example_815("[C5:16! D5:32! Eb5:32!]"), "815-others": example_815("[C5:32! D5:32! Eb5:16!]"),
    "811-2-nba": example_811_2(False), "811-2-sources": example_811_2(True),
    "811-20-nba": example_811_20("E4:4.!"), "811-20-sources": example_811_20("E4:4! A3:8!"),
    "806-nba": example_806("B3:4!"), "806-sources": example_806("x:4"),
    "807a-nba": example_807_sarabande(True, ("solid", "dashed")), "807a-sources": example_807_sarabande(True, (None, None)),
    "807s-nba": example_807_sarabande(False, ("solid", "dashed")), "807s-others": example_807_sarabande(False, (None, None)),
    "812-nba": example_812("F#4+A4:4! x:4"), "812-sources": example_812("F#4+A4:4.! x:8"),
    "812s-3-nba": example_812_sarabande(3, "Bb4:16! G4:16!"), "812s-3-others": example_812_sarabande(3, "G4:8!"),
    "812s-6-nba": example_812_sarabande(6, "A4:16! Bb4:16!"), "812s-6-others": example_812_sarabande(6, "Bb4:8!"),
    "810-nba": example_810(True), "810-others": example_810(False),
    "814-nba": example_814("[A3:8! F#3:16~!]"), "814-sources": example_814("[A3:16! F#3:8~!]"),
}


def parse(voice):
    """[(pitches with their "*" and "^", marked pitches, length in quarters, type, dots, tied on?, beam group or None, blue?)]"""
    out, group, n = [], None, 0
    for tok in voice.split():
        if tok.startswith("["):
            n, tok = n + 1, tok[1:]
            group = n
        end = tok.endswith("]")
        tok = tok.rstrip("]")
        names, length = tok.split(":")
        m = re.fullmatch(r"(\d+)(\.?)(~?)([!?]?)", length)
        k, dot, tie, mark = int(m[1]), bool(m[2]), bool(m[3]), bool(m[4])
        d = F(4, k) * (F(3, 2) if dot else 1)
        ps = names.split("+")
        out.append(([p.rstrip("!") for p in ps], [p.rstrip("!") for p in ps if mark or p.endswith("!")], d, k, dot, tie, group, m[4] != "?"))
        if end:
            group = None
    return out


def beams(notes):
    """MusicXML's beam tags for each note, from the lengths and the groups."""
    level = {8: 1, 16: 2, 32: 3}
    tags = [[] for _ in notes]
    for g in {n[6] for n in notes} - {None}:
        ix = [i for i, n in enumerate(notes) if n[6] == g]
        for lv in (1, 2, 3):
            has = lambda j: 0 <= j < len(ix) and level[notes[ix[j]][3]] >= lv                                              # noqa: E731
            for j, i in enumerate(ix):
                if has(j):
                    a, b = has(j - 1), has(j + 1)
                    kind = "continue" if a and b else "end" if a else "begin" if b else "backward hook" if j else "forward hook"
                    tags[i].append(f'<beam number="{lv}">{kind}</beam>')
    return tags


def pitch(name):
    m = re.fullmatch(r"([A-G])([#b]?)(\d)", name)
    alter = {"#": 1, "b": -1, "": 0}[m[2]]
    return f"<pitch><step>{m[1]}</step>" + (f"<alter>{alter}</alter>" if alter else "") + f"<octave>{m[3]}</octave></pitch>"


def musicxml(ex):
    bar_len = F(4 * ex["time"][0], ex["time"][1])
    s = ['<?xml version="1.0" encoding="UTF-8"?><score-partwise version="4.0"><defaults><scaling><millimeters>7</millimeters><tenths>40</tenths></scaling>'
         f'<page-layout><page-height>1600</page-height><page-width>{ex.get("page", 2600)}</page-width></page-layout></defaults>'
         '<part-list><score-part id="P1"><part-name print-object="no"></part-name></score-part></part-list><part id="P1">']
    held = {}                                                    # (voice's place in the list -> pitches tied into its next note)
    for b, bar in enumerate(ex["bars"]):
        s.append(f'<measure number="{ex["first"] + b}"{' implicit="yes"' if b == 0 and "upbeat" in ex else ""}>')
        full = ex["upbeat"] if b == 0 and "upbeat" in ex else bar_len
        if b == 0:
            s.append(f'<attributes><divisions>{DIV}</divisions><key><fifths>{ex["key"]}</fifths></key><time{' symbol="common"' if ex["time"] == (4, 4) else ""}><beats>{ex["time"][0]}</beats><beat-type>{ex["time"][1]}</beat-type></time>'
                     '<staves>2</staves><clef number="1"><sign>G</sign><line>2</line></clef><clef number="2"><sign>F</sign><line>4</line></clef></attributes>')
        for v, (staff, stem, text) in enumerate(bar):
            if v:
                s.append(f"<backup><duration>{int(full * DIV)}</duration></backup>")
            notes = parse(text)
            assert sum(n[2] for n in notes) == full, (ex["first"] + b, text)
            number = sum(1 for x in bar[:v] if x[0] == staff) + 1 + (4 if staff == 2 else 0)
            for (names, marked, d, k, dot, tie, _, blue), tags in zip(notes, beams(notes), strict=True):
                dur, tail = int(d * DIV), f"<type>{TYPE[k]}</type>" + ("<dot/>" if dot else "")
                if names == ["x"]:
                    s.append(f'<note print-object="no"><rest/><duration>{dur}</duration><voice>{number}</voice>{tail}<staff>{staff}</staff></note>')
                    continue
                if names == ["R"]:
                    s.append(f'<note><rest measure="yes"/><duration>{dur}</duration><voice>{number}</voice><staff>{staff}</staff></note>')
                    continue
                if names[0][0] == "r":
                    at = f"<rest><display-step>{names[0][2]}</display-step><display-octave>{names[0][3]}</display-octave></rest>" if "@" in names[0] else "<rest/>"
                    s.append(f"<note>{at}<duration>{dur}</duration><voice>{number}</voice>{tail}<staff>{staff}</staff></note>")
                    continue
                for i, name in enumerate(names):
                    stop = name in held.get(v, ())
                    t = ('<tie type="stop"/>' if stop else "") + ('<tie type="start"/>' if tie else "")
                    td = ('<tied type="stop"/>' if stop else "") + ('<tied type="start"/>' if tie else "")
                    acc = f'<accidental cautionary="yes" parentheses="no">{ {"#": "sharp", "b": "flat"}.get(name[1], "natural") }</accidental>' if "*" in name else ""
                    s.append("<note>" + ("<chord/>" if i else "") + pitch(name.rstrip("*^")) + f"<duration>{dur}</duration>{t}<voice>{number}</voice>{tail}{acc}" + (f"<stem>{'down' if '^' in name else stem}</stem>" if stem else "") +
                             (f'<notehead color="{BLUE if blue else BLACK}">normal</notehead>' if name in marked else "") + f"<staff>{1 if '^' in name else staff}</staff>" + ("" if i else "".join(tags)) +
                             (f"<notations>{td}</notations>" if td else "") + "</note>")
                held[v] = names if tie else ()
        s.append("</measure>")
    return "".join(s) + "</part></score-partwise>"


def finish(svg, name, tie, rest=False, pairs=()):
    """The band behind the marked notes, a tie between the first two of them if asked for (below them), the size in pixels (one scale for all), the title.
    pairs: a band of its own for each two marked notes, with a "solid" or "dashed" tie above them, or None."""
    xs, ys, heads = [], [], []
    for m in re.finditer(rf'<path class="Note"[^>]*fill="(?:{BLUE}|{BLACK})"[^>]* d="([^"]*)"', svg):
        assert "transform" not in m[0]
        v = [tuple(map(float, q)) for q in re.findall(r"(-?[\d.]+),(-?[\d.]+)", m[1])]
        xs += [x for x, _ in v]
        ys += [y for _, y in v]
        heads.append((min(x for x, _ in v), max(x for x, _ in v), min(y for _, y in v), max(y for _, y in v)))
    if rest:                                                     # (the leftmost rest, for a note that is missing there)
        v = min(([tuple(map(float, q)) for q in re.findall(r"(-?[\d.]+),(-?[\d.]+)", m[1])] for m in re.finditer(r'<path class="Rest"[^>]* d="([^"]*)"', svg)), key=min)
        xs, ys = [x for x, _ in v], [y for _, y in v]
    w, h = map(float, re.search(r'viewBox="0 0 ([\d.]+) ([\d.]+)"', svg).groups())
    lines = [float(y) for y in re.findall(r'class="StaffLines"[^>]*points="[\d.]+,([\d.]+)', svg)]
    sp = (lines[4] - lines[0]) / 4                               # (a staff space)
    heads.sort()
    assert not pairs or len(heads) == 2 * len(pairs), (name, len(heads))
    band = ""
    for sx, sy in [([a, d], [t, b, u, c]) for (a, _, t, b), (_, d, u, c) in zip(heads[::2], heads[1::2])] if pairs else [(xs, ys)]:
        x0, x1, y0, y1 = min(sx) - .7 * sp, max(sx) + .7 * sp, max(0, min(sy) - 3.6 * sp), min(h, max(sy) + 3.6 * sp)
        band += f'<rect x="{x0:.0f}" y="{y0:.0f}" width="{x1 - x0:.0f}" height="{y1 - y0:.0f}" rx="{.6 * sp:.0f}" fill="#ffe9a8"/>'
    svg, n = re.subn(r'(<path class="" fill="#ffffff"[^>]*/>)', lambda m: m[1] + band, svg, count=1)
    assert n == 1, name
    if tie:
        (a, b, _, y), (c, d, _, _) = heads[:2]
        a, d, y, m = (a + b) / 2 + .1 * sp, (c + d) / 2 - .1 * sp, y + .25 * sp, (a + d) / 2 + (b - c) / 4
        svg = svg.replace("</svg>", f'<path d="M{a:.0f},{y:.0f} Q{m:.0f},{y + 1.7 * sp:.0f} {d:.0f},{y:.0f} Q{m:.0f},{y + 1.25 * sp:.0f} {a:.0f},{y:.0f} Z" fill="{BLUE}"/></svg>')
    for how, (_, b, top, _), (c, d, _, _) in zip(pairs, heads[::2], heads[1::2]):
        if how:                                                  # (from the right of the first note's stem)
            a, d, y = b + .25 * sp, (c + d) / 2 - .1 * sp, top - .25 * sp
            m, arc = (a + d) / 2, f"M{a:.0f},{y:.0f} Q{(a + d) / 2:.0f},{y - 1.7 * sp:.0f} {d:.0f},{y:.0f}"
            look = f'd="{arc} Q{m:.0f},{y - 1.25 * sp:.0f} {a:.0f},{y:.0f} Z" fill="{BLUE}"' if how == "solid" else f'd="{arc}" fill="none" stroke="{BLUE}" stroke-width="{.2 * sp:.0f}" stroke-dasharray="{.5 * sp:.0f} {.4 * sp:.0f}"'
            svg = svg.replace("</svg>", f"<path {look}/></svg>")
    k = PX / sp
    svg = re.sub(r'width="[\d.]+mm" height="[\d.]+mm"', f'width="{w * k:.0f}" height="{h * k:.0f}"', svg, count=1)
    return re.sub(r"<title>.*?</title>", f"<title>{name}</title>", svg), (round(w * k), round(h * k))


def main(mscore):
    os.makedirs(OUT, exist_ok=True)
    with tempfile.TemporaryDirectory() as tmp:
        jobs = []
        for name, ex in EXAMPLES.items():
            open(os.path.join(tmp, name + ".musicxml"), "w").write(musicxml(ex))
            jobs.append(f'{{"in": "{tmp}/{name}.musicxml", "out": "{tmp}/{name}.svg"}}')
        open(os.path.join(tmp, "jobs.json"), "w").write("[" + ",".join(jobs) + "]")
        subprocess.run([mscore, "-T", "6", "-j", os.path.join(tmp, "jobs.json")], check=True, env={**os.environ, "QT_QPA_PLATFORM": "offscreen"}, capture_output=True)
        for name in EXAMPLES:
            svg = open(os.path.join(tmp, name + "-1.svg")).read()
            svg, size = finish(svg, name, EXAMPLES[name].get("tie"), EXAMPLES[name].get("rest"), EXAMPLES[name].get("pairs", ()))
            open(os.path.join(OUT, name + ".svg"), "w").write(svg)
            print(name, size)


if __name__ == "__main__":
    main(sys.argv[1])
