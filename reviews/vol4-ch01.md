# Review log: Volume IV, Chapter 1, Hydrogen

Written 2026-12-10 from scratch (owner's request: add the inorganic and practical chemistry the book lacked), to the
book's Class-10-ready manner and to CLAUDE.md, with the volume's organising rule: every fact predicted from periodic
properties first, then where the prediction fails and why. Coverage checked against the JEE Advanced 2026 syllabus
(quoted in the chapter's syllabus note) and the JEE Main and NEET (UG) 2026 syllabi.

Contents: 22 worked examples, 15 misconceptions, 6 figures, 10 problem types, 17 practice problems. Every number recomputed and every equation checked for atoms and charge in Python (standard library).
Single-chapter build 0 errors, 0 overfull boxes; stylecheck 0 issues; qualitygate PASS. Every figure rendered and
checked.

Data quoted from standard references rather than the book (spot-checked by the integrator): isotope and water/D2O tables (NCERT), H2O2 dimensions, E°(H2O2) +1.78 and +0.70 V, pKa(H2O2) 11.6, oxide ΔfG values, fuel enthalpies.

| # | where | finding | fix | status |
|---|---|---|---|---|
| 1 | whole chapter | new chapter | written and checked as above | fixed |

## Independent review (2026-12-10)

Every number in text, examples, problem types and practice answers recomputed (scratch script `check.py`); every
equation checked for atom and charge balance (all 60-odd balance); every figure rendered at 150 dpi and inspected.

| # | where | problem | fix | status |
|---|---|---|---|---|
| **Correctness** | | | | |
| 1 | Ex. hgen-palladium, Check | Claimed H in PdH\(_{0.6}\) is packed *more* densely than in liquid H\(_2\), but 0.0678 < 0.070 mol H cm\(^{-3}\) | "almost as densely"; added MgH\(_2\) (0.110 mol H cm\(^{-3}\)) as a hydride that does beat the liquid | fixed |
| 2 | Sec. Storing hydrogen, bullet "Metal hydrides" | Same overclaim ("more densely than in the liquid") for all hydrides | "about as densely as the liquid or, in some, more densely", citing the example | fixed |
| 3 | "The proton that is never free" | "60 to 170 pm for every other cation" false (Be\(^{2+}\), Al\(^{3+}\) are smaller) | "some tens of picometres for even the smallest metal ions, about 170 pm for the largest" | fixed |
| 4 | Hydrides opening | "NaH melts at about 900 K": NaH decomposes (about 911 K) rather than melting | "survives heating to about 900 K before it decomposes" | fixed |
| 5 | Table hgen-hydride-classes | Metallic-hydride partners described as "metals with empty d orbitals" (Pd, Ni, Pt are d\(^{10}\)/d\(^8\)) | "transition and inner-transition metals" | fixed |
| 6 | Physical properties of H\(_2\)O\(_2\) | "More extensively hydrogen bonded than water ... so denser": the density comes mainly from the heavier molecule | Reworded: strongly hydrogen bonded like water, and molecules almost twice as heavy | fixed |
| 7 | Ex. hgen-100-volume; physical properties | "30% solution is exactly the one" (it gives 100.1 volumes); % basis unstated (30% w/w perhydrol would be about 111 volume) | Percentages stated as % w/v; "almost exactly" | fixed |
| 8 | Ex. hgen-h2o2-dipole | "X-ray and microwave measurements give 111.5° in the gas": X-ray is for the crystal | Gas: microwave/IR spectroscopy (111.5°); crystal: diffraction (90.2°) | fixed |
| 9 | Methanol from syngas | "cobalt catalyst" is NCERT's account; industry uses Cu/ZnO | Kept NCERT, added the modern catalyst in parentheses | fixed |
| 10 | Table hgen-isotopes | "tritium ... made only by cosmic rays" contradicts the reactor route given above it | "made naturally only by cosmic rays" | fixed |
| 11 | All worked examples, problems, answers | Recomputed: u_rms, D content, tritium decay, reforming/shift enthalpies, H–X enthalpies, oxide ΔG, CaH\(_2\), hardness (5 cases), D\(_2\)O density, perhydrol, ΔG of decomposition, fuel table, storage %, electrolysis kWh, car range, practice 2–17 | All correct to the stated figures; no wrong answer found | fixed (none needed) |
| **Explanation** | | | | |
| 12 | Covalent hydrides, "Which elements" | Range χ 1.8–4.0 silently excluded Al (1.5), yet the figure coloured Al covalent | Added a sentence: AlH\(_3\) polymeric with bridging H (like BeH\(_2\)), In and Tl hydrides unstable | fixed |
| **Figures** | | | | |
| 13 | Fig. hgen-hydride-map | Al, In, Tl shaded "covalent (molecular)"; their hydrides are polymeric or unstable | Moved to "intermediate" shading; caption updated | fixed |
| 14 | Fig. hgen-water-structure (b) | 276 pm dimension line ran past the centre molecule's right-hand H, so it seemed to measure O···H | Dimension line moved to the other side of the O···O axis, label relocated | fixed |
| 15 | Fig. hgen-fuel-energy (right) | Tick labels "propane / octane" almost touching | Bars respaced (1.25 cm) | fixed |
| 16 | Fig. hgen-h2o2-structure (a) | 94.8° label far from its arc | Moved next to the arc | fixed |
| 17 | Figs. hgen-ie-eg, hgen-water-density | Checked data (IE, EGE; water density 273–293 K) and labels | No change | fixed (none needed) |
| **Notation** | | | | |
| 18 | Ex. hgen-fuel-energy | Octane Δ\(_c\)H° −5470 vs −5471 in Vol II ch05 | Changed to −5471 (results unchanged) | fixed |
| 19 | Table hgen-water-d2o | NCERT D\(_2\)O values (density 1.106, b.p. 374.4 K) differ from measured (1.104; 374.6 K, the value in Vol I ch02) | Note added after table with the measured values, per book policy | fixed |
| **Coherence** | | | | |
| 20 | Book-wide | Haber Δ\(_r\)H° is −92.2 kJ (Vol I ch05, this chapter) but −92.4 kJ in Vol I ch06 and Vol IV ch04 | Already resolved: -92.2 kJ everywhere (Vol I ch05, ch06, Vol IV ch01, ch04); Vol I ch06 notes NCERT quotes -92.4 | fixed (already resolved) |
| 21 | Book-wide | Vol IV ch04 water-row table gives O–H 463 kJ; the rest of the book (Vol I ch04, ch05, Vol II) uses 464.5 | Already resolved: Vol IV ch04 table keeps NCERT 463 with a footnote that Vol I ch05 uses the mean 464.5 (NCERT-first policy); all other chapters use 464.5 | fixed (already resolved) |
| **Problems** | | | | |
| 22 | All 10 problem types, 17 practice problems | Each has one defensible answer; letters match solutions; JEE Main before JEE Advanced; answers in order (17/17) | No change | fixed (none needed) |
