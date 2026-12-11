# Review log: Volume IV, Chapter 9, Qualitative Analysis and Practical Chemistry

Written 2026-12-10 from scratch (owner's request: add the inorganic and practical chemistry the book lacked), to the
book's Class-10-ready manner and to CLAUDE.md, with the volume's organising rule: every fact predicted from periodic
properties first, then where the prediction fails and why. Coverage checked against the JEE Advanced 2026 syllabus
(quoted in the chapter's syllabus note) and the JEE Main and NEET (UG) 2026 syllabi.

Contents: 36 worked examples, 19 misconceptions, 7 figures, 11 problem types, 17 practice problems. Every number recomputed and every equation checked for atoms and charge in Python (standard library).
Single-chapter build 0 errors, 0 overfull boxes; stylecheck 0 issues; qualitygate PASS. Every figure rendered and
checked.

Data quoted from standard references rather than the book (spot-checked by the integrator): sulphide and hydroxide Ksp values (NCERT table), PbCl2, BaCO3, BaCrO4 Ksp, CuSO4 hydration-cycle enthalpies, clock-reaction rate constant.

| # | where | finding | fix | status |
|---|---|---|---|---|
| 1 | whole chapter | new chapter | written and checked as above | fixed |

## Independent review (2026-12-10)

Every number in the text, examples, problems and answers recomputed in Python (standard library); 29 equations checked
for atoms and charge with a formula counter (scratch script, not in the repository). All 7 figures rendered at 150 dpi and
checked against the text: sulphide-pH curve and all six thresholds recomputed from the stated constants (correct); clock
plot points 1/88 ... 1/18 s^-1 correct; the four flow charts agree with the text and tables. Syllabus list (JEE Advanced
2026 "Principles of Qualitative Analysis"; JEE Main/NEET practical unit) fully covered.

| # | where | problem | fix | status |
|---|---|---|---|---|
| | **Correctness** | | | |
| 1 | Sec. sulphate confirmation; Ex. "A white precipitate with barium chloride"; Table "Confirmatory tests for the syllabus anions"; Summary | Said sulphate is the base of a "strong acid" HSO4- so "even concentrated acid protonates only a small fraction" and protons "do not lower [SO4 2-] appreciably". False: with pKa about 2, sulphate is mostly HSO4- in 1 M acid. | Rewritten: protonation lowers [SO4 2-] only about 100-fold and releases no gas, so BaSO4 solubility rises only from 1e-5 to about 1e-4 M (computed); carbonate leaves as CO2, so nothing limits dissolution. Table and summary cells reworded to match. | fixed |
| 2 | Group IV, manganese test; Problem qual-2-3 | Claimed PbO2 lies above MnO4-/Mn2+ (+1.51 V). The book's own value (Vol IV ch03) is E(PbO2/Pb2+) = +1.46 V, below it. | Text and solution now say bismuthate lies above; PbO2 lies just below and works because of non-standard conditions (excess solid, hot conc. acid, trace Mn, intense colour); dichromate (+1.33) far too weak. Linked to Example ex:pno-bismuthate. | fixed |
| 3 | Table "Tests for the functional groups", Lucas row | Row read "1°, 2°, 3° alcohol ... at once, about 5 min, none", that is primary reacting at once: reversed. | "3°, 2°, 1° ... 3° at once, 2° in about 5 min, 1° none at room temperature". | fixed |
| 4 | Ex. "The calorimeter constant" | 2174 - 2006 written as 168 J (exact 167.2 J); 168/9.6 = 17.5, not 17.4. | 167 J, 167/9.6 = 17.4 J/K (downstream values unchanged). | fixed |
| 5 | Ex. "Enthalpy of neutralisation", Check | Without the calorimeter: 836 x 3.35 / 0.0500 = 56.0 kJ/mol, not 55.9. | -56.0. | fixed |
| 6 | Group III, why Al(OH)3 is amphoteric | "Fe(OH)3 ... is not" amphoteric (it is feebly so); radii 50 pm (Pauling) vs 64 pm mixed scales; Fe3+ 64 pm disagrees with Vol IV ch06 (65 pm); "no d-electrons to shield its charge" is not a sound argument. | Fe(OH)3 "only very feebly so (dissolves only in hot concentrated alkali)"; six-coordinate radii 54 vs 65 pm with a note on Pauling's 50 pm; d-electron clause removed. | fixed |
| 7 | Table "The group scheme", group IV "why" | "alkali raises [S2-] a millionfold and more": the chapter's own example gives about 1e14. | "about 10^14-fold". | fixed |
| 8 | Sec. Mohr's salt, primary standard | Overclaimed mechanism ("packs into a tight crystal from which water and oxygen are excluded"). | Stated as observation: FeSO4.7H2O effloresces and surface-oxidises; the double salt much less, reasons not simple. | fixed |
| | **Explanation** | | | |
| 9 | Ex. "Reading a flame test" | List of possible cations for a faint-yellow flame read as exhaustive. | "may be, for example, ...". | fixed |
| 10 | Iodoform paragraph | "the first four iodine molecules do two jobs" (there are only four). | "the four iodine molecules". | fixed |
| 11 | Sec. group II, "dilute nitric acid (about 50%)" | 50% HNO3 is NCERT's wording but hardly "dilute". | Now reads "nitric acid diluted 1:1 with water (about 50%, NCERT's ``dilute nitric acid'')" | fixed |
| | **Notation** | | | |
| 12 | Colour paragraph | "Zn2+ and Hg2+ (d10) and Ag+ (d10)" clumsy. | "Zn2+, Hg2+ and Ag+ (all d10)". | fixed |
| | **Coherence** (cross-chapter data) | | | |
| 13 | NH3 Kb | This chapter and Vol I ch06 use 1.77e-5; Vol IV ch04 (groups 15-16, line ~510) uses 1.8e-5 (same pKb 4.75). | Already resolved: Vol IV ch04 now uses K_b = 1.77e-5 (pK_b 4.75) | fixed (already resolved) |
| 14 | All other data checked against the book | E° (Cl2 1.36, Br2 1.09, I2 0.54, Cr2O7 1.33, MnO4- 1.51, Fe3+/Fe2+ 0.77), H2S Ka1/Ka2, carbonic pKa 6.37/10.33, Ksp (AgX, BaSO4, CaCO3, Fe(OH)3, Mg(OH)2), Kf [Ag(NH3)2]+ 1.6e7, AgX-in-NH3 solubilities (Vol IV ch07), indicator ranges, -57.1 and -55.2 kJ/mol, phenol 10.0, benzoic 4.20: all agree. | none needed | fixed |
| | **Problems** | | | |
| 15 | Problem qual-10-3 solution | "New rate = 0.010 x 0.010 x 0.030": first factor is k but unlabelled. | Written k x 0.010 x 0.030 = (1.0e-2)(0.010)(0.030). | fixed |
| 16 | All 33 archetype problems and 17 practice answers | Recomputed; letters match solutions; levels honest; answers in order and same count. | none needed | fixed |
