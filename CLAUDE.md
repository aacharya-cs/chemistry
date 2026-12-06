# CLAUDE.md: working notes for editing this book

This repository is a chemistry textbook in LaTeX for CBSE Classes 11–12, JEE Main, JEE Advanced and
NEET, published as one PDF in volumes, built on the model of the companion *Physics* book
(`../physics`, same owner, same design, same box grammar). It was written for a student, so every
change should serve a reader learning the material for the first time: say why before how, reason
from a few ideas rather than list facts, and be candid about where a model stops working.

- **Volume I, Physical Chemistry** (8 chapters, parts A–C): basic concepts and the mole, the atom,
  periodicity, bonding, thermodynamics, equilibrium, redox, gases and liquids.
- **Volume II, Organic Chemistry** (13 chapters, parts A–D): foundations and nomenclature,
  isomerism, electronic effects, purification and analysis, hydrocarbons, haloalkanes, alcohols,
  carbonyls, acids, amines, biomolecules, polymers (reference only), the road map.
- Planned, not yet written (owner's decision, 2026-12-06): Class 12 physical chemistry (solutions,
  electrochemistry, kinetics) and inorganic chemistry (s-, p-, d-, f-block, coordination compounds,
  hydrogen, metallurgy) as further volumes.

**Origin.** Both volumes were converted (2026-12-06) from two pandoc-Markdown source books by
`tools/convert/md2tex.py` (kept for reference; do not rerun it, it would overwrite the chapters).
The sources are the zips in the repository root, extracted to `sources/` (ignored by git). The
conversion is mechanical; each chapter then gets an **upgrade pass** (Section "Upgrade pass" below).

**Correctness is the top priority**, above style and above layout. A wrong answer in a problem
book does more harm than a missing figure.

## Build and check

```bash
tools/chapter.sh vol2/ch06-haloalkanes     # one chapter on its own -> build/test-vol2-ch06-haloalkanes.pdf
python3 tools/qualitygate.py chapters/vol2/ch06-haloalkanes.tex   # must print PASS
python3 tools/stylecheck.py chapters/vol2/ch06-haloalkanes.tex    # 0 issues
python3 tools/show.py build/test-vol2-ch06-haloalkanes.pdf "caption words"   # render pages -> build/show/*.png
latexmk -pdf main.tex                      # the whole book (~2 min with a warm figure cache)
grep -c '^!' main.log; grep -c undefined main.log   # both 0
```

