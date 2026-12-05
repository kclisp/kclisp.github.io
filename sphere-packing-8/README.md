# Viazovska's magic function: an interactive explainer

An interactive guide to Viazovska's proof that the E8 lattice gives the densest sphere packing in dimension 8 (arXiv:1603.04246; Ann. of Math. 2017), written for readers with an undergraduate background in pure mathematics.

Open `site/index.html` in a browser. KaTeX is loaded from cdn.jsdelivr.net, so the first load needs network access.

## Files

- `site/index.html`: the text and the definition cards (`<template id="card-…">`).
- `site/app.js`: cards, contents, glossary, cross-references and self-checks.
- `site/widgets.js`: the five interactive figures (modular-group explorer, the coordinate q, E8 vector count, plot of g and ĝ, the two kernels).
- `site/data.js`: generated plot data. Regenerate with `cd scripts && python3 gen_data.py`.

## Verification scripts

The claims marked "checked" on the page are backed by these scripts (Python 3 with numpy, scipy and mpmath):

- `scripts/series.py`: exact q-expansions in rational arithmetic, checked against the paper's (32)–(34) and (49)–(51), and the identities used on the page.
- `scripts/numerics.py`: g and ĝ from the Laplace formulas; special values, double zeros, sign conditions on grids, and comparison with a direct 8-dimensional Fourier transform.
- `scripts/lee_check.py`: the reformulation of the inequalities in terms of Lee's F and G, his identities, Romik's constants, and the counting form of Jacobi's identity.
- `scripts/v52_sign.py`: the sign of Viazovska's contour definition (52) of b relative to her (58)–(62).
- `scripts/mero_check.py`: the example kernel ΔE₆/E₄⁵ (weight −2): its S-law on the imaginary axis from q-series, and the −1 eigenfunction it gives, by an 8-dimensional Hankel transform.
- `scripts/weil_check.py`: the general formula of the Weil representation: its action on Gaussians, the cocycle, and composition by direct quadrature.
- `scripts/elliptic_check.py`: the Eisenstein constants of g₂ and g₃ against direct lattice sums, j via g₂, g₃ and via Legendre's λ, and the three special values E₆(i) = 0, E₄(ρ) = 0 and E₂(i) = 3/π as q-series sums to 30 digits.
- `scripts/gen_data.py`: writes `site/data.js`.

Numerical checks on grids are evidence, not proofs.

## Debugging URL parameters

`?theme=dark`, `?pin=key1,key2`, `?only=ELEMENT_ID`, `?click=CSS_SELECTOR|…`, `?debug=1` (reports formulas wider than the column, missing cards and TeX errors).
