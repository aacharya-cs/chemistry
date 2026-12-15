# CLAUDE.md: working notes for editing this book

This repository is a chemistry textbook in LaTeX for CBSE Classes 11–12, JEE Main, JEE Advanced and
NEET, published as one PDF in volumes, built on the model of the companion *Physics* book
(`../physics`, same owner, same design, same box grammar). It was written for a student, so every
change should serve a reader learning the material for the first time: say why before how, reason
from a few ideas rather than list facts, and be candid about where a model stops working.

- **Volume I, Physical Chemistry** (13 chapters, parts A–E; Classes 11 and 12 merged into one volume 2026-12-11,
  owner's request): basic concepts and the mole, the atom, periodicity, bonding, thermodynamics, equilibrium, redox,
  gases and liquids (ch01–08, Class 11); solutions, electrochemistry (builds on the electrode-potential introduction
  of ch07), chemical kinetics with catalysis (ch09–11, Class 12, written 2026-12-10); and, examined only in JEE
  Advanced, the solid state and surface chemistry (ch12–13, checked against the JEE Advanced 2026 syllabus).
- **Volume II, Organic Chemistry** (13 chapters, parts A–D): foundations and nomenclature,
  isomerism, electronic effects, purification and analysis, hydrocarbons, haloalkanes, alcohols,
  carbonyls, acids, amines, biomolecules, polymers and everyday chemistry (full JEE Advanced content, owner's
  decision 2026-12-06; not in JEE Main or NEET), the road map.
- **Volume III, Inorganic Chemistry** (10 chapters, parts A–C; written 2026-12-10, owner's request): hydrogen,
  s-block, groups 13–14, 15–16, 17–18, d- and f-block, coordination compounds, isolation of metals, qualitative
  analysis and practical chemistry, environmental chemistry. Hydrogen, s-block, metallurgy, systematic salt
  analysis and environmental chemistry are JEE Advanced only (2026 syllabus); the rest is in all three exams.

**Origin.** Both volumes were converted (2026-12-06) from two pandoc-Markdown source books by
`tools/convert/md2tex.py` (kept for reference; do not rerun it, it would overwrite the chapters).
The sources are the two zips in the repository root (kept locally, ignored by git and never pushed),
extracted to `sources/` (also ignored). The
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
  in the first chapter of its part. Volume I: A (ch01–03), B (ch04–05), C (ch06–08), D (ch09–11),
  E (ch12–13). Volume II: A (ch01–04), B (ch05–06), C (ch07–10), D (ch11–13). Volume III: A (ch01–05),
  B (ch06–07), C (ch08–10).
- Chapter labels. Volume I: `ch:basic ch:atom ch:periodic ch:bonding ch:thermo ch:equilibrium
  ch:redox ch:gases ch:solutions ch:electrochem ch:kinetics ch:solidstate ch:surface`. Volume II: `ch:orgfound ch:isomerism ch:electronic ch:purification
  ch:hydrocarbons ch:halo ch:alcohols ch:carbonyl ch:acids ch:amines ch:biomolecules ch:polymers
  ch:roadmap`. Volume III: `ch:hydrogen
  ch:sblock ch:pblock-bc ch:pblock-no ch:pblock-halnoble ch:dfblock ch:coordination ch:metallurgy ch:qualanalysis
  ch:environment`.
  `\chref{ch:halo}` prints "Chapter~6" in its own volume and "Volume~II, Chapter~6"
  from the other. **Never type a chapter, section, figure or problem number**: use `\ref`.
- Each label prefix belongs to one chapter: Volume I `basic atom periodic bond thermo eqm redox gas
  soln echem kin solid surf`, Volume II `found isomer elec purif hydro halo alc carbonyl acid amine bio poly roadmap`,
  Volume III `hgen sblk pbc pno phx dfblk coord metal qual envir`. Labels look
  like `sec:halo-sn2-mechanism`, `fig:halo-sn2-rates`, `arch:halo-3`, `prob:halo-3-2`, `ex:halo-...`,
  `tab:halo-...`. Labels must be unique book-wide (stylecheck reports duplicates).
- Inside a chapter: `\section` = a part of the chapter (formerly the source's `##`), `\subsection` =
  a numbered topic (formerly `### N.`), `\subsubsection` = a run-in topic.
- **Revision sheets** (back matter, after Volume III; added 2026-12-11): `chapters/revision/vN-chNN.tex`, one per
  chapter, `\begin{revisionsheet}{ch:label}` with `\revhead{...}` sections (Key ideas, Key equations or Key reactions,
  Data to remember, always ending with Common traps). Each must stay **one page**; every fact must match its chapter, so
  when you change a value in a chapter, grep its sheet too. Check with the `main.toc` page numbers after a full build.
  Headings, in order: Key ideas; Key equations and/or Key reactions; optionally one of Data to remember, Trends and
  orders, Tests; always last Common traps.
- **Index** (added 2026-12-11; about 3600 entries): `\index{...}` right after the indexed word, where a term is
  defined or mainly treated (one to three places per chapter), only in teaching text: never in titles, box-title arguments,
  captions, maths, `\ce`/`\mathrm`, or the Summary and problem sections. Headwords lower-case unless a proper name,
  singular, compounds by name not formula, one level of subentry (`defect!Schottky`); a plain sort key before `@` for any
  maths, accent or italic (`pKa@p$K_a$`, `Huckel's rule@Hückel's rule`, `meta director@\emph{meta} director`). Use the
  forms already in the index (grep `\index{term` first). Synonyms and older names go in `chapters/index-xrefs.tex` as
  `|see{...}` (alias not itself indexed) or `|seealso{...}`, never in a chapter. Letter headings come from `index.ist`.
  stylecheck ignores sort keys.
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
  example"). Tone: clear, direct, for a capable 16–18-year-old; no padding.
- **Objective voice** (owner's decision, 2026-12-13): no second person anywhere in the book (no "you", "your";
  write impersonally or in the passive: "the table shows", "can be seen", "how can X be distinguished from Y?"),
  and no references to earlier school years (no "Class 9", "Class 10"; say "familiar", "elementary" or just state
  the fact). "We" for the book's own argument is allowed. Class 11/12 appear only as facts about syllabi and NCERT
  textbooks. Wedges point "towards the viewer". stylecheck flags violations.
- **Uniform notation decided 2026-12-13** (book-wide; apply in new text): reaction quantities \(\Delta_\mathrm{r}G^\circ\),
  \(\Delta_\mathrm{r}H^\circ\), \(\Delta_\mathrm{r}S^\circ\) (bare ΔH only for a general process or a phase change); bond enthalpy
  \(\Delta_\mathrm{bond}H(\mathrm{X{-}Y})\); hydrogenation \(\Delta_\mathrm{hydrog}H^\circ\) (\(\Delta_\mathrm{hyd}H\) is hydration);
  steps ΔH(step 1); ionisation \(\Delta_\mathrm{i}H_1\) in maths (IE only as a word); electronic effects upright −I, +R;
  degree of substitution 1°, 2°, 3°; angles \(109.5^\circ\); boiling and melting points and conditions in kelvin (°C in
  parentheses only for an everyday reading, or where the Celsius scale is the lesson); mmHg; numbers of five or more
  digits with a thin space; units in maths mode; worked-example sub-labels bold run-ins ending in a full stop
  (\textbf{What we know.} \textbf{What we want.} \textbf{Plan.} \textbf{Solve.} \textbf{Check.}); Étard; "enthalpy" (not heat
  or energy) of hydrogenation, lattice, hydration; "%" after numbers; first use "acetone (propanone)", "acetic acid
  (ethanoic acid)"; oxidation state = oxidation number, said at first use. Each topic has one home chapter in reading
  order (for example van der Waals forces Vol I ch04, bond-enthalpy estimates ch05, vapour pressure ch06, Z_eff ch02,
  equivalents ch01, catalysis ch11, Lassaigne Vol II ch04, organic tests Vol II ch13); elsewhere recap with \chref.
- **No Class-10 maths** (owner's decision, 2026-12-13): the book does not teach maths or physics that anyone who has
  passed the Class 10 examination knows (scientific notation, averages, proportion, roots, linear and quadratic
  equations, Pythagoras, LCM, unit conversion, equations of motion). Such ``Maths toolkit'' boxes were removed; keep
  only toolkits for what goes beyond Class 10 (logarithms, approximations, gradients, counting) or chemistry-specific
  methods (the mole as a conversion factor, before--change--after tables, millimoles, Hess cycles).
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
- **Notation (book-wide; one symbol, one meaning).** Follow NCERT/IUPAC:
  - amount `n` (mol); molar mass `M` (g mol\(^{-1}\)); number of particles `N`; Avogadro `N_A`;
    mass `m`; molarity written as concentration `c` or `[\mathrm{A}]` with unit `M` = mol L\(^{-1}\);
    molality `m` (mol kg\(^{-1}\), as NCERT; in a passage that also needs a mass, write the mass `w`,
    as NCERT does); mole fraction `x_\mathrm{A}`; mass percentage in words (% w/w).
  - **pressure lower-case `p`** (`pV=nRT`, `p_\mathrm{ext}`, partial pressure `p_\mathrm{A}`, total
    `p_\mathrm{total}`), volume `V`, temperature `T` in kelvin (Celsius `t`), gas constant
    `R = 8.314\ \mathrm{J\,K^{-1}\,mol^{-1}} = 0.0831\ \mathrm{L\,bar\,K^{-1}\,mol^{-1}}` (NCERT order, K before mol) (also
    `0.0821 L atm` where a problem is in atm), Boltzmann `k_\mathrm{B}`.
  - **STP is 273.15 K and 1 bar; molar volume of an ideal gas at STP is 22.7 L mol\(^{-1}\)** (owner's
    decision, 2026-12-06, following current NCERT). Recompute every answer that used 22.4. Say once (in
    Vol I ch01 and ch08) that older books use 22.4 L at 1 atm, 273 K. Volume strength of
    \(\mathrm{H_2O_2}\) also uses 22.7.
  - Thermodynamics: internal energy `U` (some books write `E`: say so once), enthalpy `H`, entropy `S`,
    Gibbs energy `G`; standard state `^\circ` (written `^\circ`, not `^\ominus`); subscripts
    `\Delta_\mathrm{r}H^\circ`, `\Delta_\mathrm{f}H^\circ`, `\Delta_\mathrm{c}H^\circ`,
    `\Delta_\mathrm{vap}H`; heat `q`, work `w`, IUPAC sign convention (positive when **received** by the
    system), `\Delta U = q + w`; heat capacities `C_p`, `C_V`, specific heat `c`.
  - Equilibrium: `K_c`, `K_p`, `K_w`, `K_a`, `K_b`, `K_\mathrm{sp}`, `Q`; degree of dissociation
    `\alpha`; p\(K_a\) in prose; pH upright.
  - Periodicity: ionisation enthalpy `\Delta_\mathrm{i}H` (successive `\Delta_\mathrm{i}H_1, \Delta_\mathrm{i}H_2`;
    "IE" only as a shorthand in words), electron-gain enthalpy `\Delta_\mathrm{eg}H`, electron affinity
    `A_\mathrm{e}`, Pauling electronegativity `\chi` (NCERT one-decimal values).
  - Normality `N` only in titration passages, defined locally; elsewhere `N` is a number of particles.
  - Charges drawn on structures may use `\ominus`/`\oplus` symbols where a plain sign is too small;
    `^\circ` remains the standard-state mark.
  - Electrochemistry (introduced in Vol I ch07): `E^\circ`, `E_\mathrm{cell}`, Faraday `F`, `\Delta G^\circ = -nFE^\circ`.
  - Atom: frequency `\nu`, wavelength `\lambda`, wavenumber `\bar\nu`, Planck `h`, speed of light `c`
    (beware: also concentration; never both in one passage), principal quantum number `n`, `l`, `m_l`,
    `m_s`, Rydberg `R_\mathrm{H}` (never bare `R`, the gas constant), effective nuclear charge
    `Z_\mathrm{eff}`, screening constant `\sigma`.
  - Organic: R, R', Ar, X (halogen), Nu (nucleophile), E\(^+\) (electrophile), LG; +I, −I, +R, −R;
    δ+ written `\delta+` in math **outside** `\mathrm` (Greek inside `\mathrm` prints as a ligature).
  - Every symbol is defined at or before first use **in each chapter** where it reappears.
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

## Review and upgrade pass (one chapter at a time)

The converted chapters are faithful to the sources but not yet good enough. The owner, reviewing the
book, found explanations that were not comprehensive and thorough in many places, and figures with
missing components, wrong labels and overlapping parts. Each chapter therefore gets a **careful
review** followed by fixes. A chapter is done when `tools/qualitygate.py` prints PASS, every finding
in its review log is resolved, and a reader would pass it against `tools/quality-rubric.md`.

**The review log.** Write `reviews/volN-chNN.md` (create the folder if needed): a table of findings,
one row each: `| # | where (section / box / figure) | problem | fix | status |`, grouped
**Correctness**, **Explanation and foundations**, **Figures**, **Notation**, **Coherence**,
**Problems**. Status is `fixed` or `owner` (needs the owner's decision; say what you recommend). This
log is the proposal the owner reads; keep entries specific ("Fig. ionisation-trend: Ne point missing,
N/O dip labelled on wrong element" not "fixed figure").

In order:

1. **Read** the whole chapter and the openings and summaries of the chapters it depends on. Keep every
   piece of content: nothing is deleted unless it is wrong or duplicated (log it). `python3
   tools/census.py` before and after.
2. **Explanations from the foundations.** For every concept, check that a student who has read only
   the earlier chapters could follow it. Each concept needs, in order: why we need it (the question or
   observation it answers); the definition; the physical picture or intuition (from electrostatics,
   orbitals, energy and entropy, sterics, as appropriate); a derivation where a Class 11-12 student can
   follow one (`derivbox`), otherwise "stated without proof, because ..."; a worked use (`exbox`);
   its standard misconception (`misconception`); and its limits (where the model fails). Fill every
   gap: terse paragraphs that state a result without the reasoning must be expanded; a term used before
   it is defined must be defined or linked back with `\chref`/`\ref`. Rules learned as lists
   (exceptions, orders, trends) must be explained, not just listed.
3. **Coherence.** The opening hook, then the `motivbox` "What this chapter does, and what it builds on"
   (links back, including the other volume, and forward). Every section opens by saying why it comes
   next; every section ends leading into the next. No repetition between sections; no contradiction
   with other chapters (grep the book for the same data: p\(K_a\), bond lengths and enthalpies,
   electronegativities, radii). Remove em dashes; British spelling; every box titled (the light-rule
   `misconception`, `connection`, `notepanel` take no title); "**Worked example:**" paragraphs become
   `exbox`es; major data tables become labelled, cited `tablebox`es.
4. **Notation.** Apply the book-wide notation above to every symbol in prose, boxes, figures and
   problems (pressure `p`, STP 22.7 L, `R_\mathrm{H}` vs `R`, and so on). `tools/stylecheck.py` flags some
   of it (capital P for pressure, Greek inside `\mathrm`).
5. **Correctness.** Check every statement and recompute every number in Python (standard library).
   NCERT for exam-facing statements where conventions differ; mention the alternative only if it helps.
6. **Figures: audit every one.** Render at 150 dpi (`python3 tools/show.py PDF "caption words" --dpi
   150`) and Read the PNG. For each figure, list what the caption and the surrounding text say it
   shows, and check every item is drawn, labelled correctly, and legible: missing atoms, bonds, lone
   pairs, charges, arrows, axes, axis labels, units, tick values, legend entries; labels on the wrong
   curve or element; labels or arrows overlapping each other or the drawing; text clipped at the edge;
   text below 6.5pt; chemistry or data that is wrong (curve shapes, trends, energy orderings, orbital
   phases, VSEPR geometries, carbon and H counts, arrow start and end points). Fix by editing the
   figure file, or redraw from scratch if it is muddled. Re-render and look again after every fix. Add a
   figure wherever the text describes something a picture would make clear (shapes, orbital overlap,
   energy profiles, apparatus, data trends) and none exists. Cite every figure in the text.
7. **Summary** (`\begin{itemize}[itemsep=2pt]`, at least six bold-led items, then the "What to carry
   forward" paragraph with `\chref` links).
8. **Problem types.** `\tell`, `\method`, `\trap` for each; levels exactly NEET / JEE Main / JEE
   Advanced in order (decide honestly for a bare "JEE"; renumber `prob:` labels and fix references);
   every solution final and recomputed; at least two problems per type.
9. **Practice problems.** At least 10, graded, covering the chapter, answers same count and order.
10. **Build and look.** `tools/chapter.sh volN/chNN-slug`: 0 errors, no overfull box over 1pt, no
    missing glyph; look at every page; `python3 tools/qualitygate.py chapters/volN/chNN-slug.tex` PASS.

Never declare a chapter finished while its build has errors, the gate fails, or a log entry is open
(other than `owner`).

## Status

**Renumbering, 2026-12-11.** The book had four volumes until 2026-12-11: the Class 12 physical chemistry was
Volume III (ch01–05) and inorganic chemistry Volume IV. They are now Volume I ch09–13 and Volume III. Git history,
older commit messages and the review logs written before that date use the old numbers (the logs themselves were
renamed: `reviews/vol1-ch09..13.md`, `reviews/vol3-chNN.md`).

See the git log and `reviews/`. 2026-12-07 to 2026-12-09: every chapter's main text had a **foundations-first
enrichment** (why-first openings from familiar elementary facts, `\inwords` glosses, small-step derivations, "Maths toolkit"
method boxes, worked examples laid out as know/want/plan/solve/check, misconceptions, limits, and a
`remarkbox{Review questions}` with an `enumerate` at the end of every section); the book is about 1030
pages, 0 errors, every chapter PASS. Keep that manner in new text (in the objective voice above), and cross-reference an existing toolkit
(grep "Maths toolkit") rather than writing a second one. All 21 chapters of the original two volumes had the full review pass and the book-wide
consistency pass (`reviews/book-consistency.md`), 2026-12-06: 596 pages, 0 errors, 0 undefined
references, every chapter PASS. Pilot upgrades (2026-12-06, under the earlier, lighter brief): Vol I
ch07, Vol II ch06; both get the full review pass too. Owner's decisions (2026-12-06): STP molar volume
22.7 L; Vol I ch07 gives a basic introduction to electrode potentials and \(\Delta G^\circ=-nFE^\circ\)
(before the Class 12 electrochemistry chapter, now Vol I ch10). Owner's decisions (2026-12-11): Vol I ch12 (solid state) originally left out band theory, n/p doping and magnetic properties of solids (in no 2026 syllabus); superseded 2026-12-14 by the owner's rule that every physical/bonding concept Vol II/III use is taught in Vol I, so they are now in ch12 under a \scopebox (Vol III relies on them); Vol II ch11 keeps the measured glucose rotations (+112, +18.7, +52.7) with NCERT's +52.5 noted. Policy for NCERT-versus-measured data (e.g. C-Cl in
chlorobenzene 169 pm in NCERT): use the NCERT value in exam-facing text and give the measured value in
a note.

**Copyright (owner's decision, 2026-12-16):** the book is "Copyright © 2026 Ayan Acharya. All rights reserved." (copyright
page behind the title page, README section). The owner intends to publish and sell it: never add an open licence.
