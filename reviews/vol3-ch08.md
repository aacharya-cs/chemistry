# Review log: Volume IV, Chapter 8, Isolation of Metals

Written 2026-12-10 from scratch (owner's request: add the inorganic and practical chemistry the book lacked), to the
book's Class-10-ready manner and to CLAUDE.md, with the volume's organising rule: every fact predicted from periodic
properties first, then where the prediction fails and why. Coverage checked against the JEE Advanced 2026 syllabus
(quoted in the chapter's syllabus note) and the JEE Main and NEET (UG) 2026 syllabi.

Contents: 25 worked examples, 12 misconceptions, 7 figures, 9 problem types, 16 practice problems. Every number recomputed and every equation checked for atoms and charge in Python (standard library).
Single-chapter build 0 errors, 0 overfull boxes; stylecheck 0 issues; qualitygate PASS. Every figure rendered and
checked.

Data quoted from standard references rather than the book (spot-checked by the integrator): oxide and sulphide ΔfH and S° (Ellingham lines from 298 K data), [Au(CN)2]⁻ stability, segregation coefficients; notes NCERT's Baeyer equation needs 2 CO2 and gives 1173 K for Hall–Héroult.

| # | where | finding | fix | status |
|---|---|---|---|---|
| 1 | whole chapter | new chapter | written and checked as above | fixed |

## Independent review (2026-12-10)

Every number in the text, worked examples, problem solutions, practice answers and both data tables recomputed in Python
(standard library; script `ell.py` in the reviewer's scratch folder). All Ellingham lines rebuilt from the
table tab:metal-ellingham-data values (with the book's S° for O2 205.1, CO 197.7, CO2 213.7 J K⁻¹ mol⁻¹), including the
bends at the boiling points of Hg (630 K, Δvap H 59.1 kJ), Zn (1180 K) and Mg (1363 K). Every figure coordinate and
every crossing quoted in the caption and text agrees with the table: C→CO crosses FeO at 1018.6 K, ZnO at 1234.9 K,
MgO at 2123.9 K, Al2O3 at 2310.7 K, Cu2O at 351.5 K; the three carbon lines meet at 980.1 K; Ag2O and HgO lines cross
zero at 468 and 741 K; Mg and Al lines cross at 1752 K; CO→CO2 crosses FeO at 630 K and ZnO at 1636 K. Every equation
balanced in atoms and charge. No wrong answer was found in any problem or practice answer.

| # | where | problem | fix | status |
|---|---|---|---|---|
| | **Correctness** | | | |
| 1 | Sec. calcination and roasting, Ex. ex:metal-sulphide-carbon (Check), check-your-understanding item 1, prob:metal-2-2 | Overclaim: "heating does not rescue" the reduction of ZnS by carbon. With Zn(g) and CS2(g) as products ΔrH° = +789.5 kJ, ΔrS° = +438.7 J K⁻¹ per 2 ZnS, so ΔG turns negative near 1800 K: heating does help, only not enough at retort temperatures | Rewritten: entropy gain per mole of zinc smaller (about 220 against 310 J K⁻¹) and enthalpy larger, so ΔG stays positive to about 1800 K, above the 1673 K retort; the two short answers softened to match | fixed |
| 2 | Ex. ex:metal-predict-occurrence (Check) | Said Sn⁴⁺ has "no d-shell polarisation to rescue it"; but Sn⁴⁺ is [Kr]4d¹⁰ (as the chapter itself says in Sec. metal-magnetic): self-contradiction | Explained instead by the +4 charge on a small ion making it hard, and the oxidising crust keeping tin in that state; Sn²⁺ would prefer sulphide (minor tin sulphide minerals exist) | fixed |
| 3 | Sec. metal-occurrence, first bold paragraph | Fe³⁺ listed among "cations with a noble-gas configuration"; it is d⁵ | Fe³⁺ named as a d⁵ ion that behaves the same way because it is small and highly charged | fixed |
| 4 | Ex. ex:metal-ag2o-hgo (Check) | "Silver oxide does turn black": Ag2O is already dark brown-black; on heating it gives silver. Also "the only two lines that cross zero in the range of a furnace" ignored that the Cu2O and ZnO lines cross zero near 2200–2400 K on the drawn diagram | "a dark brown solid, gives off oxygen and leaves silver when heated a little above 470 K"; "the only two lines that cross zero below about 2000 K (copper and zinc reach zero only near the right-hand edge)" | fixed |
| 5 | Sec. metal-ellingham-reading, Iron bullet | "The CO→CO2 line lies close to the FeO line everywhere": imprecise; the lines cross at 630 K and the CO line lies 6–30 kJ above FeO from 800 to 1500 K (and 48 kJ at 2000 K) | "crosses the FeO line near 630 K and lies at most about 30 kJ above it through the furnace range" | fixed |
| 6 | Ex. ex:metal-mg-al | Al line at 300 K given as −1055 kJ; −1117.1 + 300(0.2089) = −1054.4 | −1054 (figure coordinate also corrected to −1054.4) | fixed |
| 7 | Sec. metal-hall-heroult, Fluorspar bullet | "Fluorspar lowers ... the density of the melt": doubtful (CaF2 slightly raises bath density; AlF3 is the additive that lowers it) | Bullet now says only that it lowers the melting point, and adds the real density requirement (melt about 2.1 against liquid Al about 2.3 g cm⁻³) | fixed |
| 8 | Sec. metal-part-refining, opening | "a trace of arsenic halves its conductivity": unsupported quantitative claim | "even small traces of impurities such as arsenic or iron lower its electrical conductivity markedly" | fixed |
| 9 | Sec. metal-leaching, Baeyer process | Text implied dissolved silica is harmless (stays in solution) yet low-silica bauxite is preferred, with no reason | Added: much of the silicate reprecipitates as insoluble sodium aluminium silicate in the red mud, taking alumina and soda with it, which is the real cost; exam answers follow NCERT (silicate stays in solution), so prob:metal-1-3 (B) stands | fixed |
| 10 | Sec. metal-zinc, retort temperature | NCERT (2021–22) prints the ZnO + C reduction with "coke, 673 K" (as I recall the textbook); 673 K is below both the 1235 K crossing and the boiling point of zinc, so it cannot be right; the chapter uses 1673 K throughout | Added after the zinc equation: "Some printings of the NCERT book show 673 K over this arrow; that is a misprint for 1673 K", with the reason | fixed |
| | **Explanation** | | | |
| 11 | whole chapter | Checked against rubric: every concept motivated, defined, pictured, derived or stated, worked, with misconception and limits; the Ellingham limits subsection, the coupled-reaction derivation and the ΔG = −nFE link are sound | none needed beyond the corrections above | fixed |
| | **Figures** | | | |
| 12 | Fig. metal-ellingham | The white label backing of "2CO + O2 → 2CO2 (dashed)" covered the FeO and C→CO lines exactly at their 1020 K crossing, hiding the crossing dot the caption refers to; the "2C + O2 → 2CO" label backing cut a gap in the zinc line near 1300 K | Crossing dots now drawn after the labels; dashed-line label moved left (625 K) clear of the crossing; C→CO label moved below its line at 1650 K, clear of the zinc line; re-rendered and checked at 300 dpi | fixed |
| 13 | Fig. metal-ellingham | Bends at b.p. Zn and b.p. Mg were marked but the Hg bend (630 K) was not; the caption's zero crossings of Ag2O and HgO (468, 741 K) were unmarked | Added "b.p. Hg" tick and small dots at the two zero crossings | fixed |
| 14 | Figs. metal-steps, metal-froth, metal-blast-furnace, metal-hall-heroult, metal-electrorefining, metal-zone-refining | Rendered at 150 dpi and checked against captions and text: zones, temperatures and equations of the blast furnace match the text and NCERT; electrode signs, anode mud and ions in solution correct; zone-refining curves and labels consistent; no overlaps or clipping | none needed | fixed |
| | **Notation** | | | |
| 15 | whole chapter | Pressure p, ΔrG° subscripts, ^\circ, units, British spelling, no em dashes: stylecheck 0 issues | none | fixed |
| | **Coherence (cross-chapter data)** | | | |
| 16 | Ex. ex:metal-calcine-mgco3 vs vol4 ch02 (s-block) | MgCO3 decomposition temperature 575 K here (100.6 kJ / 174.9 J K⁻¹) against 577 K in ch02 (101 / 175, rounded data). Same data, rounding only | Already resolved: ch02 now uses 100.6 kJ / 174.9 J/K and gives 575 K, citing this example | fixed (already resolved) |
| 17 | data checked against the book | HCN pKa 9.31 (vol1 ch06), Mg²⁺ 65 pm and O²⁻ 140 pm (vol1 ch03–04), E°(Ni²⁺/Ni) −0.25 V and E°(O2/OH⁻) +0.40 V (vol3 ch02), log β2 ≈ 38 and ≈ 20 for [Au(CN)2]⁻ and [Ag(CN)2]⁻ (vol4 ch07), CaCO3 crossover 1106 K (vol1 ch05), S° of O2, CO, CO2, CaO (vol1 ch05): all agree | none | fixed |
| | **Problems** | | | |
| 18 | all 27 archetype problems and 16 practice answers | Each recomputed (for example prob:metal-3-3 −903.5, 0.3848, −810.0 kJ; prob:metal-5-3 K = 0.46, ratio 2.2; prob:metal-7-3 2.22 and 1.19 V; practice 14: 2.38 × 10⁴ s = 6.6 h): all correct, single answer each, letters match solutions; levels JEE Main before JEE Advanced as the scope note states (topic not in NEET) | none | fixed |
