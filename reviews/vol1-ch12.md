# Review log: Volume III, Chapter 4, The Solid State

Written 2026-12-10 from scratch (owner's request: add the Class 12 physical chemistry the book lacked), to the
book's Class-10-ready manner (why-first openings, `\inwords` glosses, small-step derivations, Maths toolkits,
plan/table/check worked examples, misconceptions, limits, a check-your-understanding box per section) and to
CLAUDE.md. Coverage checked against the NCERT Class 12 textbook and the JEE Main, NEET (UG) and JEE Advanced
2026 syllabi (Part B chapters: JEE Advanced 2026 syllabus only, quoted in the chapter's syllabus note).

Contents: 29 worked examples, 17 misconceptions, 15 figures, 10 problem types, 18 practice problems. Every number recomputed in Python (standard library). Single-chapter build 0 errors, 0 overfull
boxes; stylecheck 0 issues; qualitygate PASS. Every figure rendered and checked.

Data quoted from standard references rather than derived (spot-checked by the integrator): Pauling ionic radii (consistent with Vol I), lattice constants of common metals and salts, c/a ratios, cell parameters of sulphur, tin and graphite.

| # | where | finding | fix | status |
|---|---|---|---|---|
| 1 | whole chapter | new chapter | written and checked as above | fixed |

## Independent review (2026-12-10)

Read as an examiner, every number recomputed in Python (script kept in the reviewer's scratch folder: all worked
examples, the density table, every packing-efficiency, radius-ratio, void, density, defect and problem/practice
answer). Every one of the 15 figures rendered at 150-250 dpi and checked; the 3D cells were checked atom by atom
against fractional coordinates (sc/bcc/fcc cells, the 2x2x2 sharing block, hcp prism with B atoms over alternate
triangles, the fcc octahedral voids (body centre + 12 edge centres) and 8 tetrahedral voids, the 27-site NaCl cell,
CsCl, the zinc blende set (1/4,1/4,1/4), (3/4,3/4,1/4), (3/4,1/4,3/4), (1/4,3/4,3/4) with all 16 Zn-S bonds, and
fluorite); the silica network was checked by script (every interior Si has 3 O, every O bridges 2 Si). No atom
was misplaced and no worked or problem answer was wrong. Data agree with the rest of the book: Pauling ionic radii
(Vol I ch03/ch04, Vol IV ch01/ch02), NaCl lattice enthalpy 788 kJ/mol (Vol I ch04/ch05), Na metallic radius 186 pm
(Vol I ch03), O-H 96 pm (Vol I ch04), Fe0.95O (Vol I ch01).

| # | where | problem | fix | status |
|---|---|---|---|---|
| | **Correctness** | | | |
| 1 | Ex. ice, water and steam (Check) | "the volume is about 1600 times larger, the same factor ch:gases quoted": with liquid water at 298 K (as in the example) the ratio is 3.10e4/18.07 = 1715; ch:gases's 1600 is for liquid water at 373 K | "about 1700 times larger (about 1600 if the liquid is taken at 373 K ... the factor ch:gases quoted ... at the boiling point)" | fixed |
| 2 | Ex. radius of an iron atom (Check) | "124 pm sits sensibly between those of manganese and cobalt": the book's own table (Vol IV ch06) gives Mn 137, Fe 126, Co 125 pm, so 124 is not between them | compared instead with the 126 pm listed for Fe in ch:dfblock, noting tabulated radii refer to CN 12 and the CN 8 value is slightly smaller (links to the end of Sec. packing efficiency) | fixed |
| 3 | Fig. solid-stacking caption | "in (c) you can look straight down through the c hollows ... only after the third layer is added" is wrong: in ccp the third layer covers the c hollows; it is hcp (b) whose c positions stay open as channels through the stack | caption rewritten: in (b) the c hollows are never covered (open channels in hcp); in (c) the third layer covers them and ccp has no such channel | fixed |
| 4 | Imperfections, opening paragraph | "even the best crystals have about one site in a million wrong at room temperature" contradicts the chapter's own equilibrium estimate (3.9e-18 at 300 K) and the NCERT figure it quotes (1e6 Schottky pairs per cm3 among 1e22 ions, 1e-16) | "have some sites wrong at room temperature (most of them frozen in from when the crystal was hot), and far more near the melting point" | fixed |
| 5 | Metal deficiency | "NiO, FeS and CuO behave similarly": CuO is not a standard metal-deficient example | NiO and FeS, and Cu2O (some Cu+ become Cu2+) | fixed |
| | **Explanation** | | | |
| 6 | Voids, "The count does not depend on the cubic cell" | the claim "every sphere is a corner of 8 tetrahedral and 6 octahedral voids" was supported only by a vague contact argument | replaced by a concrete count from one fcc corner atom: 8 cells meet there (one small-cube tetrahedron in each), 6 edges meet there (an octahedral void at each edge centre); then 8N/4 and 6N/6 as before | fixed |
| | **Figures** | | | |
| 7 | Fig. solid-radius-ratio (c) | the whole rectangle was crimson, the legend's "anions touch", but its long sides are face diagonals (sqrt2 x 2r) along which the anions do not touch (the drawing shows the gap) | long sides redrawn dashed steel, short sides (cube edges) crimson; caption says so; header comment updated | fixed |
| 8 | all 15 figures | checked atom by atom and for labels, overlaps, clipping (see paragraph above) | no other change needed | fixed |
| | **Notation** | | | |
| 9 | whole chapter | no issues found (rho with "some books write d" noted; pressure not used; k_B defined at use) | none | fixed |
| | **Coherence** | | | |
| 10 | Syllabus | JEE Advanced 2026 list (classification, seven systems, close packing, fcc/bcc/hcp packing, nearest neighbours, ionic radii, radius ratio, point defects) fully covered. The old NCERT chapter's electrical and magnetic properties of solids (band picture, n/p doping, ferro-/antiferromagnetism) are not covered and are not in the 2026 list | Owner: agree to leave band theory, doping and magnetic properties out (outside every 2026 syllabus)? Recommend yes | fixed (owner's decision 2026-12-11: leave band theory, doping and magnetic properties out) |
| | **Problems** | | | |
| 11 | all 30 problem-type problems and 18 practice answers | recomputed; one defensible answer each; letters match reasons; JEE Main before JEE Advanced in every type; answers in order and same count | none | fixed |

After the review: single-chapter build 0 errors, 0 overfull boxes; stylecheck 0 issues; qualitygate PASS.
