# Chemistry: A Reasoning-First Companion (CBSE Classes 11–12, JEE, NEET)

A LaTeX chemistry textbook, the companion to the *Physics* book and built the same way, published
as one PDF in volumes:

- **Volume I, Physical Chemistry** (Classes 11 and 12): 13 chapters in five parts. Basic concepts and
  the mole, the structure of the atom, periodicity, chemical bonding, thermodynamics, equilibrium, redox
  reactions, gases and liquids; solutions, electrochemistry, chemical kinetics (with catalysis); and, for
  JEE Advanced, the solid state and surface chemistry.
- **Volume II, Organic Chemistry**: 13 chapters in four parts. Foundations and nomenclature,
  isomerism, electronic effects, purification and analysis, hydrocarbons, haloalkanes, alcohols,
  phenols and ethers, aldehydes and ketones, carboxylic acids, amines, biomolecules, polymers, and a
  road map of every conversion.
- **Volume III, Inorganic Chemistry**: 10 chapters in three parts. Hydrogen, the s-block, groups 13–18, the d- and
  f-block elements, coordination compounds, the isolation of metals, qualitative analysis and practical chemistry,
  and environmental chemistry.

The back matter has a one-page **revision sheet** for every chapter and a full **index**.

**Read online:** https://aacharya-cs.github.io/chemistry/Chemistry.pdf (opens in the browser)<br>
**Download:** https://github.com/aacharya-cs/chemistry/releases/latest/download/Chemistry.pdf

Every push to `main` is built by CI (`.github/workflows/build.yml`), and the new PDF replaces the one
on the **Latest build** release and on the GitHub Pages site.

Every chapter ends with a summary, **problem types** (the recurring examination patterns, each with
its tell, method and trap and problems graded NEET, JEE Main and JEE Advanced with full solutions)
and practice problems with answers.

## Building

TeX Live 2023 or later with `latexmk`, chemfig, mhchem and pgfplots.

```bash
make chapters      # optional: build each chapter in parallel, filling the figure cache
make pdf           # latexmk -pdf main.tex  ->  main.pdf
make release       # also writes the compressed Chemistry.pdf (needs Python with pymupdf)
tools/chapter.sh vol2/ch06-haloalkanes   # one chapter alone -> build/test-vol2-ch06-haloalkanes.pdf
make fig F=NAME    # one figure at printed size -> figures/preview-NAME.pdf
```

## Repository layout

```
main.tex                 document skeleton: \input's the preamble and every chapter, in order
preamble.tex             packages, page layout, box environments, macros
chapters/frontmatter.tex title page, how to use the book, contents
chapters/volN/           volume.tex (divider), opening.tex, chNN-*.tex one per chapter
figures/                 bookstyle.tex (palette and styles), preview.tex, volN/ one .tex per figure
tools/chapter.sh         build one chapter on its own
tools/qualitygate.py     the countable part of the quality bar (must print PASS per chapter)
tools/stylecheck.py      house-style checks; tools/census.py content census
tools/show.py            render the PDF pages containing some text, to look at them
tools/convert/           the one-off converter from the two Markdown source books (reference only)
CLAUDE.md                conventions and workflow: read before editing
```

The book was converted from two earlier source books in pandoc Markdown; those are kept privately by
the author and are not part of this repository.

## Copyright

Copyright © 2026 Ayan Acharya. All rights reserved. No licence is granted to copy, adapt, redistribute or sell
the book, its source files or its figures, in whole or in part, without the author's written permission. Publishing
the source here does not place it under an open-source licence.
