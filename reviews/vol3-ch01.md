# Review log: Volume III, Chapter 1, Solutions

Written 2026-12-10 from scratch (owner's request: add the Class 12 physical chemistry the book lacked), to the
book's Class-10-ready manner (why-first openings, `\inwords` glosses, small-step derivations, Maths toolkits,
plan/table/check worked examples, misconceptions, limits, a check-your-understanding box per section) and to
CLAUDE.md. Coverage checked against the NCERT Class 12 textbook and the JEE Main, NEET (UG) and JEE Advanced
2026 syllabi (Part B chapters: JEE Advanced 2026 syllabus only, quoted in the chapter's syllabus note).

Contents: 25 worked examples, 16 misconceptions, 9 figures, 9 problem types, 18 practice problems. Every number recomputed in Python (standard library). Single-chapter build 0 errors, 0 overfull
boxes; stylecheck 0 issues; qualitygate PASS. Every figure rendered and checked.

Data quoted from standard references rather than derived (spot-checked by the integrator): NCERT K_b/K_f, Henry's-law and van 't Hoff i tables; divers' gas mix; azeotrope data (ethanol–water matches Vol II); benzene and toluene vapour pressures.

| # | where | finding | fix | status |
|---|---|---|---|---|
| 1 | whole chapter | new chapter | written and checked as above | fixed |

## Independent review (2026-12-10)

Every number in the text, worked examples, tables, problem solutions and practice answers recomputed in Python
(script kept in the reviewer's scratch folder): all 25 examples, 27 problem-type problems and 18 practice answers are
correct to the figures quoted; every option letter matches its solution; practice answers match their questions in
order. NCERT tables (Henry's constants, K_b/K_f, van 't Hoff i) checked against NCERT. Cross-references to Vol I/II
labels all resolve. Data agree with the rest of the book (water vapour pressure 23.8 mmHg, Vol I ch08; Δ_sol H(NaCl)
+4 kJ/mol, Vol I ch05; 50 + 50 mL ethanol-water → 97 mL, Vol I ch01; azeotrope 95.6 %, Vol II ch04; 68 % HNO3, Vol IV
ch04; K_H values and 10.7 mg/L O2, Vol IV ch10). All nine figures rendered at 150 dpi and inspected.

| # | where | problem | fix | status |
|---|---|---|---|---|
| | **Correctness** | | | |
| 1 | Limits of Henry's law (first bullet) | Said ammonia dissolves beyond Henry's law because "most of the dissolved gas becomes NH4+ and OH-": false, aqueous ammonia is under 1 % ionised; its high solubility comes from hydrogen bonding | Rewritten: HCl ionises almost completely; NH3 binds by strong hydrogen bonds, less than 1 % becomes NH4+ | fixed |
| 2 | Henry's constants, "Two patterns" paragraph | Attributed the high solubility of CO2 to its reaction to carbonic acid; only a small fraction (~0.2 %) is hydrated, and the text itself later says so | Now: larger, more polarisable molecule with polar C=O bonds; only a small part reacts | fixed |
| 3 | Ex. soln-oxygen-warm, Check | "Dissolving a gas is exothermic (the gas molecules lose their freedom ...)": loss of freedom is an entropy effect, not the source of the exothermicity | Reason now: attraction by the solvent with no gas-gas attractions to break | fixed |
| 4 | Effect of temperature, first bullet | "Most salts behave like this: ... sugar" lists sugar as a salt | Reworded "and so does sugar" | fixed |
| 5 | Ex. soln-bp-glucose, Check | "A teaspoon of salt in a litre raises the bp by under 0.1 K": true only for about 5 g (6 g gives 0.107 K) | Mass stated (about 5 g, 0.089 K) | fixed |
| 6 | Negative deviation, chloroform-acetone | "chloroform has no lone pair": Cl atoms have lone pairs | "no oxygen or nitrogen lone pair" | fixed |
| | **Explanation** | | | |
| 7 | whole chapter | Motivation, definitions, derivations (Raoult, vapour composition, K_b, K_f, van 't Hoff osmotic), worked examples, misconceptions and limits present for every concept; nothing to add | none | fixed |
| | **Figures** | | | |
| 8 | Fig. soln-deviations | Margules parameter ±0.9 exceeds ln(p°A/p°B) = 0.51, so both panels already showed an extremum (an azeotrope), contradicting the text that only a *larger* deviation gives a maximum/minimum; p_A label sat on the dashed-line crossing, p_total touched a dashed line in (b) | Recalculated with ±0.45 (monotonic totals); labels moved clear; caption adds that the deviations drawn are moderate and a larger one gives an azeotrope | fixed |
| 9 | Fig. soln-bp-elevation | Δp arrow drawn at 372.6 K, not at T_b°, so its ends missed the curves; label crowded "1 atm" | Arrow at T_b° spanning the two curves exactly; label raised | fixed |
| 10 | Fig. soln-fp-depression | Solid curve ran below the x axis at the left (data from 1.27 with ymin 1.5) | Curve starts at the axis (266.05 K) | fixed |
| 11 | Fig. soln-henry-picture | Two gas molecules in the right panel touched the arrowheads | Moved clear (count unchanged: 6 gas, 6 dissolved) | fixed |
| 12 | Figs solubility-temperature, raoult-surface, ideal-vp, azeotropes, osmosis | Checked: handbook solubilities; 8 of 32 sites grey with 3 of 4 arrows; vapour curve right of liquid line; vapour curves above liquid curves in both azeotrope panels; osmosis panels match caption | none needed | fixed |
| | **Notation** | | | |
| 13 | Ex. soln-kb-from-enthalpy; Fig. bp-elevation header | Δ_vap H(water) 40.66 kJ/mol where Vol I ch04, ch05, ch08 use 40.7 | 40.7 used (K_b still 0.513) | fixed |
| | **Coherence** | | | |
| 14 | cross-chapter data | No disagreements found with other chapters | none | fixed |
| | **Problems** | | | |
| 15 | arch:soln-3, arch:soln-9 | Problems 3-2 (JEE Main) and 9-3 (JEE Advanced) are one-step continuations, easy for their labels | Already resolved: 9-3 now has a hard part (b), fraction of water frozen out at -0.500 C (62.8%, rechecked); 3-2 has the inverse vapour-composition part (b) | fixed (already resolved) |
