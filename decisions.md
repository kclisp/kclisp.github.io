# Decisions: the kclisp.github.io repository

Decisions that apply to the whole repository. Each page's own decisions are in its folder, e.g. [sphere-packing-8/decisions.md](sphere-packing-8/decisions.md).

- Kenny owns the repository. Claude (Claude Opus 5.5) built the pages with Kenny. Dates are Kenny's local dates (UTC−5).
- Decided:
  - "from Claude's proposal": Kenny chose what Claude proposed, before it was carried out.
  - "reviewed by Kenny: yes": for Claude's decisions, Kenny explicitly approved, rejected or changed that specific decision after it was stated; for Kenny's own, Kenny confirmed that the entry records what Kenny decided and why. Otherwise it is "no".
- Why: the reason given at the time, or "no reason recorded". "(reconstructed, <who>, <date>)" marks a reason supplied later.
- Terms:
  - the hub: the site's front page, which lists the pages;
  - fresh reviewer agents: new Claude agents with no context from the work.
- The `dev/` folders (working notes, review reports) are unpublished.
- The file describes the repository as it is. A replaced decision survives as a Rejected line of the entry that replaced it; the git history keeps the old entries.

## The repository

### The repository is the GitHub user site, with each page in its own folder under a hub called "Kenny's Slop"
- Decided: Kenny, 2026-11-29, from Claude's proposal, and Kenny named the hub; reviewed by Kenny: no.
- Why:
  - With separate repositories, every page costs a repository, a remote, a Pages setting and a hub edit.
  - With one repository, a page is a folder, a hub entry and a push, and the hub cannot drift out of sync.
  - The URLs are the same either way.
