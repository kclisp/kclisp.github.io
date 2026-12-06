# Decisions: sphere-packing-8

Design decisions on this page that a later reader, reviewer or agent might otherwise question or redo. Decisions about the whole repository are in [../decisions.md](../decisions.md).

- Kenny owns the page. Claude (Claude Opus 5.5) wrote it with him. Dates are Kenny's local dates (UTC−5). Works are cited as in the page's source list (§9).
- Decided:
  - "from Claude's proposal": Kenny chose what Claude proposed.
  - "delegated by Kenny": he left the choice to Claude.
  - "reviewed by Kenny: yes": he saw that specific decision and responded to it. Otherwise it is "no".
- Why: the reason given at the time, or "no reason recorded". "(reconstructed, <who>, <date>)" marks a reason supplied later. A claim made here carries its status: checked (with its script) or unchecked. Superseded entries are in the Archive at the end.
- Page terms:
  - chip: a small source label after a claim;
  - card: a pop-up with a definition or statement;
  - proof toggle: a collapsed proof under a "Proof" heading;
  - pointer: an invisible comment in the page source that points here.
- The review reports cited are unpublished. The first round's reports (2026-11-29) were not kept.

### The page is written for a reader with an undergraduate degree in pure mathematics, to standards Kenny set
- Decided:
  - Kenny, 2026-11-26: the reader.
  - Kenny, 2026-12-05 (first raised 2026-11-27): the standards, set in his corrections. They are:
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
- Decided: Claude, 2026-11-26 (the first version's plan); reviewed by Kenny: no. He changed sections, never the plan.
- Why: no reason recorded. Reconstructed (Claude, 2026-12-06):
  - §8 is there because Kenny had asked why modular forms are so powerful.
  - Modular forms are built from scratch because the reader is not assumed to know them.
- Rejected: none discussed.
- Applies to: §1–§9.

### Definitions, cited statements and equations open as cards; references to other works are plain text
- Decided:
  - Kenny, 2026-11-26: a page that makes the material, especially specialised definitions, easy to digest.
  - Claude, 2026-11-26, delegated by Kenny: the cards and the glossary. Reviewed by Kenny: yes; he asked for changes to the cards.
  - Kenny, 2026-11-28: statements the text cites, such as Corollary 7, open as cards.
  - Claude, 2026-11-28: "Theorem N", "§N" and "(Vn)" link to the page's own items, and other works stay plain text. Reviewed by Kenny: no.
  - Kenny, 2026-11-29: Wikipedia links on suitable cards.
- Why: Kenny's request, in the first part. No reason recorded for keeping other works as plain text.
- Rejected: Wikipedia links on 16 cards: they are specific to this page, or have no close article.
- Applies to: the cards; the cross-reference code in `site/app.js`.

### Where Viazovska's paper has a slip, the page follows the corrected version and says so
- Decided: Claude, 2026-11-26 (the Figure 2 caption) and 2026-11-28 (the sign of b); reviewed by Kenny: no, he did not comment on either.
- Why:
  - As printed, her Proposition 6 (V53) gives −b, the opposite of the sign she uses in Proposition 7, (V58) and (V62) (checked, numerical: `scripts/v52_sign.py`). With the page's sign, g satisfies Theorem 3's sign conditions (checked, grid of 4000 points on r ≤ 6: `scripts/numerics.py`).
  - Figure 2's constant −23328/π² should be −12960/π², as in the paper's own expansion on p. 22 (checked, numerical, at t = 3: `scripts/numerics.py`).
- Rejected: the printed sign: with it, (V62) would fail Theorem 3's sign conditions.
- Applies to: the sign-of-b note in §5.3; the erratum note in §6.3.

### From §3 on, g is a function of one variable, its radial profile; the Bessel form is not shown
- Decided: Kenny, 2026-11-27
- Why:
  - Kenny: talking about spheres is counterproductive when g depends on one non-negative variable.
  - Claude: the dimension enters only through the transform and the lattice in Poisson summation. The proof transforms only Gaussians, so the Bessel integral is irrelevant.
- Rejected:
  - talking about spheres throughout (the first version);
  - displaying the Bessel integral. It is now on the Fourier page.
- Applies to: §3 onwards.

### Fourier background is on a separate, general page
- Decided: Kenny, 2026-11-27. He suggested a new page. Claude proposed one tied to this proof and offered a general page as the alternative, and Kenny chose the general one.
- Why: Kenny's questions about the transform (what makes it special, uniqueness, intuition) went beyond this proof. No reason recorded for choosing the general page.
- Rejected:
  - a page tied to this proof: no reason recorded;
  - putting the material on this page: Kenny wanted a new page.
- Applies to: the Fourier cards; the links to the Fourier page, held back until it is published.

### Squared lengths are written |x|², never "norm"
- Decided: Claude, 2026-11-28, prompted by Kenny's question; reviewed by Kenny: no
- Why: lattice texts use "norm" for |x|², but a reader with an analysis background reads it as |x|, and the page never stated the convention.
- Rejected: "norm" in the lattice sense.
- Applies to: every squared length (pointer at §1).

### §5 leads with the sin² ansatz; the paper's contour construction is a proof toggle
- Decided: Kenny, 2026-11-28, from Claude's proposal
- Why:
  - Kenny: g looks much simpler than its construction.
  - Claude: this order takes sums of integrals out of the main line, matches Cohn's exposition, and makes §5 → §6 a straight path.
- Rejected: the paper's order, with the contour definitions (V35) and (V52) first: Kenny could not see where their integrals reappear.
- Applies to: §5.3, §5.4, §6.2.

### The sign of Q is a convention: g = P − Q, ĝ = P + Q
- Decided: Claude, 2026-11-28; reviewed by Kenny: yes. He questioned the sign note several times, and it was cut down to this.
- Why: it matches Viazovska's constants.
- Rejected:
  - Q as the −1 eigen-part: no reason recorded;
  - the claim "Q ≥ 0 for r ≥ √2": nothing used it.
- Applies to: the P/Q definition in §3; the P/Q card.

### The page uses one kernel notation, k∓; the paper's A and B appear only through a dictionary
- Decided: Kenny, 2026-11-29 (first raised 2026-11-28)
- Why:
  - Kenny asked why §6.3 and §7 used the paper's A and B rather than the page's k.
  - Claude: A and B had only been copied from the paper, and the kernels' growing parts are cleaner in k.
- Rejected: A and B in §6.3 and §7.
- Applies to: §6.3, §7, the kernel figure, the erratum. A = (2160/π)k₋ and B = (2160/π)k₊ are given where the paper is quoted.

### Source cards say whether each work is peer-reviewed
- Decided: Claude, 2026-11-29, prompted by Kenny's question; reviewed by Kenny: yes. He accepted it in his next message.
- Why: Kenny noted that a work only on arXiv is not necessarily peer-reviewed: arXiv is moderated, not refereed.
- Rejected: citing arXiv versions without their status.
- Applies to: the source cards; §9.

### §7 states the problem once, then gives all three proofs briefly
- Decided: Kenny, 2026-11-29, from Claude's proposal. Kenny had suggested Romik's and Lee's papers.
- Why:
  - §7 was one block doing four jobs.
  - It had accumulated repetition: k₋ < 0 was proved twice, and the tight end was explained three times.
  - Nothing of substance would be lost.
- Rejected: the longer §7. Romik's λ argument and the details of his tight half moved to his card.
- Applies to: §7; the Romik card.

### The main text carries the argument; side material is in cards, long derivations in proof toggles
- Decided:
  - Kenny, 2026-11-29 (first raised 2026-11-28).
  - Claude, delegated by Kenny: where the detail went each time. Reviewed by Kenny: no.
- Why: Kenny found passages too long or too complicated, among them the end of §6.3 and a passage that became the sharpness card. §7 and the elliptic-curve material have their own entries.
- Rejected: full derivations in the main line. The detail was moved, not deleted.
- Applies to: the proof toggles and the cards' details (pointer at "How to read this").

### The top of the page has no overview grid, a short "How to read this", and a sidebar showing the current section
- Decided:
  - Kenny, 2026-11-29: the cuts.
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

### The page proves "every √(2n) is an E8 length" by Proposition 8, not Lagrange's four-square theorem
- Decided: Kenny, 2026-11-29 (first raised 2026-11-27); restated 2026-12-05
- Why: Kenny: no reason recorded, beyond judging Proposition 8 better for this page. Claude, at the time:
  - Proposition 8 uses the page's own tools, and its proof uses nothing from §3.
  - Lagrange's theorem would bring in an outside result to prove what the page proves anyway.
- Rejected: Lagrange's theorem.
  - A §3 remark gave both proofs until 2026-11-29.
  - The clarity review (2026-12-04) proposed it again; Claude declined.
  - The comparison with the paper (2026-12-05) proposed it again; Claude applied it and reverted it at Kenny's instruction.
- Applies to: §1, the "Even" bullet; §3 (pointers there).

### The page states no new results from Kenny's and Claude's own investigations
- Decided: Kenny, 2026-11-29
- Why: no reason recorded.
- Rejected: Claude's conditional result on non-radial magic functions in §3.1, marked as Claude's own (Claude's proposal).
- Applies to: §3.1's note on non-radial functions; the sharpness card's d = 2 entry, which cites only published work.

### The page has no interactive figure of lattice bases
- Decided: Claude, 2026-11-29, after Kenny doubted the figure's use; reviewed by Kenny: no
- Why:
  - Its one fact is a line in the text: a change of basis divides the lattice by cz+d, so G_k picks up (cz+d)^k.
  - The rest duplicated the §4.1 explorer.
  - It was the heaviest widget on the page.
- Rejected: keeping it. Kenny had asked for graphics in general.
- Applies to: §4.3.

### Every "checked" chip is backed by a script saved in `scripts/`, and by its saved output
- Decided:
  - Claude, 2026-12-04: the saved script. Reviewed by Kenny: no.
  - Kenny, 2026-12-06, from Claude's proposal: the saved output, in `scripts/out/`, headed by the command, the date and the script's SHA-256 hash.
  - Claude, 2026-12-06: the header also names the git commit, and the scripts are committed before their outputs are saved. Reviewed by Kenny: no.
- Why:
  - Claude found a "checked" chip (on the weight −2 kernel) whose computation predated the repository and was never saved. `mero_check.py` now backs it.
  - Two reviews on 2026-12-04 then found more such chips. `elliptic_check.py` backs those.
  - The saved output: without it, a "checked" claim can't be confirmed without rerunning the script, and the hash shows when an output is stale.
  - The commit: it covers the modules a script imports (`lee_check.py`'s output depends on `numerics.py` and `series.py`), which the script's hash does not.
- Rejected: none discussed.
- Applies to: every "checked" chip; the "checked" source card; the README's list of scripts; `scripts/save_outputs.py`.

### Remarks about a proof are inside the proof, or cut
- Decided: Kenny, 2026-12-05 (first raised 2026-11-29)
- Why: no reason recorded.
- Rejected: a one-sentence summary after Theorem 2.
  - On 2026-11-29, Kenny asked whether a remark box belonged in the proof. Claude moved the box into the proof, but kept this one sentence, because the misreading it prevents comes from the theorem's statement.
  - Kenny did not reply then. On 2026-12-05 he said the sentence belongs in the proof, if anywhere, and it was removed.
- Applies to: Theorem 2 (§2); Proposition 4 (§3).

### §7.2 (the reformulation) comes before §7.3 (the three proofs)
- Decided: Claude, 2026-12-05; reviewed by Kenny: no. Kenny raised the question, but did not reply to Claude's answer.
- Why: §7.3 is written in terms that §7.2 sets up.
  - Lee's proof needs F, G, and k₊ > 0 restated as a bound on F/G.
  - Romik's proof treats the two ends that §7.2 analyses.
- Rejected: §7.3 first: it would use definitions given later.
- Applies to: §7.2, §7.3.

### The elliptic-curve proofs are in the elliptic-curve card; §4.3 keeps one paragraph
- Decided: Claude, 2026-12-05 (first raised 2026-11-28), delegated by Kenny; reviewed by Kenny: yes. He asked about the moved material's new link, so he saw the move.
- Why: the proof of the main theorem does not need the material. The clarity review (2026-12-04) and the comparison with the paper (2026-12-05) also found it unused.
- Rejected: the full proofs in §4.3.
- Applies to: §4.3; the elliptic-curve card.

### The page adds no clarifications a reader doesn't need
- Decided: Kenny, 2026-12-05. This applies his standing preference to two cases:
  - a note that the page's theorem numbers differ from the paper's;
  - a heading mapping Theorem 3's (i)–(iii) to the paper's (V3)–(V5).
- Why: Kenny judged both obvious, and asked that edits not complicate the page for its teaching purpose.
- Rejected: both clarifications. The comparison with the paper (2026-12-05) proposed them; they were added and removed the same day.
- Applies to: "How to read this"; Theorem 3 (§2.1).

### Theorem 3's non-vanishing clause is stated, but proved only as far as uniqueness needs
- Decided: Claude, 2026-12-05, delegated by Kenny (he asked Claude to check a review finding); reviewed by Kenny: no
- Why:
  - §7.1 gives g ≠ 0 for |x| > √2, and ĝ ≠ 0 for |x| > 0, away from the shells. That is all that Cohn and Elkies' uniqueness argument needs.
  - The page says which part §7.1 proves.
  - The paper covers g only for r > √2. On (0, √2), g > 0 at 4000 grid points in Claude's computation at the time (unchecked: not saved).
- Rejected: discussing the paper's gap on (0, √2): no reason recorded.
- Applies to: §2.1, after "Theorem 3 implies Theorem 1".

### Sections of other works are written "Section N" ("Sec. N" in proof labels), never "§N"
- Decided: Claude, 2026-12-05; reviewed by Kenny: no
- Why: the page links "§N" to its own section N, so "§8 of their paper" pointed to this page's §8.
- Rejected: none discussed.
- Applies to: every reference to a section of another work (pointer at the first one, in §2.1).

### Each proof states its source on its label; a std or mine chip is dropped where the statement's own proof now names its source
- Decided:
  - Kenny, 2026-12-06: proofs state where they come from.
  - Kenny, 2026-12-06, from Claude's proposal: on the toggle.
- Why:
  - A claims audit found that the chips mixed how a claim is known with where its argument came from. Kenny: proofs also come from somewhere.
  - Claude: the origin matters for credit, for scrutiny and for further reading, and the toggle is where a reader decides whether to open a proof.
- Rejected: "proved here" with no source (Claude's earlier suggestion): it would drop what the std and mine chips recorded.
- Details (Claude, 2026-12-06, reviewed by Kenny: no):
  - Labels read "after <work, locator>", "standard" or "my own". Each locator was checked against the source.
  - Source chips such as V and CE stay, because they say where a statement comes from.
- Applies to: every proof label, in toggles, inline and in cards (pointer at the first proof toggle); "How to read this"; the std and mine cards.

### The page says how it was made, in a short note under "How to read this"
- Decided: Kenny, 2026-12-06, from Claude's proposal. He accepted it before reading it, and the text was then shown to him.
- Why: the record exists to show readers how the work was made. The note names the author, Kenny's role and the review pass, and links to this file.
- Rejected: stating that every review finding was either fixed or rejected with a reason: the review reports were not kept up to date, so the record doesn't support it.
- Applies to: the note after "How to read this"; the "checked" chip's legend, which now says whether a check is exact or numerical.

## Archive

### Claims carry chips saying where they come from: std, V and other sources, checked, mine
- Decided: Claude, 2026-11-26, delegated by Kenny; reviewed by Kenny: no
- Why: when the page was first built, the chips were described as saying where each claim comes from. No further reason recorded.
- Rejected: none discussed.
- Applies to: "How to read this"; the source cards.
- Superseded by "Each proof states its source on its label", 2026-12-06.
