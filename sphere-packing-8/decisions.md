# Decisions: sphere-packing-8

Design decisions on this page that a later reader, reviewer or agent might otherwise question or redo. Decisions about the whole repository are in [../decisions.md](../decisions.md).

- Kenny owns the page. Claude (Claude Opus 5.5) wrote it with Kenny. Dates are Kenny's local dates (UTC−5). Works are cited as in the page's source list (§9).
- Decided:
  - "from Claude's proposal": Kenny chose what Claude proposed, before it was carried out.
  - "delegated by Kenny": Kenny left the choice to Claude.
  - "reviewed by Kenny: yes": for Claude's decisions, Kenny explicitly approved, rejected or changed that specific decision after it was stated; for Kenny's own, Kenny confirmed that the entry records what Kenny decided and why. Otherwise it is "no".
- Why: the reason given at the time, or "no reason recorded". "(reconstructed, <who>, <date>)" marks a reason supplied later. A claim made here carries its status: checked (with its script) or unchecked.
- The file describes the page as it is. A replaced decision survives as a Rejected line of the entry that replaced it; the git history keeps the old entries.
- Page terms:
  - chip: a small source label after a claim;
  - card: a pop-up with a definition or statement;
  - proof toggle: a collapsed proof under a "Proof" heading;
  - pointer: an invisible comment in the page source that points here.
- The review reports cited are unpublished. The first round's reports (2026-11-29) were not kept.

## The page as a whole

### The page is written for a reader with an undergraduate degree in pure mathematics, to standards Kenny set
- Decided:
  - Kenny, 2026-11-26: the reader; reviewed by Kenny: no.
  - Kenny, 2026-12-05: the standards, set in Kenny's corrections; reviewed by Kenny: no. They are:
    - define every notion;
    - arguments, not approximations;
    - say why things hold;
    - linear order, with no forward references;
    - nothing obvious or redundant;
    - plain prose, with no stock phrases.
- Why: no reason recorded.
- Rejected: none discussed.
- Applies to: the whole page; the brief given to reviewers.

