# Decisions: wrong notes in DCML's English and French Suites

Decisions that apply to this page. Those for the whole repository are in [../decisions.md](../decisions.md), with the key to "Decided" and "reviewed by Kenny".

- Kenny owns the page. Claude (Claude Opus 5.6) built it with Kenny. Dates are Kenny's local dates (UTC−5).
- Unpublished material: the corpus's own notes and corrections, where each bar's readings are recorded, and the scripts that made this page's data, pictures and engravings from them.

## The page

### Other differences are listed too, closed at first and without patches
- Decided: Kenny, 2026-12-24 ("could be default off, and any ones I haven't reviewed could be marked"; "as pointers for others, not necessarily forcing DCML to review"); how they are shown: Claude, 2026-12-25; reviewed by Kenny: no.
- What: 285 bars in which DCML and the NBA differ in a length, a tie, a note's place in the bar, or a note that only one of them has. 135 are errors and 150 edition differences, by the page's own rule (an error is in none of the editions compared). 81 weren't fully checked by Kenny and were marked "unchecked" (106 until his answers of 2026-12-25, which confirmed 24).
- Then: Kenny answered all 81 on 2026-12-25 and 2026-12-26: 79 "right", one "wrong" (BWV 812 Courante m. 14: DCML has the copies' reading), one "can't see" (BWV 813 Allemande m. 15, the only bar still marked "unchecked"). "Right" means that the page tells the difference correctly, not that the NBA is right. At 12 bars he added "check sources": the copies on disk were read for 7 of them [read by a subagent that wasn't told the editions' readings; all but one looked at by Claude]; 5 wait for scans from the Berlin library.
- Published with a link to the corrected scores: Kenny, 2026-12-26 ("you can publish"). BWV 813 Allemande m. 15 stays "unchecked" until a copy of its last bars is seen (Kenny, the same day: "how can i answer without any manuscript?").
- Now (2026-12-26): 281 bars, 133 errors and 148 edition differences. Gone, because our text now has DCML's reading: BWV 812 Courante m. 14 and Sarabande mm. 3 and 6; gone, because we follow neither: BWV 808 Prelude m. 33, told on the first page; BWV 808 Gavotte II m. 4, told at m. 16, where the difference is. New: BWV 812 Allemande m. 4, where our text now follows the NBA. Four statements about the BGA were wrong and are corrected (BWV 807 Agréments m. 20, BWV 808 Agréments m. 18, BWV 812 Sarabande m. 20, BWV 813 Sarabande m. 23).
- How the two groups were told apart: at many bars nobody had yet read the BGA or Version A, and an unread edition would have made edition differences look like errors. Claude read the BGA at 87 of these bars and Version A at 50, on 2026-12-25; that moved 61 bars from "error" to "edition difference". No second reader has checked these readings. Where Version A already has DCML's reading, the BGA was not read, and the bar says so.
- Why no patch: each of these changes adds, removes or resizes notes and rests, and would need its own check in MuseScore. Not worth it before DCML shows interest.
- Left out, because they aren't differences between DCML and the NBA's text: the corpus's own choices against the NBA (the last chords of repeated parts held to the bar's end, and a few places where we think the NBA is wrong), five bars where DCML only has a sign that the NBA's editor added (BWV 811 Prelude mm. 51 and 160, BWV 811 Courante m. 32, BWV 812 Courante m. 5, BWV 816 Loure m. 10), DCML's grace notes, and voices and staves.
- Checked (Claude, 2026-12-25): every listed note that DCML has is in its `notes/` tables at the place, with the length and tie given; every listed note is drawn and coloured in its engraving; the NBA's pictures of 129 bars, those with ties and those without a written NBA reading, were compared with their tables.
- Applies to: `other.json`; `img/*-other_NBA.png`; `engr/*-other.svg`; the list's two last groups.