- Rejected: a repository per page (Claude's first suggestion): its per-page cost. Separate histories, issue trackers and collaborators don't matter for static pages.
- Applies to: the repository layout; each page folder's `index.html` redirects to its `site/`.

### The corrected English and French Suites have a repository of their own; the hub links to its front page
- Decided:
  - Kenny, 2026-12-26: the repository, its name and its publication ("let's publish the repo first"); that a reader shouldn't land on its README; the hub's entry ("go", to its wording and the front page). Reviewed by Kenny: no.
  - Claude, 2026-12-26: the front page as the landing place. Reviewed by Kenny: yes ("you can build the front page").
- Why:
  - It is a set of scores to download and cite, 82 MB, under DCML's licence (CC BY-NC-SA 4.0), which isn't this repository's.
  - The README describes the files for someone who has decided to download them; a visitor from the hub wants to see the music and what was changed.
- Not done: the review by fresh reviewer agents that the pages here get before they join the hub (below). The page says that it is a draft.
- Rejected: linking to the README (Claude's first proposal), and to the comparison page, which covers one suite of twelve.
- Applies to: the first entry in `index.html`. The page and its generator are not in this repository.

### The hub lists the pages newest first, by date of publication
- Decided: Kenny, 2026-12-24 ("let's just make it reverse-chronological?"); reviewed by Kenny: no.
- Why: no reason recorded. Kenny had objected that Claude's first criterion was "somewhat harder to measure by"; a date needs no judgement.
- Rejected (both Claude's proposals):
  - what a first-time visitor should see first: a new judgement for every page.
  - pages about a subject first, oldest first, and pages about the site itself last. Claude's case for it: the pages are standalone and get revised, so the newest isn't the one to read first, and newest first puts the E8 page, the most substantial one, at the bottom.
- Applies to: the list in `index.html`; a new page goes at the top.

### The repository was published with a clean history
- Decided:
  - Kenny, 2026-12-05: a clean history; reviewed by Kenny: no.
  - Claude, 2026-12-05: the method. Reviewed by Kenny: no. The 46 earlier commits were squashed into one and kept in an unpushed local branch.
- Why: no reason recorded. Context: Kenny raised it when Claude asked about the commit metadata a public repository exposes.
- Rejected: publishing the full history.
- Applies to: the repository's history, which starts on 2026-12-05.

## What is published, and when

### The pages and their verification scripts are published; the dev/ folders and anything private are not
- Decided:
  - Kenny, 2026-11-29, from Claude's proposal: publish the scripts; reviewed by Kenny: no.
  - Claude, 2026-11-29: exclude `dev/`. Reviewed by Kenny: no.
  - Kenny, 2026-12-05: no secrets; reviewed by Kenny: no. Claude checked for keys, tokens, e-mail addresses, local paths and host names, and found none.
- Why: the "checked" chips name the scripts as their evidence; without them, a reader must take those claims on trust. The scripts also generate the plot data. No reason recorded for excluding `dev/`.
- Rejected: rewording the pages' references to the scripts instead of publishing them.
- Applies to: `.gitignore`; the pages' links to `scripts/`.

### The E8 page was published first; the Fourier page waits for its own review pass
- Decided: Kenny, 2026-11-29, from Claude's proposal; restated 2026-12-05; reviewed by Kenny: no.
- Why:
  - The pass found about two dozen real problems on the E8 page, so a similar number is expected on the Fourier page.
  - The E8 page doesn't depend on the Fourier page: every Fourier fact it uses has its own card.
- Rejected: reviewing the Fourier page first and publishing both together: the E8 page would wait for a full review round (several agents, a few hours).
- Applies to: `.gitignore`, which excludes `fourier-intuition/`; the E8 page's links to the Fourier page, which it gets once that page is published (kept until then in its `dev/` folder).

### The process-record convention gets its own page, published without waiting for the Bach pilot, as the convention these pages use, not as a standard
- Decided:
  - Kenny, 2026-12-06: publish it, without waiting for the Bach pilot; reviewed by Kenny: no.
  - Claude, 2026-12-06: the framing. Reviewed by Kenny: yes ("the rest seem fine", on the draft that states it, 2026-12-07).
- Why: Kenny: no reason recorded. Claude, agreeing: the risk in publishing early was overclaiming, and stating the evidence and the limits handles that; changes after the Bach pilot become revisions.
- Rejected:
  - publishing after the Bach pilot (Claude's proposal): the delay buys little once the limits are stated.
  - presenting it as a standard: one pilot on one page doesn't support that claim.
- Applies to: `process-record/`; its entry on the hub; the link from the E8 page's "How this page was made" note.

## Review before publication

### Every page gets a review pass by fresh reviewer agents before it is published
- Decided:
  - Kenny, 2026-11-29: reviews for correctness, clarity, concision and ease of following, and one for the UI; reviewed by Kenny: no.
  - Claude, 2026-11-29: the composition, and the rule that every page passes before it joins the hub. Reviewed by Kenny: no.
    - The composition is two correctness reviewers, one for clarity and one for the UI, then a fresh check of the fixes' diff.
  - Kenny, 2026-12-04 and 2026-12-05: a second whole-page round, then a comparison with Viazovska's paper; reviewed by Kenny: no.
  - Claude, 2026-12-05: findings are checked against earlier decisions before they are applied. Reviewed by Kenny: no.
  - Claude, 2026-12-07: for the process-record page, one correctness reviewer instead of two. The UI review was done by the main session, because the auto-mode classifier blocked a UI reviewer agent. Reviewed by Kenny: no.
- Why:
  - Kenny wanted each page clear, easy to follow, not unnecessarily verbose, and correct before it went public. Kenny added that the hub's name is partly a joke, but the quality should be good.
  - The checking of findings against decisions: a review had proposed a change Kenny had already rejected, and Claude had applied it.
  - One correctness reviewer for the process-record page: no reason recorded. Reconstructed (Claude, 2026-12-07): the page is short (1,851 words between the title and the footer; checked: word count, 2026-12-07), and one reviewer could check every claim on it.
- Rejected: none discussed.
- Applies to: every page.

## Licence

### Text and figures are licensed CC BY-SA 4.0, code MIT; quotations are excluded
- Decided: Kenny, 2026-12-05; reviewed by Kenny: no
- Why: Kenny wanted the text under a copyleft licence. CC BY-SA is the copyleft licence for text, and it is the one Wikipedia uses.
- Rejected:
  - CC BY 4.0 + MIT (Claude's recommendation): not copyleft.
  - CC BY-NC 4.0 + MIT (Kenny's first choice, applied briefly): not copyleft and not a free licence, so Wikipedia and Commons cannot use the material.
  - CC BY-NC-SA 4.0, and no licence: offered by Claude; not chosen.
  - GPL-3.0 for the code: Claude named it as the copyleft option for code, but advised that it isn't worth the friction for small scripts. Kenny did not take it up.
- Applies to: `LICENSE.md`; the hub's footer; the last paragraph of each page's source list.
