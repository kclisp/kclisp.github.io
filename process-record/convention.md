# The process record: convention

How to record how a piece of work made with an AI assistant was made, so that a reader can tell how each claim is known and why each important choice was made, without the chat transcripts. It applies to any work: proofs, teaching pages, code, generators, research. Where a case isn't covered, serve that goal, and ask the owner if unsure.

"The owner" is the person responsible for the work. "The assistant" is any AI session or subagent working with them. Why the convention is the way it is: the groups headed "The convention" in [decisions.md](decisions.md). Licence: [CC BY-SA 4.0](https://creativecommons.org/licenses/by-sa/4.0/).

The record has two parts:
1. **Claim labels**, inside the work.
2. **decisions.md**, next to the work.

Both point to evidence: proofs, cited sources, scripts and their saved outputs. Evidence is kept in the project and published with the work where possible; unpublished evidence is marked as such where it is cited. There is no running log.

## 1. Claim labels

Label each substantive claim, meaning one a reader might doubt or want to check, not each step of a proof. That includes claims inside decisions.md. In prose, the label sits at the claim (a chip, a marker). In code, it goes in a comment or docstring at the claim, or in the README for claims about the whole project.

| Status | Meaning | Points to |
|---|---|---|
| proved | a proof is given here | the proof |
| certified | an exact computation proves the claim as stated, in mathematically defined terms. Not certified: a finite check of an infinite statement without a cited reduction (e.g. a Sturm bound); a count whose terms encode a judgment (e.g. "subject inverted"). | script and output |
| cited | a source states or proves it | the source, with theorem, page or section; without these, "cited (unlocated)". If nobody is known to have read the source, "cited (not checked against the source)": a model citing from memory can confabulate. |
| checked | evidence, not proof, with its kind and extent: "exact, 38 cases", "numerical, 200 points, 30 digits", "tests, 12 cases", "corpus, 12 pieces" | script and output, or the written report of a check done by reading |
| judgment | an assessment, not a fact | whose: the owner, or the assistant with "reviewed by the owner: yes \| no" |
| unchecked | none of the above, e.g. asserted by a model | nothing; say so |

- A proof given here that uses cited results is "proved"; the cited results carry their own labels. A claim with parts of different status lists them: "proved for n = 8; cited in general".
- **Origin.** Proofs, scripts that certify or check a claim, and anything adapted from a source say where they came from: "after <source, locator>" (noting substantial departures, and whose they are), "the assistant's own (reviewed by the owner: yes | no)", or "the owner's own". Standard methods (a mutex, Poisson summation) need none; for tests, see Code. Origin matters for credit, for further reading, and for scrutiny: the assistant's own work needs the most checking. For a proof, script or judgment, "reviewed by the owner: yes" means the owner checked it.
- **Saved outputs** start with the command, the date and the version: the git commit that contains the script (commit it before running), or the script's sha256 outside git. An output that can't take a header gets a text file beside it.
- **Selection.** Where outputs were selected or hypotheses tested, state the count and the criterion where the result is shown: "best of 8 by critic score", "first output, seed 0", "3 of 14 features tested".
- **Code.** Tests are the evidence for the behaviour they cover: label only documented claims that the tests don't cover, so in code an unlabelled documented claim is one the tests cover. Test files need an origin only when adapted from a source. A test run's log, headed like any saved output, counts as one.
- A project that keeps its own label names maps them to these in its decisions.md.

## 2. decisions.md

**Where:** next to the work, one per project. A repository with several projects also has one at its root for decisions that span them, linked from each project's header. A project with separate components (directories, modules, pipeline stages) can keep one beside each component, with the project's file holding the decisions that span them. Standing preferences that apply to all of the owner's work belong in the assistant's standing instructions; decisions.md records their concrete applications.

**What:** one entry per clearly important decision: a choice of approach, scope, structure, notation or policy that a later reader, reviewer or agent might question, reverse or redo. An entry records the choice, not its implementation; technical details and their reasons go in comments at the code, and the entry points to them. Left out: routine presentation choices, and fixes with no alternative considered (a code comment suffices).

**Header:** the owner; "Dates: <time zone>"; the unpublished material that entries cite; and a short key to the Decided values and "(reconstructed)", for readers who don't have this convention.

**Layout:** after the header, `##` groups, one per part of the work, in the work's own order (a page's sections, a program's modules, a pipeline's stages). Under each group, the `###` entries follow the order of what they apply to; a new entry goes into its group. Each heading states its decision, so the headings alone summarize the file: GitHub shows them in the file's Outline menu, and `grep -n '^#'` lists them.

**Entry:** one short line per field; several alternatives go in sub-bullets.

```
### <the decision, as a present-tense fact or rule>
- Decided: <who>, <date>
- Why: <the reasons given at the time, in one or two sentences>
- Rejected: <alternative>: <why>   ("none discussed" if none)
- Applies to: <where>
```