### Where the NBA is wrong and DCML right, the difference is left out
- Decided: Kenny, 2026-12-25, that the NBA is wrong at BWV 811 Prelude mm. 2 and 20 and BWV 806 Courante II m. 21 (`../nba-errata/decisions.md`); leaving them out here, as BWV 807 Prelude m. 63 already was: Claude; reviewed by Kenny: no.
- Why: the page tells DCML what to look at, and there it has nothing to correct.
- What changed: 806 Courante II m. 21 is gone. 811 Prelude mm. 2 and 20 stay for their other difference, without the tie into m. 2 and the dot in m. 20, and say in a sentence what the NBA has there. What is left of m. 2 is in both editions, so it is now an error. The first page named all seven such places, and links the NBA page. At the eighth place on that page, BWV 808 Prelude m. 6, DCML has the NBA's reading.
- Then (Claude, 2026-12-26; reviewed by Kenny: no): twelve bars, compared by program at every place of the NBA page. BWV 816 Courante m. 1 stays on the list for the three notes DCML lacks, and says that the NBA's quarter notes are probably wrong. BWV 816 Courante m. 16 is told on the first page: DCML shares the NBA's missing D4.
- Applies to: `other.json` (`nba_error`); the first page's paragraph on what was left out.

### Two more wrong pitches, found with another digital edition
- Decided: Kenny, 2026-12-25 ("agreed"), from Claude's finding: BWV 815 Courante m. 6 (two bass notes in the wrong order) and BWV 817 Allemande m. 21 (the last bass note).
- Why: Kenny asked for a digital edition of BWV 812, 813 and 815, which had none independent of DCML's. The musescore.com scores in the PDMX dataset cover all twelve suites. They aren't a better text than DCML's: they differ from the NBA in more pitches, and name no edition. But they share few of DCML's mistakes, so they work as a second opinion.
- Why both were missed: the comparison with the NBA looked at a bar's notes as a set, so two notes in the wrong order looked right; and Claude had misread the NBA in BWV 817 Allemande m. 21 on 2026-12-06. Note order has since been compared in the 2,677 bars where the software's reading allows it: no other case.
- Applies to: those two bars; the counts in "What this misses" on the first page.

### BWV 807 Agréments m. 8: the BGA has no lower voice there
- Decided: Claude, 2026-12-24, after Kenny asked for a check of the bar's sources; reviewed by Kenny: no.
- Why: the page gave the BGA's reading as B4, but the BGA prints only this movement's melody, and its B4 is the melody's first note. The bar stays an error: Krebs's copy (Berlin, P 803), which the NBA's critical report calls the only source with the complete movement, has C5 in the melody and B4 below it, as the NBA prints; none of the copies and editions we looked at has DCML's two C5s. The melody's first note does vary: C5 in Kayser's, Bammler's and Krebs's copies, B4 in others by the critical report (p. 131).
- Applies to: that bar's BGA column and remark.

### DCML gets an issue on its repository and this page beside it
- Decided:
  - Kenny, 2026-12-07 and 2026-12-08, from Claude's proposal: an issue with a page, not a pull request; the page hosted, not attached.
  - Kenny, 2026-12-24 ("my page is fine"): hosted on this site.
- Why: Claude's: which edition to follow where the NBA and the BGA differ is DCML's to decide, and a pull request would have to change their MuseScore files and everything derived from them.
- Then: Kenny plans to write the issue personally, to keep it free of AI (2026-12-24); the patch below makes a pull request possible, if DCML wants one.
- Rejected: a pull request; an attached file.
- Applies to: this folder; the issue's text links each bar to its place here.

### DCML can download the changes it agrees with as one patch
- Decided: Kenny, 2026-12-24 ("could we offer an easy way for them to apply diffs of any errors that they agree with on the website?", then "yes" to Claude's proposal of tick boxes and one download); the form Claude's.
- Why: Kenny's: to be as helpful to DCML as possible. Claude's, for the form: DCML judges bar by bar, so the unit is a bar; the errors are all ticked at first, since the page calls them errors.
- Then: Kenny, 2026-12-24 ("can you put tick boxes for the edition differences (and then also on the headers to switch a category on/off)"): both groups have tick boxes, and each heading switches its group. Claude's: the edition differences are off at first, because which edition to follow is DCML's choice; BWV 816 Bourrée m. 15, which has notes of both kinds, is in both groups; BWV 816 Sarabande m. 38 has no box, because its listed notes alone would put Version B's left hand under Version A's right hand.
- The patch changes only `<pitch>` and `<tpc>` in `MS3/*.mscx`, the files DCML edits. DCML's own tool, `ms3 review`, writes the tables and review files from these (checked in its source, version 2.5.4, and in DCML's `.pre-commit-config.yaml`), so they are left to it.
- Checked (Claude, 2026-12-24): ten selections downloaded through the page, from one bar to all 85, applied to a clean copy of version 2.2 with `git apply` or `patch`; reading the scores back, only the listed notes had changed. With everything ticked, all 48 corrected movements opened in MuseScore 4.7.3: 129 pitches changed, and every printed accidental agrees with its note. Not checked: MuseScore 3.6.2, which DCML uses.
- Applies to: `patches.json`; the tick boxes and "Download patch" in `index.html`; "Correcting the scores" on the first page.

