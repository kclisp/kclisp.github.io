# Decisions: the process-record page

Decisions about this page and the convention it presents ([convention.md](convention.md)). Decisions about the whole site are in [../decisions.md](../decisions.md).

- Kenny owns the page; Claude (Claude Opus 5.5) drafts it with Kenny. Dates: UTC−5.
- Decided: "reviewed by Kenny: yes" means, for Claude's decisions, that Kenny explicitly approved, rejected or changed that specific decision after it was stated; for Kenny's own, that Kenny confirmed the entry records what Kenny decided and why. Otherwise it is "no". "from Claude's proposal": Kenny chose what Claude proposed, before it was carried out.
- Why: the reason given at the time, or "no reason recorded". "(reconstructed, <who>, <date>)" marks a reason written later.
- Working drafts are in `dev/`, which is unpublished. So are the reports that entries cite: the clarity review, the correctness review and the check of the fixes, with the list of what was done about each finding (`dev/review-*-2026-12-07.md`). Entries also cite drafts 1–7 of the convention and the session transcripts; neither is published.

## The page as a whole

### The page presents the convention for any AI-assisted work, with the mathematics page as its first pilot, not as its subject
- Decided: Kenny, 2026-12-07; reviewed by Kenny: no
- Why: Kenny judged the first draft too anchored on the mathematics exposition work.
- Rejected: the first draft, which framed the problem through mathematics (finding versus justifying a proof), used a mathematical decision as its example, and cited Lean blueprints.
- Applies to: the whole page; the example decision (the licence) and the related work.

### The page is published before the 5 unsupported claims in the E8 page's main chain of proof are fixed, and says so
- Decided: Kenny, 2026-12-07, from Claude's proposal; reviewed by Kenny: no
- Why: Claude, proposing: the E8 page is already public with these gaps, so publishing this page only discloses them; fixing them is an E8 task with its own review.
- Rejected: fixing them before publishing.
- Applies to: "What the first pilot found", the third finding

## Related work

### Related work is intellectual debt, reproducible research, decision records, disclosure of selection, and the nearest provenance tools; tools that record which lines of code an AI wrote are left out
- Decided: Kenny, 2026-12-07: the exclusion; reviewed by Kenny: no. Kenny, 2026-12-08, from Claude's proposal: O'Sullivan's essay, which Kenny found; reviewed by Kenny: no. The list: Claude, 2026-12-07; reviewed by Kenny: yes for reproducible research, decision records and the garden of forking paths ("the rest seem fine", on draft 2); no for TRACE and disclosure statements, added after a second search the same day, and for MADR and Simmons, Nelson and Simonsohn, added after the correctness review.
- Why: Kenny: Agent Trace is "completely irrelevant". Claude, replying: it records which lines of code an AI wrote, not how claims are known or why choices were made. TRACE was added because it is the closest found: it records who proposed each decision in AI-assisted research, how it was resolved, and why. O'Sullivan's essay was added because it states the page's problem from the side of understanding (Claude, proposing). Simmons, Nelson and Simonsohn were added because the correctness review found that Gelman and Loken's remedy is not disclosure, so they could not be the source of the selection rule.
- Rejected:
  - Agent Trace (Cursor, 2026).
  - Unceta, Subías-Beltrán and Pujol, "The epistemic debt of generative AI" (Nature Machine Intelligence, 2026), cited by O'Sullivan (Claude, 2026-12-08; reviewed by Kenny: no): paywalled, and only its one-sentence summary could be read.
- Applies to: "Related work".

## The convention: the record as a whole

### "Limits" lists only what this convention can't do or hasn't shown; what is true of every record is left out
- Decided: Kenny, 2026-12-08, from Claude's proposal; reviewed by Kenny: no
- Why: Claude, proposing: that a stated reason may not be the real one, and that a label says how a claim is known rather than that it is true, hold for every record, and the rules already say exactly what is claimed ("the reason given at the time"; "how it is known"). Under "Limits" they read as defects of this convention.
- Rejected: the "Honesty" and "What labels mean" items (2026-12-07 to 2026-12-08).
- Applies to: "Limits"

### The record shows how claims are known and who answers for decisions, not whether anyone understands the work; the page says so
- Decided: Kenny, 2026-12-08, from Claude's proposal; reviewed by Kenny: no
- Why: Claude, proposing: O'Sullivan's essay is about understanding, and the record can't show it: a computation can certify a claim nobody can explain, and an owner can approve a decision they couldn't have made.
- Rejected: an "owner's account", a short explanation of the work in the owner's own words, kept with the record (Claude's suggestion, not adopted for now): it costs the owner time on every piece of work, and widens the convention from how the work was made to whether the owner understands it.
- Applies to: "Limits", "Checked is not understood"

