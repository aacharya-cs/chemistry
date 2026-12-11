# Review log: Volume IV, Chapter 6, The d- and f-Block Elements

Written 2026-12-10 from scratch (owner's request: add the inorganic and practical chemistry the book lacked), to the
book's Class-10-ready manner and to CLAUDE.md, with the volume's organising rule: every fact predicted from periodic
properties first, then where the prediction fails and why. Coverage checked against the JEE Advanced 2026 syllabus
(quoted in the chapter's syllabus note) and the JEE Main and NEET (UG) 2026 syllabi.

Contents: 26 worked examples, 15 misconceptions, 9 figures, 10 problem types, 20 practice problems. Every number recomputed and every equation checked for atoms and charge in Python (standard library).
Single-chapter build 0 errors, 0 overfull boxes; stylecheck 0 issues; qualitygate PASS. Every figure rendered and
checked.

Data quoted from standard references rather than the book (spot-checked by the integrator): 3d melting points and hydration enthalpies, chromate–dichromate K ≈ 3e14, Mn couples (+0.95, +2.26 V), Ksp(CuI); NCERT 3d data tables.

| # | where | finding | fix | status |
|---|---|---|---|---|
| 1 | whole chapter | new chapter | written and checked as above | fixed |

## Independent review (2026-12-10)

Every number in text, tables, examples, problem solutions and practice answers recomputed in Python (standard library);
46 equations checked for atoms and charge by a counter (all balance). NCERT 3d data tables (radii, atomisation and
ionisation enthalpies, densities, E° values, magnetic moments, colours, Ln³⁺ radii and configurations) checked against
NCERT; enthalpy cycle (Table tab:dfblk-cycle) reproduced to 0.01 V; chromate–dichromate fractions (fig. data) reproduced.
Cross-book data agree: E° values (+1.51, +1.33, +0.77, +0.16, +1.96 V) with Vol I ch07 and Vol III ch02; Ca²⁺ 99 pm with
Vol III ch04 and Vol IV ch10; Zr/Hf 160/159 pm with Vol I ch03; spin-only values with Vol I ch02 and Vol IV ch07; W m.p.
(about 3700 K here, 3695 K in Vol III ch04). No disagreements found. No problem had a wrong answer or letter.

| # | where | problem | fix | status |
|---|---|---|---|---|
| | **Correctness** | | | |
| 1 | Table tab:dfblk-electrode-potentials, Fe row | "the smallest M³⁺/M²⁺ value after Cr" is false (Ti −0.37 and V −0.26 are smaller than +0.77) | "far below its neighbours Mn and Co" | fixed |
| 2 | same table, Cr row | "Cr²⁺ reduces water" overstated for E° = −0.41 V (the text and Example ex:dfblk-cr2-co3 discuss acid) | "reduces dilute acid to H₂" | fixed |
| 3 | Sec. sec:dfblk-electrode-potentials, opening | hydration enthalpy "often larger than the ionisation enthalpy it repays": Table tab:dfblk-cycle shows it is smaller than ΔiH₁+ΔiH₂ for every metal | "comparable in size to the ionisation enthalpies it repays" | fixed |
| 4 | Sec. sec:dfblk-oxidation-states, item 4 | CrF₆ given as a Cr(VI) compound; its existence is now doubted (earlier reports were CrF₅), though NCERT lists it | kept NCERT mention with a parenthetical note; CrF₅ is the highest well-characterised fluoride (strengthens the O-versus-F argument) | fixed |
| 5 | Sec. sec:dfblk-lanthanoid-properties | "melting points 1000–1200 K (samarium 1623 K)" is NCERT's statement but wrong as data (heavy lanthanoids melt up to 1925 K; Sm melts at 1345 K) | attributed to NCERT, measured values given in a note per the book's NCERT-versus-measured policy | fixed |
| 6 | Example ex:dfblk-dichromate-titration | M(Mohr's salt) 392.17; recomputed 392.14 | corrected (answer 42.5 mL unchanged) | fixed |
| 7 | Example ex:dfblk-chromite | M(FeCr₂O₄) 223.85; recomputed 223.84 | corrected (761 g unchanged) | fixed |
| 8 | Chromate–dichromate limit paragraph | HCrO₄⁻ said to be present "between about pH 2 and pH 6"; its pKa is about 6.5, so it matters up to about pH 7 | "important between about pH 1 and pH 7 (pKa about 6.5)" | fixed |
| 9 | Table tab:dfblk-catalysts, Haber row | "Mo in older plants" ambiguous (Mo was a promoter, not the catalyst) | "formerly Mo as promoter" | fixed |
| | **Explanation** | | | |
| 10 | Enthalpy-cycle bullets, Ni | "the one point where neglecting entropy shows" overclaims (Mn is off by 0.08 V too) and gives no reason | states the 0.09 V error is the largest and explains the more negative hydration entropy of the smallest ion | fixed |
| 11 | Chromate–dichromate K paragraph | ungrammatical double "so", and "ratio of the two ions" is imprecise (the ratio is [Cr₂O₇²⁻]/[CrO₄²⁻]²) | rewritten with the exact expression K[H⁺]² | fixed |
| | **Figures** | | | |
| 12 | fig:dfblk-colour (b) | photon wavy arrow crossed the grey correlation line | photon redrawn from upper left, clear of the guide line; label moved up | fixed |
| 13 | fig:dfblk-oxoanions (c), (d) | wedge apex drawn inside the wider "Mn" label (touching the n) | apex moved outside the label | fixed |
| 14 | fig:dfblk-oxoanions (b) | label "bridge 179 pm" did not say which bonds | "bridging 179 pm" | fixed |
| 15 | fig:dfblk-permanganate-media | electron written italic $e^-$; book uses upright e | $\mathrm{e}^-$ | fixed |
| 16 | all nine figures | rendered at 150 dpi and checked: data points match tables (IE, E°, μ, Ln³⁺ radii, chromate fraction), complementary pairs on the wheel correct, barycentre of the split d levels correct, structures have correct charges and bond counts | none needed beyond 12–15 | fixed |
| | **Notation** | | | |
| 17 | whole chapter | stylecheck 0; no em dashes; p, K, E° notation consistent | none | fixed |
| | **Coherence** | | | |
| 18 | cross-references | all \ref/\chref targets exist book-wide (two are figcaption labels in Vol I) | none | fixed |
| | **Problems** | | | |
| 19 | all 30 problem-type problems, 20 practice answers | each recomputed; letters match reasons; levels honest; answers in order | none | fixed |
| 20 | Practice problems order | problem 16 (chromate pH) is harder than 17–19; grading not strictly monotonic | Already resolved: the chromate-pH problem is now the last practice problem (20), answer moved with it | fixed (already resolved) |
