# Kenny’s Slop

Source of my GitHub Pages site. `index.html` is the front page; each project is a folder:

- `sphere-packing-8/`: Viazovska’s magic function, an interactive guide to sphere packing in dimension 8 (page in `site/`, verification scripts in `scripts/`).
- `process-record/`: the convention these pages use to say how they were made.
- `dcml-errata/`: notes with a wrong pitch or spelling in DCML’s digital scores of the English and French Suites, each beside the printed editions, and other differences in lengths, ties and missing or extra notes (data in `items.json` and `other.json`, the corrections of pitches and spellings as patches in `patches.json`, the editions’ pictures in `img/`, DCML’s score in `engr/`).
- `nba-errata/`: suspected errors in the New Bach Edition’s English and French Suites (engraved examples in `figures/`, details of the manuscripts in `manuscripts/`, both made by `scripts/`).

The front page also links to a page with a repository of its own: [bach-english-french-suites](https://github.com/kclisp/bach-english-french-suites), the corrected scores of the suites.

`decisions.md` records the decisions that apply to the whole repository (layout, review, what is published, license); each project folder has its own `decisions.md`.

The site is published at https://kclisp.github.io/.

## License

Text and figures: CC BY-SA 4.0. Code (page markup, JavaScript, CSS, Python scripts): MIT. See `LICENSE.md`.
