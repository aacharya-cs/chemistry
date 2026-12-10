# Review log: Volume IV, Chapter 10, Environmental Chemistry

Written 2026-12-10 from scratch (owner's request: add the inorganic and practical chemistry the book lacked), to the
book's Class-10-ready manner and to CLAUDE.md, with the volume's organising rule: every fact predicted from periodic
properties first, then where the prediction fails and why. Coverage checked against the JEE Advanced 2026 syllabus
(quoted in the chapter's syllabus note) and the JEE Main and NEET (UG) 2026 syllabi.

Contents: 24 worked examples, 15 misconceptions, 6 figures, 9 problem types, 17 practice problems. Every number recomputed and every equation checked for atoms and charge in Python (standard library).
Single-chapter build 0 errors, 0 overfull boxes; stylecheck 0 issues; qualitygate PASS. Every figure rendered and
checked.

Data quoted from standard references rather than the book (spot-checked by the integrator): IS 10500 drinking-water limits, greenhouse-gas concentrations and GWPs, BOD rate constant, NO equilibrium constants (from Vol I).

| # | where | finding | fix | status |
|---|---|---|---|---|
| 1 | whole chapter | new chapter | written and checked as above | fixed |

## Independent review (2026-12-10)

Every number in text, examples, tables, problem solutions and practice answers recomputed in Python (script kept in the
reviewer's scratch folder); all 23 displayed equations checked for atoms and charge (all balance). Data cross-checked
against Vol I ch04/ch05/ch06, Vol II ch03/ch06, Vol III ch01, Vol IV ch03/ch04/ch09: N≡N 946, O=O 498, C–Cl 351, C–F 452,
ΔfH°(NO) +90.3, ΔfH°(O3) +142.7, K(NO) 5e-31 / 4.0e-4, Henry constants (CO2 1.67, O2 34.86/46.82 kbar), Ka1(H2CO3)
4.3e-7 (pKa 6.37; Vol II ch03 rounds to 6.4), Ca2+ 99 pm all agree. No cross-chapter disagreements found.

| # | where | problem | fix | status |
|---|---|---|---|---|
| | **Correctness** | | | |
| 1 | derivbox "The pH of clean rain", step 4 | Said the 18% ionisation makes the closed-flask quadratic "safer" and gave pH 5.65 (and 5.75 pre-1800). Wrong physics: rain is open to the air, so the un-ionised CO2 stays at the Henry's-law value and [H+]² = Ka1·c is exact; the quadratic is the wrong model. | Step 3 now derives [H+] = √(Ka1 c) from [H+] = [HCO3−]; step 4 explains why no quadratic is needed (open system), flags 5.65 as the wrong closed-flask answer; pre-1800 value corrected to 5.70. | fixed |
| 2 | tab:envir-drinking-water | IS 10500 column blank for Fe, Mn, Al, Cu, Zn, implying "same as NCERT"; the Indian limits differ (Fe 0.3, Mn 0.1/0.3, Al 0.03/0.2, Cu 0.05/1.5, Zn 5/15). | Values filled in; intro sentence explains the bracketed "no other source" limits. | fixed |
| 3 | Limits of atom economy (E-factor) | "below 0.1 for bulk chemicals": Sheldon's figures are <0.1 for oil refining, 1–5 for bulk chemicals. | Corrected to oil refining <0.1, bulk 1–5, medicines 25–100. | fixed |
| 4 | misconception COD/BOD; summary; practice 12; check-your-understanding | "COD is always at least as large as BOD", "COD ≥ BOD", "why can COD never be less than BOD": overclaimed (pyridine resists dichromate; nitrification adds BOD but not COD). | Softened to "almost always / normally larger", exceptions named; practice 12 question reworded (answer unchanged). | fixed |
| 5 | misconception "ozone layer is nearly pure ozone" | "at its peak, near 25 km, about 10 ppm": the ~10 ppm mixing-ratio maximum is near 30 km (number density peaks at 20–25 km, as the text says later). | Now "where its share of the air is greatest, near 30 km". | fixed |
| 6 | Example ex:envir-wien | 10 µm called "far infrared"; it is the thermal (mid) infrared. | "thermal infrared". | fixed |
| 7 | Example ex:envir-do-henry, check | "the same volume of air holds about 270 mg" of O2; at 293 K it is 276 mg. | 280 mg. | fixed |
| 8 | §ppm, Example ex:envir-ppm-mass, summary, prob:envir-5-1 | "1000/24.8 = 40.4" (1000/24.8 is 40.3; 40.4 comes from the unrounded 24.78). Answers were right. | Molar volume written 24.78 L throughout. | fixed |
| 9 | Example ex:envir-marble | Question said "all its excess acidity" but the solution (and the check's 2.5% remark) uses the total [H+]. | Question now "all its acidity". | fixed |
| 10 | check-your-understanding (HFCs) | "C–F bonds are too strong to be broken" alone is incomplete. | Adds no Br, UV too weak for C–F, and any F atom is locked as HF. | fixed |
| | **Explanation** | | | |
| 11 | §pesticides, persistence | Only "aryl C–Cl bonds" given for DDT's persistence; the CCl3 group and slow change to DDE omitted. | One clause added. | fixed |
| | **Figures** | | | |
| 12 | fig:envir-smog-daily | "hydrocarbons" label crossed by the O3 curve. | Axis raised, label and leader moved above the O3 peak, daylight arrow raised. Re-rendered: clear. | fixed |
| 13 | fig:envir-bod-curve | Dashed t = 10 d guide line ran through the "BOD5 = 200 (68% of L0)" label. | Label set on two lines, ending before the guide. Re-rendered: clear. | fixed |
| 14 | fig:envir-atmosphere-layers | "tropopause" label ran into the ozone-layer shading. | Label footnotesize with tight inner sep; now sits between the line and the band. | fixed |
| 15 | fig:envir-ir-modes, fig:envir-ozone-cycle, fig:envir-biomagnification | Checked: CO2 asymmetric-stretch and bend displacement arrows correct, cycle species and reservoirs right, bar values match Example ex:envir-biomagnification. | none needed | fixed |
| | **Notation** | | | |
| 16 | whole chapter | stylecheck 0; p lower-case, 22.7-L STP not used (1 bar, 298 K stated where used; Dobson unit at 1 atm flagged in text). | none needed | fixed |
| | **Coherence** | | | |
| 17 | whole chapter | Syllabus quote matches the JEE Advanced 2026 text; every heading (atmospheric, water, soil pollution, industrial waste, control strategies, green chemistry) and the old NCERT ch14 content (smog, ozone hole, BOD, IS/NCERT water standards, green chemistry in daily life) covered. | none needed | fixed |
| | **Problems** | | | |
| 18 | all 27 problems, 17 practice answers | Recomputed: every answer and option letter correct, one defensible answer each, levels JEE Main → JEE Advanced in order (no NEET: topic not in NEET 2026, as the scopebox says). | none needed | fixed |