### Each note has DCML's harmony label beside it
- Decided: Kenny, 2026-12-24 ("adding their harmony label is also fine"), from Claude's proposal.
- Why: Claude's: DCML's harmonic analysis was made from these notes, so a wrong note can have led to a wrong label. A bar says so when the label's chord contains DCML's note but not the NBA's (30 of the 94 errors). That is a hint, not a finding: the NBA's note can also be a passing note under a right label.
- How: the label is the last one at or before the note in DCML's `harmonies/`; its chord is taken from DCML's own tables.
- Applies to: `label`, `key` and `only_dcml` in `items.json`; the table's "label" column.

### It covers wrong pitches and spellings, and keeps errors apart from edition differences
- Decided: Kenny, 2026-12-07 (only "the wrong notes/enharmonics") and 2026-12-08 (the edition differences stay, for information).
- Why: Kenny's: these are worth sending without waiting for the rest. Claude's, for the two groups: DCML names no source for its notes, and its text agrees now with one edition, now with the other (Kenny pointed this out again on 2026-12-24, when Claude had called the BGA its source), so a note is called an error only if none of the editions compared has it.
- Then (Claude, 2026-12-24, after a fresh reviewer agent's report; reviewed by Kenny: no): BWV 812 Courante m. 15 moved from the errors to the edition differences, because the NBA's earlier Version A has DCML's note; the text says that Version A agrees with DCML at most of the edition differences.
- Then: Kenny, 2026-12-24: the other differences from the NBA that we have found (rhythms, ties, missing and extra notes; about 300 bars) go on the page too, off by default. Built on 2026-12-25: the entry above.
- Rejected: waiting until rhythms, ties and voices are done.
- Applies to: `items.json`; the list's first two groups.

### The methods are explained in a few sentences, here and in the issue
- Decided: Kenny, 2026-12-24 ("we should concisely explain the methods"); the wording Claude's; reviewed by Kenny: no.
- Then: Kenny, 2026-12-24, asked about three phrases; reworded by Claude (reviewed by Kenny: no). "Suspect" is now defined. The statistical model is no longer mentioned (Kenny: "I read through some of them, mostly unrelated to the mode[l]. we probably don't really need to mention the model, since we applied a general review"); it had led to a few of the first finds, and both general comparisons flag those bars too [checked]. How far each comparison would have got alone is given in numbers, counted on DCML's unchanged text after Kenny asked whether the digital editions had helped. For BWV 812, 813 and 815, the text says why another digital edition didn't help: the only one we found has the same wrong notes (all 14 of this page's in those suites).
- Then: Kenny, 2026-12-25, on how the editions for BWV 812, 813 and 815 were found: "the history is probably not needed?" It is gone. The two comparisons were counted again by Claude over all 69 bars, with the musescore.com scores among the digital editions: they differ from DCML at 68 (all but BWV 812 Allemande m. 2), the software's reading at 55, and one or the other at all 69 [checked]. The counts are of bars already found, mostly by these same comparisons, so they don't say how many errors are left. New wording by Claude; reviewed by Kenny: no.
- Why: no reason recorded. Claude's reasons for what they contain: who read the scans and who confirmed the readings tells DCML how far to trust the list, and what the methods miss tells them that it isn't complete.
- Applies to: "Methods" on the first page; the same section of the issue.

### Every bar was checked by Kenny before publication
- Decided: Kenny, 2026-12-08 ("I'll need to check over each of them").
- Why: no reason recorded.
- Then: Kenny, 2026-12-24: the other differences (`other.json`) may go up unreviewed, if they are marked.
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