- **Decided:** the owner's name, the assistant's name, or "unknown", plus "from <assistant>'s proposal" or "delegated by <owner>" where it applies. "From the assistant's proposal" means the owner chose it before it was carried out. A decision the owner approves only after it was carried out stays the assistant's, with "reviewed: yes"; a part the owner changes becomes the owner's. In every entry the assistant writes, each part also gets "reviewed by <owner>: yes | no" and how, in a few words (see Review). When different people decided different parts, typically the owner's request and the assistant's method, give each part its decider (second example). The date is when the decision was settled, plus "(first raised <date>)" or "restated <date>" where useful.
- **Why:** the reason as given at the time; a note written at the time counts. If none was given, write "no reason recorded". A reason written afterwards, whether a recollection or a new argument, may follow it, marked "(reconstructed, <who>, <date>)": it is not the reason that was acted on, and a model's later account can be confabulated.
- **Rejected:** alternatives, including failed attempts and decisions this one replaced. Repeated re-proposals become a count: "proposed again twice, latest <date>". Other history is left out.
- **Applies to:** where. At that spot, a short comment names the entry's topic; for a pattern, one comment at a canonical spot. A comment must not change the rendered output (never inside TeX or other parsed content) or make copies of a shared file differ. Where a spot can't take one, comment nearby or skip it.

**Review.** "Reviewed: yes" means the owner explicitly approved, rejected or changed that decision after it was stated to them; approving a diff or draft counts if it stated the decision. A question followed by silence, or using the result, is "no". For the owner's own decisions, "yes" means the owner confirmed that the entry records what they decided and why: in the first pilot, most of the reasons that had never been given were in entries for the owner's decisions. The owner aims to review every entry, and the field shows which are pending. Entries that would be costly if wrong come first: those that change what the work claims, are public and hard to retract, or are hard to undo. For those, review means checking the evidence, not only reading the entry. When the owner reviews later, update the field with the date.

**The file describes the current work only.** Every entry governs something that exists now, so the file grows with the work, not with time.
- Facts are corrected in place.
- A replaced decision is deleted, and the new entry gets a Rejected line: "the earlier X: replaced because Y".
- When what an entry governs no longer exists or no longer affects the work, the entry is deleted. Rejected alternatives likely to come back stay as Rejected lines on a live entry.
- No plans, to-dos or open questions; they go in the project's notes.
- Point to the work instead of restating it.
- Deleting relies on version control to keep the old text. Where the work isn't under version control, removed entries go to an Archive section at the end instead.

Review reports, notes and transcripts are inputs, and are not rewritten to match later decisions.

**Examples.** The first is from this site's record; the second is an illustration.

```
### Text and figures are licensed CC BY-SA 4.0, code MIT; quotations are excluded
- Decided: Kenny, 2026-12-05; reviewed by Kenny: no
- Why: Kenny wanted the text under a copyleft licence. CC BY-SA is the copyleft licence for text, and it is the one Wikipedia uses.
- Rejected:
  - CC BY 4.0 + MIT (Claude's recommendation): not copyleft.
  - CC BY-NC 4.0 + MIT (Kenny's first choice, applied briefly): not copyleft and not a free licence, so Wikipedia and Commons cannot use the material.
  - CC BY-NC-SA 4.0, and no licence: offered by Claude; not chosen.
  - GPL-3.0 for the code: Claude named it as the copyleft option for code, but advised that it isn't worth the friction for small scripts. Kenny did not take it up.
- Applies to: `LICENSE.md`; the hub's footer; the last paragraph of each page's source list.

### The job queue's dequeue is guarded by a mutex
- Decided: fixing the race: Kenny, 2026-12-01. The mutex: Claude, 2026-12-01. Reviewed by Kenny: yes, both (the diff, which added this entry, stated both; Kenny replied "ok, merge").
- Why: a lock-free queue is harder to verify, and the queue is not a bottleneck (unchecked).
- Rejected: a lock-free queue: harder to verify.
- Applies to: queue.py, dequeue() (comment there)
```

## 3. Rules for the assistant

1. Before changing a project's work, list the headings of its decisions.md and the repository's (`grep -n '^#'`). Read the group for what you'll change, and any entry whose "Applies to" names it; a pointer comment at the spot also leads there. Read a short file whole.
2. Before reversing a decision or reopening a rejected alternative, ask the owner. The exception is a decision of the assistant's that the owner hasn't reviewed: revise it, and put the reason on a Rejected line of the new entry.
3. When the owner makes a clearly important decision, or rejects a proposal for one, write the entry at once without asking, and mention it in one line of the reply. A rejected proposal becomes a Rejected line on the entry for the part it would have changed; if there is none, write an entry for what holds instead ("The critic has no rule on X"). Record your own important decisions too, mentioned the same way. Every entry you write starts as "reviewed: no". If unsure whether something is important, ask.
4. When briefing a subagent or a reviewer, give it the path to decisions.md and tell it to check its findings against it.
5. When asked, list the entries pending review, costly ones first.
6. Before publishing a decisions.md, remove private details: projects outside the repository, local paths, personal information, and the owner's remarks unrelated to the work. If unsure, ask.

## 4. Backfilling an existing project

- **Sources:** notes, review reports, comments in the work, version history, the assistant's notes, and, if the owner allows it, the owner's typed messages in the session transcripts, each with the end of the reply before it. Draft from those messages only; they are a small fraction of a transcript.
- **Check each reason** against the exchange it came from, reading the assistant's replies around the owner's message in the transcript. In the first pilot, a record rebuilt with the owner's messages in hand still gave reasons that had never been given.
- **Claim labels:** an audit of the work lists the unlabelled claims, which are then labelled.

## 5. Readers

Published work keeps decisions.md public. A short "How this was made" note in the work links to it and gives a key to the claim labels. On GitHub, link to the rendered file.