### The page covers the whole proof, builds modular forms from scratch, and explains why modular forms are powerful
- Decided: Claude, 2026-11-26 (the first version's plan); reviewed by Kenny: no. Kenny changed sections, never the plan.
- Why: no reason recorded. Reconstructed (Claude, 2026-12-06):
  - §8 is there because Kenny had asked why modular forms are so powerful.
  - Modular forms are built from scratch because the reader is not assumed to know them.
- Rejected: none discussed.
- Applies to: §1–§9.

### The page states no new results from Kenny's and Claude's own investigations
- Decided: Kenny, 2026-11-29; reviewed by Kenny: no
- Why: no reason recorded.
- Rejected: Claude's conditional result on non-radial magic functions in §3.1, marked as Claude's own (Claude's proposal).
- Applies to: §3.1's note on non-radial functions; the sharpness card's d = 2 entry, which cites only published work.

### The page adds no clarifications a reader doesn't need
- Decided: Kenny, 2026-12-05; reviewed by Kenny: no. This applies Kenny's standing preference to two cases:
  - a note that the page's theorem numbers differ from the paper's;
  - a heading mapping Theorem 3's (i)–(iii) to the paper's (V3)–(V5).
- Why: Kenny judged both obvious, and asked that edits not complicate the page for its teaching purpose.
- Rejected: both clarifications: proposed by the comparison with the paper (2026-12-05); applied and reverted the same day.
- Applies to: "How to read this"; Theorem 3 (§2.1).

### The page says how it was made, in a short note under "How to read this"
- Decided: Kenny, 2026-12-06, from Claude's proposal; reviewed by Kenny: no. The wording: Claude; reviewed by Kenny: no.
- Why: the record exists to show readers how the work was made.
- Rejected: stating that every review finding was either fixed or rejected with a reason: the review reports were not kept up to date, so the record doesn't support it.
- Applies to: the note after "How to read this"; the "checked" chip's legend (exact or numerical).

## Structure and presentation

### The top of the page has no overview grid, a short "How to read this", and a sidebar showing the current section
- Decided:
  - Kenny, 2026-11-29: the cuts; reviewed by Kenny: no.
  - Claude and a UI reviewer: the details. Reviewed by Kenny: no.
- Why:
  - The grid duplicated the contents sidebar, and its blurbs restated the section titles.
  - The sentence saying that (Vn) are the paper's equation numbers repeated what the V chips and the source card say.
  - The figures introduce themselves.
- Rejected:
  - a two-column overview;
  - that sentence;
  - a list of the figures.
- Applies to: the top of `site/index.html`; the sidebar.

### Definitions, cited statements and equations open as cards; references to other works are plain text
- Decided:
  - Kenny, 2026-11-26: a page that makes the material, especially specialised definitions, easy to digest; reviewed by Kenny: no.
  - Claude, 2026-11-26, delegated by Kenny: the cards and the glossary. Reviewed by Kenny: yes; Kenny asked for changes to the cards.
  - Kenny, 2026-11-28: statements the text cites, such as Corollary 7, open as cards; reviewed by Kenny: no.
  - Claude, 2026-11-28: "Theorem N", "§N" and "(Vn)" link to the page's own items, and other works stay plain text. Reviewed by Kenny: no.
  - Kenny, 2026-11-29: Wikipedia links on suitable cards; reviewed by Kenny: no.
- Why: Kenny's request, in the first part. No reason recorded for keeping other works as plain text.
- Rejected: Wikipedia links on 16 cards: they are specific to this page, or have no close article.
- Applies to: the cards; the cross-reference code in `site/app.js`.

### Fourier background is on a separate, general page, which this page links to only once it is published
- Decided: Kenny, 2026-11-27: a separate page (Kenny's suggestion), and a general one (the alternative Claude offered to its own proposal); reviewed by Kenny: no.
- Why: Kenny's questions about the transform (what makes it special, uniqueness, intuition) went beyond this proof. No reason recorded for choosing the general page.
- Rejected:
  - a page tied to this proof (Claude's proposal): no reason recorded;
  - putting the material on this page: Kenny wanted a new page.
- Applies to: the Fourier cards; links to the Fourier page (none while it is unpublished; see ../decisions.md).

### A term with a card is linked at its first use in each subsection, if an earlier subsection used it
- Decided:
  - Kenny, 2026-12-06, from Claude's proposal: the rule; and, at Kenny's suggestion, a script that checks it; reviewed by Kenny: no.
  - Claude, 2026-12-06: "earlier subsection" for the proposal's "earlier section", and the exceptions; `tools/term_links.py` gives both. Reviewed by Kenny: no.
- Why: Kenny: hover on terms outside formulas probably suffices, and the page wasn't fully doing it. Claude: the rule targets the places readers jump to from the contents and § links, and avoids clutter where the text introduces a term.
- Rejected: hover cards on symbols inside formulas: Kenny judged hover on terms in prose enough.
- Applies to: the term links in the main text (pointer at "How to read this"); `tools/term_links.py`.

### The main text carries the argument; side material is in cards, long derivations in proof toggles
- Decided:
  - Kenny, 2026-11-29; reviewed by Kenny: no.
  - Claude, delegated by Kenny: where the detail went each time. Reviewed by Kenny: no.
- Why: Kenny found passages too long or too complicated, among them the end of §6.3 and a passage that became the sharpness card. §7 and the elliptic-curve material have their own entries.
- Rejected: full derivations in the main line. The detail was moved, not deleted.
- Applies to: the proof toggles and the cards' details (pointer at "How to read this").

### Remarks about a proof are inside the proof, or cut
- Decided: Kenny, 2026-12-05; reviewed by Kenny: no
- Why: no reason recorded.
- Rejected: a one-sentence summary after Theorem 2. Claude kept it when moving a remark box into the proof (2026-11-29), because the misreading it prevents comes from the theorem's statement. Kenny: it belongs in the proof, if anywhere.
- Applies to: Theorem 2 (§2); Proposition 4 (§3).

### The elliptic-curve proofs are in the elliptic-curve card; §4.3 keeps one paragraph
- Decided: Claude, 2026-12-05, delegated by Kenny; reviewed by Kenny: yes, 2026-12-07 (Kenny: "i approved the move"); the record had shown only Kenny's question about the new link, 2026-12-05.
- Why: the proof of the main theorem does not need the material. The clarity review (2026-12-04) and the comparison with the paper (2026-12-05) also found it unused.
- Rejected: the full proofs in §4.3.
- Applies to: §4.3; the elliptic-curve card.

### The page has no interactive figure of lattice bases
- Decided: Claude, 2026-11-29, after Kenny doubted the figure's use; reviewed by Kenny: no
- Why:
  - Its one fact is a line in the text: a change of basis divides the lattice by cz+d, so G_k picks up (cz+d)^k.
  - The rest duplicated the §4.1 explorer.
  - It was the heaviest widget on the page.
- Rejected: keeping it. Kenny had asked for graphics in general.
- Applies to: §4.3.

### §5 leads with the sin² ansatz; the paper's contour construction is a proof toggle
- Decided: Kenny, 2026-11-28, from Claude's proposal; reviewed by Kenny: no
- Why:
  - Kenny: g looks much simpler than its construction.
  - Claude: this order takes sums of integrals out of the main line, matches Cohn's exposition, and makes §5 → §6 a straight path.
- Rejected: the paper's order, with the contour definitions (V35) and (V52) first: Kenny could not see where their integrals reappear.
- Applies to: §5.3, §5.4, §6.2.

### Two figures in §5 are interactive: a Gaussian with draggable complex width, and the contour figure
- Decided:
  - Kenny, 2026-12-06, from Claude's proposal; reviewed by Kenny: no.
  - Claude, 2026-12-06: the contour figure is drawn to scale (its caption says why). Reviewed by Kenny: no.
- Why: §5.1, where the Fourier transform turns out to act on widths as S, was text only; and the pairing of paths under S in the contour figure, which is what makes the eigenfunctions work, was static.
- Rejected:
  - A playground for building an auxiliary function in §2–3: Kenny doubted its use, and Claude agreed. Its lesson, that the zeros must sit at the lattice distances, follows from Poisson summation (§3), and it would cost about a day.
  - Self-check questions with hidden answers: Kenny judged them not needed.
- Applies to: the §5.1 widget and the contour figure in Theorem 9's proof (comments there); widgets.js.

### §7 states the problem once, then gives all three proofs briefly
- Decided: Kenny, 2026-11-29, from Claude's proposal; reviewed by Kenny: no. Kenny had suggested Romik's and Lee's papers.
- Why:
  - §7 was one block doing four jobs.
  - It had accumulated repetition: k₋ < 0 was proved twice, and the tight end was explained three times.
  - Nothing of substance would be lost.
- Rejected: the longer §7. Romik's λ argument and the details of the tight half of Romik's proof moved to the Romik card.
- Applies to: §7; the Romik card.

### §7.2 (the reformulation) comes before §7.3 (the three proofs)
- Decided: Claude, 2026-12-05; reviewed by Kenny: no. Kenny raised the question, but did not reply to Claude's answer.
- Why: §7.3 is written in terms that §7.2 sets up.
  - Lee's proof needs F, G, and k₊ > 0 restated as a bound on F/G.
  - Romik's proof treats the two ends that §7.2 analyses.
- Rejected: §7.3 first: it would use definitions given later.
- Applies to: §7.2, §7.3.

### The k∓ widget also plots F/G against 18/π², and the gap below 18/π² on a log scale
- Decided: Kenny, 2026-12-06, from Claude's proposal; reviewed by Kenny: no
- Why: §7.2 states the hard inequality as F/G < 18/π², with equality in the limit y → 0, but the widget plotted only k₊, which is large and positive near that end; the tightness was invisible.
- Rejected: none discussed.
- Applies to: the k∓ widget in §7.2 (comment there); `scripts/gen_data.py`, which says how the values are computed.

## Notation

### Squared lengths are written |x|², never "norm"
- Decided: Claude, 2026-11-28, prompted by Kenny's question; reviewed by Kenny: no
- Why: lattice texts use "norm" for |x|², but a reader with an analysis background reads it as |x|, and the page never stated the convention.
- Rejected: "norm" in the lattice sense.
- Applies to: every squared length (pointer at §1).

### From §3 on, g is a function of one variable, its radial profile; the Bessel form is not shown
- Decided: Kenny, 2026-11-27; reviewed by Kenny: no
- Why:
  - Kenny: talking about spheres is counterproductive when g depends on one non-negative variable.
  - Claude: the dimension enters only through the transform and the lattice in Poisson summation. The proof transforms only Gaussians, so the Bessel integral is irrelevant.
- Rejected:
  - talking about spheres throughout (the first version);
  - displaying the Bessel integral. It is now on the Fourier page.
- Applies to: §3 onwards.

### The sign of Q is a convention: g = P − Q, ĝ = P + Q
- Decided: Claude, 2026-11-28; reviewed by Kenny: yes. Kenny asked two questions about the eigen-split passage, then said of the sign note "seems too long then. redundant.", and it was cut down to this.
- Why: it matches Viazovska's constants.
- Rejected:
  - Q as the −1 eigen-part: no reason recorded;
  - the claim "Q ≥ 0 for r ≥ √2": nothing used it.
- Applies to: the P/Q definition in §3; the P/Q card.

### The page uses one kernel notation, k∓; the paper's A and B appear only through a dictionary
- Decided: Kenny, 2026-11-29; reviewed by Kenny: no
- Why:
  - Kenny asked why §6.3 and §7 used the paper's A and B rather than the page's k.
  - Claude: A and B had only been copied from the paper, and the kernels' growing parts are cleaner in k.
- Rejected: A and B in §6.3 and §7.
- Applies to: §6.3, §7, the kernel figure, the erratum. A = (2160/π)k₋ and B = (2160/π)k₊ are given where the paper is quoted.

### Sections of other works are written "Section N" ("Sec. N" in proof labels), never "§N"
- Decided: Claude, 2026-12-05; reviewed by Kenny: no
- Why: the page links "§N" to its own section N, so "§8 of their paper" pointed to this page's §8.
- Rejected: none discussed.
- Applies to: every reference to a section of another work (pointer at the first one, in §2.1).

## Content and sources

### The page proves "every √(2n) is an E8 length" by Proposition 8, not Lagrange's four-square theorem
- Decided: Kenny, 2026-11-29; restated 2026-12-05; reviewed by Kenny: no
- Why: Kenny: no reason recorded, beyond judging Proposition 8 better for this page. Claude, at the time:
  - Proposition 8 uses the page's own tools, and its proof uses nothing from §3.
  - Lagrange's theorem would bring in an outside result to prove what the page proves anyway.
- Rejected:
  - Lagrange's theorem: proposed again twice (2026-12-04, 2026-12-05); applied once and reverted at Kenny's instruction.
  - the earlier §3 remark giving both proofs: replaced by this decision.
- Applies to: §1, the "Even" bullet; §3 (pointers there).

### Theorem 3's non-vanishing clause is stated, but proved only as far as uniqueness needs
- Decided: Claude, 2026-12-05, delegated by Kenny (Kenny asked Claude to check a review finding); reviewed by Kenny: no
- Why: Cohn and Elkies' uniqueness argument needs no more, and the page says which part §7.1 proves. On (0, √2), which the paper doesn't cover, g > 0 at 4000 grid points in Claude's computation at the time (unchecked: not saved).
- Rejected: discussing the paper's gap on (0, √2): no reason recorded.
- Applies to: §2.1, after "Theorem 3 implies Theorem 1".

### Where Viazovska's paper has a slip, the page follows the corrected version and says so
- Decided: Claude, 2026-11-26 (the Figure 2 caption) and 2026-11-28 (the sign of b); reviewed by Kenny: no; Kenny did not comment on either.
- Why: the page's sign of b is the one her later equations and Theorem 4 use, and Figure 2's constant disagrees with her own expansion. The notes in §5.3 and §6.3 give the evidence, with their checked chips.
- Rejected: the printed sign: with it, (V62) would fail Theorem 3's sign conditions.
- Applies to: the sign-of-b note in §5.3; the erratum note in §6.3.

### Each proof states its source on its label; a std or mine chip is dropped where the statement's own proof now names its source
- Decided:
  - Kenny, 2026-12-06: proofs state where they come from; on the toggle, from Claude's proposal; reviewed by Kenny: no.
  - Claude, 2026-12-06: the wording (see "How to read this"); and source chips such as V and CE stay, because they say where a statement comes from. Reviewed by Kenny: no.
- Why: a claims audit found that the chips mixed how a claim is known with where its argument came from. Kenny: proofs also come from somewhere. Claude: the toggle is where a reader decides whether to open a proof.
- Rejected:
  - "proved here" with no source (Claude's earlier suggestion): it would drop what the std and mine chips recorded.
  - the earlier rule that chips, std and mine among them, say where each claim comes from (Claude, 2026-11-26, delegated by Kenny; reviewed by Kenny: no): replaced for the reason above.
- Applies to: every proof label, in toggles, inline and in cards (pointer at the first proof toggle; each locator was checked against its source); "How to read this"; the std and mine cards.

### Source cards say whether each work is peer-reviewed
- Decided: Claude, 2026-11-29, prompted by Kenny's question; reviewed by Kenny: no. Kenny replied "ok." to a message that stated only that the Lee card and §9 now give the acceptance note, not this rule.
- Why: Kenny noted that a work only on arXiv is not necessarily peer-reviewed: arXiv is moderated, not refereed.
- Rejected: citing arXiv versions without their status.
- Applies to: the source cards; §9.

### The source list points to two other complete expositions: Slipper's thesis and Romik's textbook
- Decided: Kenny, 2026-12-06, from Claude's proposal; reviewed by Kenny: no.
- Why: Kenny asked what value the page brings. A reader should know that these expositions of the whole proof exist; the page cited neither as one.
- Rejected: none discussed.
- Applies to: §9 (comment there). The chapters named there were checked against each work's table of contents.

## Verification

### Every "checked" chip is backed by a script saved in `scripts/`, and by its saved output
- Decided:
  - Claude, 2026-12-04: the saved script. Reviewed by Kenny: no.
  - Kenny, 2026-12-06, from Claude's proposal: the saved output, in `scripts/out/`, headed by the command, the date and the script's SHA-256 hash; reviewed by Kenny: no.
  - Claude, 2026-12-06: the header also names the git commit. Reviewed by Kenny: no.
- Why:
  - Claude found a "checked" chip (on the weight −2 kernel) whose computation predated the repository and was never saved, and two reviews on 2026-12-04 found more.
  - The saved output: without it, a "checked" claim can't be confirmed without rerunning the script, and the header shows when an output is stale. `scripts/save_outputs.py` says what the hash and the commit each cover.
- Rejected: none discussed.
- Applies to: every "checked" chip; the "checked" source card; the README's list of scripts; `scripts/save_outputs.py`.
