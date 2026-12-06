# Decisions: the kclisp.github.io repository

Decisions that apply to the whole repository. Each page's own decisions are in its folder, e.g. [sphere-packing-8/decisions.md](sphere-packing-8/decisions.md).

- Kenny owns the repository. Claude (Claude Opus 5.5) built the pages with him. Dates are Kenny's local dates (UTC−5).
- Decided:
  - "from Claude's proposal": Kenny chose what Claude proposed.
  - "reviewed by Kenny: yes": he saw that specific decision and responded to it. Otherwise it is "no".
- Why: the reason given at the time, or "no reason recorded". "(reconstructed, <who>, <date>)" marks a reason supplied later.
- Terms:
  - the hub: the site's front page, which lists the pages;
  - fresh reviewer agents: new Claude agents with no context from the work.
- The `dev/` folders (working notes, review reports) are unpublished.
- The file describes the repository as it is. A replaced decision survives as a Rejected line of the entry that replaced it; the git history keeps the old entries.

### The repository is the GitHub user site, with each page in its own folder under a hub called "Kenny's Slop"
- Decided: Kenny, 2026-11-29, from Claude's proposal. Kenny named the hub.
- Why:
  - With separate repositories, every page costs a repository, a remote, a Pages setting and a hub edit.
  - With one repository, a page is a folder, a hub entry and a push, and the hub cannot drift out of sync.
  - The URLs are the same either way.
- Rejected: a repository per page (Claude's first suggestion): its per-page cost. Separate histories, issue trackers and collaborators don't matter for static pages.
- Applies to: the repository layout; each page folder's `index.html` redirects to its `site/`.

### Every page gets a review pass by fresh reviewer agents before it is published
- Decided:
  - Kenny, 2026-11-29: reviews for correctness, clarity, concision and ease of following, and one for the UI.
  - Claude, 2026-11-29: the composition, and the rule that every page passes before it joins the hub. Reviewed by Kenny: no.
    - The composition is two correctness reviewers, one for clarity and one for the UI, then a fresh check of the fixes' diff.
  - Kenny, 2026-12-04 and 2026-12-05: a second whole-page round, then a comparison with Viazovska's paper.
  - Claude, 2026-12-05: findings are checked against earlier decisions before they are applied. Reviewed by Kenny: no.
- Why:
  - Kenny wanted each page clear, easy to follow, not unnecessarily verbose, and correct before it went public. He added that the hub's name is partly a joke, but the quality should be good.
  - The last part: a review had proposed a change Kenny had already rejected, and Claude had applied it.
- Rejected: none discussed.
- Applies to: every page.

### The pages and their verification scripts are published; the dev/ folders and anything private are not
- Decided:
  - Kenny, 2026-11-29, from Claude's proposal: publish the scripts.
  - Claude, 2026-11-29: exclude `dev/`. Reviewed by Kenny: no.
  - Kenny, 2026-12-05: no secrets. Claude checked for keys, tokens, e-mail addresses, local paths and host names, and found none.
- Why: the "checked" chips name the scripts as their evidence; without them, a reader must take those claims on trust. The scripts also generate the plot data. No reason recorded for excluding `dev/`.
- Rejected: rewording the pages' references to the scripts instead of publishing them.
- Applies to: `.gitignore`; the pages' links to `scripts/`.

### The E8 page was published first; the Fourier page waits for its own review pass
- Decided: Kenny, 2026-11-29, from Claude's proposal; restated 2026-12-05.
- Why:
  - The pass found about two dozen real problems on the E8 page, so a similar number is expected on the Fourier page.
  - The E8 page doesn't depend on the Fourier page: every Fourier fact it uses has its own card.
- Rejected: reviewing the Fourier page first and publishing both together: the E8 page would wait for a full review round (several agents, a few hours).
- Applies to: `.gitignore`, which excludes `fourier-intuition/`; the E8 page's links to the Fourier page, which it gets once that page is published (kept until then in its `dev/` folder).

### Text and figures are licensed CC BY-SA 4.0, code MIT; quotations are excluded
- Decided: Kenny, 2026-12-05
- Why: Kenny wanted the text under a copyleft licence. CC BY-SA is the copyleft licence for text, and it is the one Wikipedia uses.
- Rejected:
  - CC BY 4.0 + MIT (Claude's recommendation): not copyleft.
  - CC BY-NC 4.0 + MIT (Kenny's first choice, applied briefly): not copyleft and not a free licence, so Wikipedia and Commons cannot use the material.
  - CC BY-NC-SA 4.0, and no licence: offered by Claude; not chosen.
  - GPL-3.0 for the code: Claude named it as the copyleft option for code, but advised that it isn't worth the friction for small scripts. Kenny did not take it up.
- Applies to: `LICENSE.md`; the hub's footer; the last paragraph of each page's source list.

### The repository was published with a clean history
- Decided:
  - Kenny, 2026-12-05: a clean history.
  - Claude, 2026-12-05: the method. Reviewed by Kenny: no. The 46 earlier commits were squashed into one and kept in an unpushed local branch.
- Why: no reason recorded. Context: Kenny raised it when Claude asked about the commit metadata a public repository exposes.
- Rejected: publishing the full history.
- Applies to: the repository's history, which starts on 2026-12-05.
