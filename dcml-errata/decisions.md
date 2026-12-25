# Decisions: wrong notes in DCML's English and French Suites

Decisions that apply to this page. Those for the whole repository are in [../decisions.md](../decisions.md), with the key to "Decided" and "reviewed by Kenny".

- Kenny owns the page. Claude (Claude Opus 5.6) built it with Kenny. Dates are Kenny's local dates (UTC−5).
- Unpublished material: the corpus's own notes and corrections, where each bar's readings are recorded, and the scripts that made this page's data, pictures and engravings from them.

## The page

### DCML gets an issue on its repository and this page beside it
- Decided:
  - Kenny, 2026-12-07 and 2026-12-08, from Claude's proposal: an issue with a page, not a pull request; the page hosted, not attached.
  - Kenny, 2026-12-24 ("my page is fine"): hosted on this site.
- Why: Claude's: which edition to follow where the NBA and the BGA differ is DCML's to decide, and a pull request would have to change their MuseScore files and everything derived from them.
- Then: Kenny plans to write the issue personally, to keep it free of AI (2026-12-24); the patch below makes a pull request possible, if DCML wants one.
- Rejected: a pull request; an attached file.
- Applies to: this folder; the issue's text links each bar to its place here.

### DCML can download the errors it agrees with as one patch
- Decided: Kenny, 2026-12-24 ("could we offer an easy way for them to apply diffs of any errors that they agree with on the website?", then "yes" to Claude's proposal of tick boxes and one download); the form Claude's.
- Why: Kenny's: to be as helpful to DCML as possible. Claude's, for the form: DCML judges bar by bar, so the unit is a bar; all are ticked at first, since the page calls them all errors.
- The patch changes only `<pitch>` and `<tpc>` in `MS3/*.mscx`, the files DCML edits. DCML's own tool, `ms3 review`, writes the tables and review files from these (checked in its source, version 2.5.4, and in DCML's `.pre-commit-config.yaml`), so they are left to it. The edition differences are left out, because which edition to follow is DCML's choice.
- Checked (Claude, 2026-12-24): nine selections downloaded through the page, from one bar to all 67, applied to a clean copy of version 2.2 with `git apply` or `patch`; reading the scores back, only the listed notes had changed. All 38 corrected movements opened in MuseScore 4.7.3: 91 pitches changed, and every printed accidental agrees with its note. Not checked: MuseScore 3.6.2, which DCML uses.
- Applies to: `patches.json`; the tick boxes and "Download patch" in `index.html`; "Correcting the scores" on the first page.

### Each note has DCML's harmony label beside it
- Decided: Kenny, 2026-12-24 ("adding their harmony label is also fine"), from Claude's proposal.
- Why: Claude's: DCML's harmonic analysis was made from these notes, so a wrong note can have led to a wrong label. A bar says so when the label's chord contains DCML's note but not the NBA's (30 of the 91 errors). That is a hint, not a finding: the NBA's note can also be a passing note under a right label.
- How: the label is the last one at or before the note in DCML's `harmonies/`; its chord is taken from DCML's own tables.
- Applies to: `label`, `key` and `only_dcml` in `items.json`; the table's "label" column.

### It covers wrong pitches and spellings, and keeps errors apart from edition differences
- Decided: Kenny, 2026-12-07 (only "the wrong notes/enharmonics") and 2026-12-08 (the edition differences stay, for information).
- Why: Kenny's: these are worth sending without waiting for the rest. Claude's, for the two groups: DCML names no source for its notes, and its text agrees now with one edition, now with the other (Kenny pointed this out again on 2026-12-24, when Claude had called the BGA its source), so a note is called an error only if none of the editions compared has it.
- Then (Claude, 2026-12-24, after a fresh reviewer agent's report; reviewed by Kenny: no): BWV 812 Courante m. 15 moved from the errors to the edition differences, because the NBA's earlier Version A has DCML's note; the text says that Version A agrees with DCML at most of the edition differences.
- Rejected: waiting until rhythms, ties and voices are done.
- Applies to: `items.json`; the list's two groups.

### The methods are explained in a few sentences, here and in the issue
- Decided: Kenny, 2026-12-24 ("we should concisely explain the methods"); the wording Claude's; reviewed by Kenny: no.
- Why: no reason recorded. Claude's reasons for what they contain: who read the scans and who confirmed the readings tells DCML how far to trust the list, and what the methods miss tells them that it isn't complete.
- Applies to: "Methods" on the first page; the same section of the issue.

### Every bar was checked by Kenny before publication
- Decided: Kenny, 2026-12-08 ("I'll need to check over each of them").
- Why: no reason recorded.
- Applies to: every bar in `items.json`. The answers are kept with the corpus, unpublished.

### The editions are shown in cuts from their scans, and DCML's notes are engraved twice
- Decided: Kenny, 2026-12-08, that both editions, Version A for the French Suites, and DCML's score with and without the corrections are shown side by side; the rest Claude.
- Why: Claude's: the reader has to judge a printed reading, so the print itself is shown. In the engravings the upper staves differ from the lower only at the table's notes. A bar can differ from the NBA in other ways too; since Kenny's question about BWV 816 Sarabande m. 38 (2026-12-24, "right hand should also change?"), such a bar says what else differs. The pictures don't call the upper staves "corrected", since some bars list edition differences.
- Rejected: engraving the editions' readings, as `../nba-errata/` does. That page needs only a few examples; here the print is the evidence.
- Applies to: `img/`, `engr/`.

### The page is dark, with the scores on white, and marks the NBA's notes blue and DCML's red
- Decided: Claude, 2026-12-24, after Kenny's standing preference for dark pages; reviewed by Kenny: no.
- Why: no reason recorded for the dark page. The two colours are also told apart by position (the NBA's notes above, DCML's below) and by the table's headings, for readers who can't tell colours apart.
- Applies to: `index.html`.
