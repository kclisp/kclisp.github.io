# Decisions: suspected errors in the New Bach Edition's English and French Suites

Decisions that apply to this page. Those for the whole repository are in [../decisions.md](../decisions.md), with the key to "Decided" and "reviewed by Kenny".

- Kenny owns the page. Claude (Claude Opus 5.6) built it with Kenny. Dates are Kenny's local dates (UTC−5).
- Unpublished material: the corpus's own notes and corrections, where the four places were first recorded (2026-12-08 to 2026-12-24); the working notes from Dürr's critical report on V/7.

## The page

### There is a page on suspected NBA errors, on this site, before the report on the DCML corpus
- Decided: Kenny, 2026-12-24. Whether to publish such a list: Kenny's question; one page on this site instead of a repository of its own: Claude's proposal; this page before the DCML report ("the NBA one is shorter"): Kenny, against Claude's proposal of the other order.
- Why: Claude's reasons, given when Kenny decided: the NBA is the text people trust; a few searches found no errata list for V/7 and V/8, and neither volume is on Bärenreiter's list for the revised NBA. Four entries don't need a repository.
- Rejected: a separate repository; the DCML report first.
- Applies to: this folder.

### It lists bars where none of the sources checked has the NBA's reading, and calls them suspected errors
- Decided: Claude, 2026-12-24, the list and the title; reviewed by Kenny: no. Kenny, the same day: 813 m. 7 and 814 m. 8 are "almost certainly misprints (813 - it's the same figure, multiple times)", so with 807 m. 63 three of the four are called that.
- Why: the title has to cover 808 m. 6 too, a documented change by the editor and not a mistake he missed. It is on the list because no source has the reading.
- Then: Claude's first draft said that 813 might be a deliberate mending of Kayser's copy, which is a sixteenth short there. Kenny's point settled it: in the print a pair of thirty-seconds comes 26 more times in the movement, always on the beat's second sixteenth (counted from the corpus and again on pp. 72-73 of V/8), and the print's own spacing has G4 over the bass's C3, on the half beat. At 814 the reviewer (a fresh Claude agent) pointed to the dot on Kayser's held F♯3, which would allow the NBA's rhythm; but the NBA prints that F♯3 as a plain eighth, so the dot can't be its reason, and as printed there is a gap of a sixteenth before the next F♯3. The page gives both facts.
- Rejected: "misprints" in the title (Claude's first title); listing places where Dürr follows one later copy against the others (808 Prelude mm. 9, 11, 114; 807 Sarabande mm. 4, 21-24): those readings have a source.
- Applies to: the title, the table's last column, the four "view" lines.

### Each heading gives the piece and the bar first, then what is wrong
- Decided: Claude, 2026-12-24, when Kenny asked to "review the headings"; reviewed by Kenny: no.
- Why: a reader looks for a bar in a score. The first headings ("A3 for G3", "A figure turned around") said neither where nor, for 813, what. The list at the end is "References", since "sources" on this page means the manuscripts.
- Rejected: none discussed.
- Applies to: the h2 headings and the bullets' labels.

### The page doesn't say that it isn't a full proofreading
- Decided: Kenny, 2026-12-24 ("probably not needed?"); Claude agreed.
- Why: the first paragraph already says how the places were found, and the last section asks for further ones.
- Applies to: the paragraph under the table.

### The NBA's readings are engraved anew; the manuscripts are shown in crops kept on this site
- Decided: Kenny, 2026-12-24, that the page keeps copies of the crops ("could we keep copies of the crops..?"); the rest Claude; reviewed by Kenny: no.
- Why: the page first linked regions on the Staatsbibliothek's image server. That server blocked our address (HTTP 429) after a script of Claude's asked for 15 of them in 20 seconds, so the links could be neither checked nor opened here, and a page shouldn't depend on it. The library releases its digitised collections under the Public Domain Mark 1.0 (its own page on them, read 2026-12-24), so copies are allowed; it is credited all the same, with links to the whole manuscripts. The NBA is engraved so that the two readings differ in nothing but the notes in question.
- Rejected: links to the image server (Claude's first choice); crops of the printed NBA, which would show the spacing argument directly: the text describes it and names the page, and says that the examples' spacing is ours; a picture of Gerber's 810, whose scan is the Bach-Archiv Leipzig's, with terms not looked up: it is linked instead.
- Applies to: `figures/`, `scripts/engrave.py`; `manuscripts/`, `scripts/crops.py`.

### The tie in the Gigue of BWV 810, m. 12, is on the page as doubtful, apart from the four
- Decided: Kenny, 2026-12-24, that it belongs here ("the questionable tie across voices that we noticed"); how it is put: Claude; reviewed by Kenny: no.
- Why: it has a source, Kayser's copy, so it is neither a misprint nor against every source. What speaks against it: three other copies and the BGA lack it, Dürr reports it as Kayser's alone, the twin bar 20 has none, and no other tie found in the suites leads into the middle of a beamed voice. The page first said that the corpus kept it, under its rule of following the NBA. Then (Kenny, 2026-12-24) the corpus leaves it out, and the page says that.
- Applies to: section `#p810`, the table's last row, the subtitle.

### The page is dark by default, with the scores on white
- Decided: Kenny's standing preference for new pages; reviewed by Kenny: no, for this page.
- Why: no reason recorded. The site's older pages follow the browser's setting instead.
- Rejected: none discussed.
- Applies to: the page's style sheet.