### The convention's text is public and general; a local file maps "the owner" and "the assistant" and gives local paths
- Decided: Claude, 2026-12-07; reviewed by Kenny: no
- Why: a private text for agents and a public copy for readers would drift apart. One public text, plus a short local mapping, keeps a single source.
- Rejected: a private canonical text with a public copy derived from it (Claude's plan the same day).
- Applies to: convention.md; the local mapping file that the owner's standing instructions point to.

### The record is claim labels, decisions.md and evidence files; there is no running log
- Decided: Kenny, 2026-12-06, from Claude's proposal; reviewed by Kenny: no
- Why: Claude: a log entry is either pointed to, in which case it is evidence and can be its own file, or not, in which case nobody reads it. Kenny: a log.md "would probably bloat the output tokens".
- Rejected: a log.md layer (Claude's first design).
- Applies to: the introduction and §2

### Records of published work are public
- Decided: Kenny, 2026-12-06; reviewed by Kenny: no
- Why: the record exists to show readers how the work was made.
- Rejected: none discussed
- Applies to: §5

## The convention: claim labels (§1)

### "Checked" may point to the written report of a check done by reading
- Decided: Claude, 2026-12-07; reviewed by Kenny: no
- Why: the correctness review found that the page's own label "(checked: the audit of 2026-12-06)" had no script. An audit done by reading is evidence, and its report is what a reader can consult.
- Rejected: none discussed
- Applies to: §1, the table

### A proof that uses cited results is "proved"; a claim with parts of different status lists them
- Decided: Claude, 2026-12-06; reviewed by Kenny: no
- Why: the earlier weakest-part rule made almost every proof that uses a cited lemma "cited", which hid that the proof is given here (found by a fresh reviewer agent reading draft 4).
- Rejected: the weakest-part rule (draft 2 to draft 4).
- Applies to: §1

### Labels record origin as well as status
- Decided: Kenny, 2026-12-06 ("proofs also come from somewhere though"); reviewed by Kenny: no. Origin as a second, independent axis: Claude (the sphere-packing-8 session), 2026-12-06; reviewed by Kenny: no.
- Why: credit, further reading and scrutiny depend on where an argument came from, not only on whether it is proved.
- Rejected: "proved here" as an unmarked default (Claude's suggestion). It would have erased where proofs came from.
- Applies to: §1, Origin

### Origin is required for proofs, scripts that certify or check a claim, and adapted material; standard methods need none
- Decided: Claude, 2026-12-06; reviewed by Kenny: no
- Why: a fresh reviewer agent found that origin on everything would force "Claude's own" onto standard methods (a mutex) or invented citations. The scrutiny that origin serves matters for arguments and checking scripts.
- Rejected: origin on every proof, script, design and passage (draft 5).
- Applies to: §1, Origin

### In code, tests are the evidence for the behaviour they cover
- Decided: Kenny, 2026-12-07, from Claude's proposal; reviewed by Kenny: no
- Why: Claude, proposing: the tests already are the script and output that the convention asks for, and they rerun on every change, so labelling each guarantee would duplicate them. No reason recorded for exempting test files from origin.
- Rejected: the literal reading of §1 for code (found by the clarity review): a label on every documented guarantee, an origin for every test file, and saved output for every test run.
- Applies to: §1, Code

## The convention: decisions.md (§2)

### decisions.md is grouped by part of the work; readers start from its headings
- Decided: Kenny, 2026-12-07, from Claude's proposal: groups by part of the work, in the work's order, replacing date order; reviewed by Kenny: no. Reading headings first, and files per component for large projects: Claude, 2026-12-07, prompted by Kenny's question about progressive disclosure; reviewed by Kenny: no.
- Why: readers, editing agents and reviewers look decisions up by part of the work, and none of them needs date order once the file holds the current work only. An entry's heading states the decision, so the headings alone summarize the file.
- Rejected:
  - date order (drafts 1 to 7): it served logs, not lookup.
  - a separate file per decision, as in architecture decision records: browsing becomes a directory listing, and every file carries its own overhead.
  - a structured format such as YAML: harder to read. The fixed field prefixes already make the Markdown easy to search.
- Applies to: §2, Where and Layout; §3 rule 1

### "Clearly important" means a choice of approach, scope, structure, notation or policy
- Decided: Claude, 2026-12-06; reviewed by Kenny: no
- Why: "might question, reverse or redo" alone covers almost any choice, so agents would record trivia or ask constantly (found by a fresh reviewer agent reading draft 5).
- Rejected: the bare "might question, reverse or redo" test.
- Applies to: §2, What

### An entry records the choice, not its implementation; fixes with no alternative get a code comment, not an entry
- Decided: Claude, 2026-12-06; reviewed by Kenny: yes (Kenny replied "fine" when asked, 2026-12-06)
- Why: after pruning, the entries written at the time were the longest (about 140 words against 85; unchecked: counted 2026-12-06, but the count wasn't saved), because they carried implementation detail that code comments already hold.
- Rejected: none discussed
- Applies to: §2, What

### "From the assistant's proposal" means the owner chose before it was carried out; approval afterwards is review
- Decided: Claude, 2026-12-07; reviewed by Kenny: no
- Why: the clarity review found that nothing separated the two, and the page's count of reviewed decisions depends on it.
- Rejected: none discussed
- Applies to: §2, Decided

### Every entry Claude writes has a review field, including entries for Kenny's own decisions
- Decided: Kenny, 2026-12-07, from Claude's proposal; reviewed by Kenny: no
- Why: Claude, proposing: "of the E8 entries now marked 'no reason recorded', most are your decisions, not Claude's. … Claude writes your entries too, and that is where it filled in reasons." The field puts them on the list of pending reviews. Later count: 4 of the 6 (checked: the record after the check; unpublished).
- Rejected: a review field only on the assistant's decisions (the convention until 2026-12-07; the gap was found by the clarity review).
- Applies to: §2, Decided and Review; the headers and entries of the site's decisions.md files

### A reason written afterwards is marked "(reconstructed)", never presented as the original
- Decided: Claude, 2026-12-06; reviewed by Kenny: no
- Why: Claude, at the time: "A later model's account of an earlier choice can be confabulated, and an unmarked one is exactly the plausible process text we're trying not to produce." Later support: the check that the rule prompted found that 6 of the 24 reasons in the E8 page's record had not been given, in whole or in part (checked: the record before and after the check, against the transcripts; unpublished).
- Rejected: none discussed
- Applies to: §2, Why

### Kenny aims to review every entry; costly ones first, and for those, review means checking the evidence
- Decided: Kenny, 2026-12-07, raised as a question ("shouldn't the user aim to review all the decisions though?"), which Claude agreed with; reviewed by Kenny: no. The order, and what review means for costly entries: Claude, 2026-12-07; reviewed by Kenny: no.
- Why: Claude, agreeing: entries are already filtered for importance, and reading one costs far less than making the decision did, so reviewing all of them is affordable.
- Rejected: "review is disclosed, not required" (Claude, earlier the same day). It mixed up every decision Claude makes, most of which are never recorded, with the recorded entries.
- Applies to: §2, Review; §3 rule 5

### decisions.md describes the current work only; replaced and obsolete entries are deleted, not archived
- Decided: Kenny, 2026-12-06, from Claude's proposal; reviewed by Kenny: no
- Why: an archived entry is a log entry that nothing points to, which is the reason the log was dropped; and version control keeps the old text. Without this rule the file grows with time, not with the work.
- Rejected:
  - an Archive of superseded entries (Claude's rule, drafts 1 to 6); it remains only for work that isn't under git.
  - a Status line on every entry (drafts 1 to 4): every entry is live, so it was redundant.
- Applies to: §2, "The file describes the current work only"; §3 rule 2

## The convention: rules for the assistant (§3)

### The assistant may revise its own unreviewed decisions without asking
- Decided: Claude, 2026-12-06; reviewed by Kenny: no
- Why: no reason recorded.
- Rejected: none discussed
- Applies to: §3 rule 2

### Agents record clearly important decisions without asking
- Decided: Kenny, 2026-12-06; reviewed by Kenny: no
- Why: no reason recorded.
- Rejected: proposing each entry for approval (Claude's first rule).
- Applies to: §3 rule 3

### A rejected proposal is a Rejected line on the entry it would have changed; the assistant mentions its own decisions as it does the owner's
- Decided: Claude, 2026-12-07; reviewed by Kenny: no
- Why: the clarity review found that rule 3 asked for an entry when the owner rejects a proposal, while every entry must govern something that exists, so agents would record rejections in different ways or not at all. It also found that the assistant's own decisions, if not mentioned, are never stated to the owner, and so can never be reviewed.
- Rejected: none discussed
- Applies to: §3 rule 3

## The convention: backfilling (§4)

### Backfilling may use Kenny's typed messages from transcripts
- Decided: Kenny, 2026-12-06; reviewed by Kenny: no
- Why: sources on disk alone left reasons and dates unknown in the pilot.
- Rejected: sources on disk only (Claude's first plan).
- Applies to: §4

### Each backfilled reason is checked against the whole exchange
- Decided: Claude, 2026-12-07; reviewed by Kenny: no
- Why: the correctness review found that the pilot's 6 unsupported reasons were written by an agent that had Kenny's typed messages, and were found when each was checked against the whole exchange, Claude's replies included.
- Rejected: none discussed
- Applies to: §4
