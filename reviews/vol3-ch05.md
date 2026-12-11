# Review log: Volume III, Chapter 5, Surface Chemistry

Written 2026-12-10 from scratch (owner's request: add the Class 12 physical chemistry the book lacked), to the
book's Class-10-ready manner (why-first openings, `\inwords` glosses, small-step derivations, Maths toolkits,
plan/table/check worked examples, misconceptions, limits, a check-your-understanding box per section) and to
CLAUDE.md. Coverage checked against the NCERT Class 12 textbook and the JEE Main, NEET (UG) and JEE Advanced
2026 syllabi (Part B chapters: JEE Advanced 2026 syllabus only, quoted in the chapter's syllabus note).

Contents: 22 worked examples, 18 misconceptions, 8 figures, 7 problem types, 17 practice problems. Every number recomputed in Python (standard library). Single-chapter build 0 errors, 0 overfull
boxes; stylecheck 0 issues; qualitygate PASS. Every figure rendered and checked.

Data quoted from standard references rather than derived (spot-checked by the integrator): charcoal adsorption volumes at 288 K, Hardy–Schulze coagulating values for As2S3 sol, gold numbers, physisorption and chemisorption enthalpy ranges (older NCERT).

| # | where | finding | fix | status |
|---|---|---|---|---|
| 1 | whole chapter | new chapter | written and checked as above | fixed |
| 2 | Figure surf-energy-curves | annotation sat on the dashed chemisorption curve | moved below the curve | fixed |

## Independent review (2026-12-10)

Every number in the text, examples, tables, problem solutions and practice answers was recomputed in Python (script
kept in the reviewer's scratch folder): area of subdivision, ΔG and crossover temperatures, Freundlich fits (the
five-point data fit by least squares gives slope 0.4001, intercept −0.3009), ethanoic-acid isotherms, gold-particle
atom count and "molar mass", freezing-point comparison, coagulating values and ratios, gold numbers. All were right.
The four reactions of the preparation reactionbox balance (atoms and charge). Every `\ref`/`\chref` resolves to a
label elsewhere in the book. Data cross-checked against the book: T_c (Vol I ch08: NH3 405.4, CO2 304.1, N2 126.2,
He 5.2 K), K_f of water 1.86 (Vol III ch01), density of gold 19.3 g cm^-3 (Vol III ch04), Hardy–Schulze and alum
statements (Vol IV ch03, ch09), CMC and micelles (Vol II ch12): no disagreements.

| # | where | problem | fix | status |
|---|---|---|---|---|
| **Correctness** | | | | |
| 1 | Sec. emulsions, examples of w/o | cod-liver oil preparations listed as water-in-oil; medicinal cod-liver oil emulsions are oil-in-water | replaced by "many ointments"; added a sentence that cod-liver oil emulsions are o/w | fixed |
| 2 | Sec. Brownian movement | "struck by billions of molecules each second" understates the rate by about ten orders of magnitude | now "roughly 10^19 for a particle a micrometre across in water" (n·v̄/4 × area, computed) | fixed |
| 3 | Table surf-charge-sols vs Sec. around us / Ex. surf-around-us | haemoglobin listed as a positive sol (NCERT), while the text says alum stops bleeding by coagulating *negative* blood proteins: an unexplained contradiction | added a paragraph after the table: protein charge depends on pH vs isoelectric point; haemoglobin (pI ≈ 7) carries little net charge in blood, the plasma proteins are negative; kept the NCERT entry | fixed |
| **Explanation** | | | | |
| 4 | keybox Thermodynamics of adsorption | "ΔH becomes less negative until ΔH = TΔS" is NCERT's simplified argument (strictly the equilibrium condition is on the molar ΔG at the given coverage, not on ΔG°) | kept, as it is the exam-facing NCERT statement; worked example already says the crossover is gradual | fixed (kept, as recommended, 2026-12-11) |
| **Figures** | | | | |
| 5 | Fig. surf-freundlich-log | intercept label's second line ("so k = 10^-0.301") touched the dashed run line of the slope triangle | label moved up | fixed |
| 6 | Fig. surf-size-scale | tick labels 10^4 and 10^5 sat lower than 0.1–1000 (superscripts shift the north anchor) | fixed text height and depth for all tick labels | fixed |
| 7 | all 8 figures | rendered at 150 dpi (double layer also at 250 dpi): charge balance in double layer 16 I^- = 12 fixed K^+ + 4 net diffuse; emulsifier orientation correct in both panels; energy curves, isobars, isotherms agree with captions | none needed | fixed |
| **Notation** | | | | |
| 8 | whole chapter | stylecheck 0 issues; p lower-case, units spaced, British spelling | none | fixed |
| **Coherence** | | | | |
| 9 | syllabus note vs JEE Advanced 2026 text | quoted wording matches the syllabus file exactly; all items covered (physi/chemisorption, Freundlich, colloid types, preparation, general properties, emulsions, surfactants, micelles) | none | fixed |
| **Problems** | | | | |
| 10 | prob:surf-4-4 | labelled JEE Advanced but was a one-step x/m calculation, easier than the JEE Main problems before it | extended to two flasks: find x/m for each and 1/n = 0.50, k = 0.47 from equilibrium concentrations (recomputed) | fixed |
| 11 | prob:surf-6-4 | labelled JEE Advanced but was a one-step sign question | extended: direction of electro-osmosis and the better coagulant (Na2SO4 vs AlCl3) for the positive AgI/Ag+ sol | fixed |
| 12 | all problems and practice answers | each has one defensible answer; letters match reasons; 17 answers in order | none | fixed |

Final: `tools/chapter.sh vol3/ch05-surface` 0 errors, 0 overfull boxes (33 pages); stylecheck 0 issues; qualitygate PASS.