Single-chapter builds show references to other chapters as `??`; that is expected. Several
chapters can be built at once (each has its own jobname). Figures drawn with `\tikzfig` are cached
in `figures-cache/` (shell-escape via `.latexmkrc` and `tools/chapter.sh`); after editing
`figures/bookstyle.tex` run `rm -rf figures-cache`. A figure file edited by hand is redrawn
automatically (the cache keys on the picture's code).

Baseline after conversion (2026-12-06): 311 pages, 0 errors, 0 undefined references, 196 figures.
Tools: TeX Live 2023 (chemfig 1.6, mhchem, pgfplots 1.18), pandoc 3, ghostscript. There is no
poppler (`pdftotext`, `pdfinfo`) and no numpy: use `gs` (as `tools/show.py` does) and the Python
standard library.

## Structure

- `main.tex` only `\input`s files. `preamble.tex` holds every package, environment and macro (add
  new ones there, never in a chapter). `figures/bookstyle.tex` holds the figure palette and styles.
- Files: `chapters/frontmatter.tex`; per volume `chapters/volN/volume.tex` (the `\volumedivider`),
  `chapters/volN/opening.tex` (unnumbered `\volumeopening{About This Volume}`: purpose, map of the
  volume, notation; no numbered boxes or figures), then `chapters/volN/chNN-slug.tex`.
- Chapters start `\ncertchapter{n}{Title}\chlabel{ch:slug}`. A `\partdivider` is the first thing
  in the first chapter of its part. Volume I: A (ch01–03), B (ch04–05), C (ch06–08). Volume II:
  A (ch01–04), B (ch05–06), C (ch07–10), D (ch11–13).
- Chapter labels. Volume I: `ch:basic ch:atom ch:periodic ch:bonding ch:thermo ch:equilibrium
  ch:redox ch:gases`. Volume II: `ch:orgfound ch:isomerism ch:electronic ch:purification
  ch:hydrocarbons ch:halo ch:alcohols ch:carbonyl ch:acids ch:amines ch:biomolecules ch:polymers
  ch:roadmap`. `\chref{ch:halo}` prints "Chapter~6" in its own volume and "Volume~II, Chapter~6"
  from the other. **Never type a chapter, section, figure or problem number**: use `\ref`.
- Each label prefix belongs to one chapter: Volume I `basic atom periodic bond thermo eqm redox gas`,
  Volume II `found isomer elec purif hydro halo alc carbonyl acid amine bio poly roadmap`. Labels look
  like `sec:halo-sn2-mechanism`, `fig:halo-sn2-rates`, `arch:halo-3`, `prob:halo-3-2`, `ex:halo-...`,
  `tab:halo-...`. Labels must be unique book-wide (stylecheck reports duplicates).
- Inside a chapter: `\section` = a part of the chapter (formerly the source's `##`), `\subsection` =
  a numbered topic (formerly `### N.`), `\subsubsection` = a run-in topic.
- **Every chapter ends in this order**: `\section{Summary}`, `\section{Problem Types}`,
  `\section{Practice Problems}` (an `enumerate`, then `\subsection*{Answers}` with an `enumerate` of
  the same length), and optionally `\section{Challenge Problems}`.

## Box semantics

All numbered boxes share one counter per chapter (`bxcount`, printed chapter.N). Choose by meaning:

| Environment | Look | Use for |
|---|---|---|
| `defbox{Title}` | rules above and below | Definition |
| `keybox{Title}` | rules above and below | Result: a law or formula to carry forward |
| `ideabox{Title}` | rules above and below | Key idea: the central principle of a section |
| `reactionbox{Title}` | rules above and below | Reaction: reagents, conditions, products of a standard or named reaction |
| `methodbox{Title}` | rules above and below | Method: a procedure (balancing, naming, assigning R/S) |
| `tablebox{Title}` | rules above and below | Table of data or results (`\label{tab:...}` after `\end{tabular}`) |
| `derivbox{Title}` | left hairline | Derivation |
| `mechbox{Title}` | left hairline | Mechanism: curly arrows plus the argument |
| `exbox{Title}` | left hairline, ends with a square | Worked example (`\label{ex:...}` after the title) |
| `archetype{Title}` | left hairline | Problem type: `\tell`, `\method`, `\trap`, then `\prob{Level}` ... `\sol` ... |
| `beyondbox{Title}` | left hairline, small | Beyond the syllabus: true, illuminating, not examined |
| `remarkbox{Title}` | left hairline, small | Remark, aside, history |
| `challengebox{Title}` | left hairline | Challenge problem (`\challengeans{...}`) |
| `misconception` | light hairline, italic lead | A specific error that costs marks (the chemistry form of `trapbox`) |
| `trapbox{lead}` | light hairline | Caution, with a lead phrase |
| `connection` | light hairline | Why it matters: the idea in the world |
| `notepanel` | light hairline | A factual side note |
| `motivbox{Lead}`, `\inwords{}`, `\scopebox{}`, `\why{}` | light hairline | Motivation, plain-words gloss, syllabus note |

A box title is never empty. Don't nest boxes. Never put a `figure` float inside a box: use
`\begin{figbox}...\figcaption{fig:...}{...}\end{figbox}` (inline, unfloated) there.
`\ans{...}` right-aligns a short answer at the end of a practice problem.

### Problem types

```latex
\begin{archetype}{S$_\mathrm{N}$1 versus S$_\mathrm{N}$2 reactivity}\label{arch:halo-3}
\tell The question names a substrate and conditions and asks which mechanism, or ranks rates.
\method One paragraph: the general procedure. This is the most important part.
\trap The specific way students lose the mark (one or two sentences).
\prob{NEET}\label{prob:halo-3-1} Question ... (a) ... (b) ... (c) ... (d) ...
\sol (b), because ...
\prob{JEE Main}\label{prob:halo-3-2} ...
\sol ...
\prob{JEE Advanced}\label{prob:halo-3-3} ...
\sol ...
\end{archetype}
```

- Levels are exactly `NEET`, `JEE Main`, `JEE Advanced`, in that (difficulty) order within a problem
  type. The Physical Chemistry source used a bare `JEE`: decide honestly between JEE Main and JEE
  Advanced, and reorder (renumbering means relabelling `prob:` labels and fixing references).
- A solution is decided and final: never "actually", "wait", "the intended answer is". If a question
  admits two answers, rewrite the question. The question must determine the answer.
- Multiple-choice options inline `(a) ... (b) ...`; the solution states the letter **and** the reason.
- **Recompute every number in Python** (standard library) before you keep it: molar masses,
  percentages, pH, equilibrium constants, energies, isomer counts. Round at the end.
- Text and drawing must agree (name, formula, carbon count).

## Style conventions (keep these consistent)

- **A formal book, not a slide deck.** Text is black. Colour lives in the figures only; boxes are
  hairline rules.
- **No em dashes** (neither `---` nor the Unicode character). Use a comma, colon, semicolon,
  parentheses or a new sentence. En dashes (`--`) only for ranges (`373--415 K`) and named pairs
  (Friedel--Crafts, Born--Haber, Hell--Volhard--Zelinsky).
- **British spelling**: sulphur, sulphuric, aluminium, colour, vapour, centre, analyse, ionise,
  polarise, -isation, haemoglobin, oestrogen; `towards`. No "i.e."/"e.g." (write "that is," / "for
  example"). Tone: clear, direct, warm, for a capable 16–18-year-old; no padding.
- **Maths and formulae.** Inline `\(...\)` or `$...$` (both appear; don't churn). Formulae upright:
  `\(\mathrm{CH_3COOH}\)`, bonds inside `\mathrm` as `{-}`, `{=}`, `{\equiv}`. Reaction arrows with
  conditions `\(\mathrm{A \xrightarrow{reagent} B}\)`. Equilibrium `\rightleftharpoons`; resonance
  `\leftrightarrow` only. R', R'' always in math. In a sectioning title with maths use
  `\texorpdfstring{...}{plain}`; never `\text{N}` in a subscript inside a title (missing-font crash):
  write `S$_\mathrm{N}$2`.
- **Units**: a space between number and unit, `\(\mathrm{kJ\,mol^{-1}}\)`, pm for bond lengths;
  `p\(K_a\)`, `p\(K_b\)` (never bare "pKa"); `sp\(^3\)`. K for reaction conditions; never mix K and
  °C in one table or comparison.
- **Names** (organic): IUPAC names in prose with locants before the suffix (butan-2-ol, but-1-ene,
  ethanoic acid, propanone); common names only where they are the exam or real-world name, first
  given with the systematic one (acetone (propanone), phenol, aniline, toluene). Italic prefixes
  *o-, m-, p-, cis, trans, tert-, sec-, n-, meso, E, Z, R, S*; D and L upright. Saytzeff,
  Markovnikov, Hofmann. Electronic effects +I, −I, +R, −R.
- **Notation, Volume I**: amount `n` (mol), molar mass `M`, molarity `M` the unit only (write
  "molarity \(c\)" when a symbol is needed), molality `m` (the unit mol kg\(^{-1}\)); pressure `p`,
  volume `V`, temperature `T` (kelvin); `R`, `N_A`, `k_B`; internal energy `U` (NCERT writes `U`;
  say once that some books use `E`), enthalpy `H`, entropy `S`, Gibbs energy `G`, with `\Delta_r H^\circ`
  style subscripts; heat `q`, work `w` with the IUPAC sign convention (work done **on** the system is
  positive), stated once in Chapter 5. Equilibrium constants `K_c`, `K_p`, `K_w`, `K_a`, `K_b`,
  `K_{sp}`; reaction quotient `Q`. Frequency `\nu`, wavelength `\lambda`, Planck's `h`.
- **Cross-volume links.** Where Organic rests on Physical (hybridisation, resonance, inductive
  effect, equilibrium constants, p\(K_a\), enthalpy) say so with `\chref`; where Physical has an
  organic application, point forward. Keep the two volumes' data (p\(K_a\) values, bond enthalpies,
  bond lengths) consistent: grep both volumes before changing a value.

## Figures

- Floats: `\begin{figure}[htbp]\centering\tikzfig{NAME}\figcaption{fig:label}{Caption.}\end{figure}`.
  `\tikzfig` caches the picture; use `\figinput{NAME}` for figures containing chemfig drawings,
  several pictures, or `\def` macros with `#` parameters (these cannot be cached).
- Any `#` in a figure file (a `\def` with parameters, or a `tikzset` style taking `#1`) also forces
  `\figinput`: the cache cannot take macro parameters.
- When renaming a figure, change the file name, the `\tikzfig`/`\figinput` argument, the `fig:` label,
  every `\ref` to it, and the `% fig:...` header comment in the figure file.
- A long `\mathrm{...}` equation in running text cannot break across lines and causes overfull boxes:
  display it, or split the `\mathrm` at the arrows.
- One file per figure in `figures/volN/NAME.tex` holding only the drawing. The caption says what to
  notice, not just what is drawn. **Every figure is cited in the text** (`Figure~\ref{fig:...}`) where
  it is meant to be looked at.
- Colours: the book palette of `figures/bookstyle.tex` (`cInk cPrim cTeal cAcc cCrim cFor cSteel cPlum
  cAmber cGrey`); the source books' names `hlblue hlred hlgreen hlteal hlvio hlamb hlmag hlgrey`
  (and `...bg` pale fills) are mapped onto it and may stay. Curly arrows crimson (`curly`), fish-hooks
  primary (`fishhook`), highlighted atoms and new bonds crimson, annotations grey.
- Minimum printed text 6.5pt. Draw at printed size; no `scale=`/`width=` to shrink text.
- **Always render and look** (`tools/show.py`) at every figure, mechanism and table you create or
  edit. Compiling is not being right: chemfig happily draws a molecule with the wrong number of
  carbons. Check carbon and H counts, charges, lone pairs, double-bond positions, wedges, arrow start
  and end points (a curly arrow starts at a lone pair or a bond, never at a + charge or an H atom; a
  hydride shift starts on the C–H bond; two fish-hooks per homolysis), overlapping labels, clipping.
- chemfig traps: `\lewis` was removed in 1.6 (use `\charge{90=\:}{O}`); an atom beginning `(` must be
  braced `{(CH_3)_3C}`; ring `*6(...)` starts at the top vertex going counter-clockwise; aromatic rings
  as Kekulé structures; `\ce{}` breaks on apostrophes; no `\ce` in pgfplots symbolic coordinates.

## Upgrade pass (one chapter at a time)

The converted chapters are faithful to the sources but not yet in the house style. A chapter is
upgraded when `tools/qualitygate.py` prints PASS for it and a reader would pass it against
`tools/quality-rubric.md`. In order:

1. **Read** the whole chapter source (and, for context, the neighbouring chapters' openings). Keep
   every piece of content: nothing is deleted unless it is wrong or duplicated, and then say so in the
   commit message. Use `python3 tools/census.py` before and after.
2. **Opening.** Keep the narrative hook. After it add `\begin{motivbox}{What this chapter does, and
   what it builds on} ... \end{motivbox}`: what the chapter covers, why in this order, which earlier
   chapters it uses (`\chref`, including the other volume), what comes next.
3. **Prose.** Remove every em dash. British spelling. Turn inline "**Worked example:** ..."
   paragraphs into `exbox`es (use `exbox`, not `\wex`: the gate counts `exbox`). Give every box a real title. Where a source `keyeq` became a bare
   `keybox`, title it with the law's name. Convert major data tables into `tablebox`es with a label,
   and cite them (`Table~\ref{tab:...}`). Make sure each section says why it comes next.
4. **Correctness.** Check every statement and every number (recompute in Python). Fix errors; follow
   NCERT for exam-facing statements where conventions differ.
5. **Teaching quality.** Every major concept has its need, definition, intuition, a worked use, its
   misconception, and its limits. Add worked examples (`exbox`) where a result is used but never
   shown in use; add `misconception` boxes for the standard traps. Derive what a Class 11–12 student
   can follow (`derivbox`); otherwise say "stated without proof, because ...".
6. **Figures.** Render every figure (`tools/show.py`) and fix what is wrong (chemistry, overlaps,
   clipping, text below 6.5pt). Cite every figure in the text. Rename a figure and its label if the
   automatic name is meaningless (`halo_s_2_s` -> `halo_sn2_sn1_compare`; rename the file too).
7. **Summary.** `\section{Summary}` with an `\begin{itemize}[itemsep=2pt]` of at least six bold-led items (the results and
   rules to carry forward), then a `\smallskip\noindent\textbf{What to carry forward.}` paragraph
   linking forward with `\chref` (see `../physics/chapters/vol5/ch01-shm.tex`).
8. **Problem Types.** Every `archetype` gets a `\tell` (how to recognise the pattern) and a `\trap`
   (where marks are lost) around its existing `\method`. Levels exactly NEET / JEE Main / JEE
   Advanced in order; every solution final and recomputed. Add a problem where a type has only one.
9. **Practice Problems.** At least 10, graded from routine to demanding and covering the chapter,
   answers in `\subsection*{Answers}` (same count, same order). Add problems where the source has
   fewer; every answer recomputed.
10. **Build and look.** `tools/chapter.sh volN/chNN-slug`: 0 errors, no overfull box over 1pt, no
    missing glyph. Render and look at every page you changed. Then `python3 tools/qualitygate.py
    chapters/volN/chNN-slug.tex` must print PASS.
11. **Commit** with a message saying what changed and why (one chapter per commit is fine).

Never declare a chapter finished while its build has errors or the gate fails.

## Status

See the git log. Upgraded chapters (2026-12-06): Vol I ch07 (pilot).
Open questions for the owner: molar volume 22.4 L (1 atm, used in ch01 and ch07) or NCERT's 22.7 L (1 bar)?
May $\Delta G^\circ=-nFE^\circ$ be stated without proof in ch07 before the electrochemistry volume exists?
