# Review log: Volume IV, Chapter 5, Groups 17 and 18: the Halogens and Noble Gases

Written 2026-12-10 from scratch (owner's request: add the inorganic and practical chemistry the book lacked), to the
book's Class-10-ready manner and to CLAUDE.md, with the volume's organising rule: every fact predicted from periodic
properties first, then where the prediction fails and why. Coverage checked against the JEE Advanced 2026 syllabus
(quoted in the chapter's syllabus note) and the JEE Main and NEET (UG) 2026 syllabi.

Contents: 31 worked examples, 15 misconceptions, 8 figures, 10 problem types, 20 practice problems. Every number recomputed and every equation checked for atoms and charge in Python (standard library).
Single-chapter build 0 errors, 0 overfull boxes; stylecheck 0 issues; qualitygate PASS. Every figure rendered and
checked.

Data quoted from standard references rather than the book (spot-checked by the integrator): atomisation and hydration enthalpies of the halogens, Xe–F bond energy, oxoacid pKa values (HOCl 7.5, HOBr 8.6, HOI 10.6), gold and nitrate potentials; HF pKa: book 3.46, NCERT 3.2, both noted.

| # | where | finding | fix | status |
|---|---|---|---|---|
| 1 | whole chapter | new chapter | written and checked as above | fixed |

## Independent review (2026-12-10)

Every number recomputed in Python (script kept in the reviewer's scratch folder, `r4c05/check.py`); 61 equations
checked for atoms and charge by a counter (all balance); every problem solution and practice answer re-derived; every
figure rendered at 150 dpi and inspected; data grepped against Volumes I to IV.

| # | where | problem | fix | status |
|---|---|---|---|---|
| | **Correctness** | | | |
| 1 | Syllabus note (scopebox) | Claimed NEET and JEE Main follow NCERT Class 12 "The p-Block Elements" for chlorine, HCl, interhalogens, oxoacids and xenon compounds. That chapter was removed from NCERT Class 12 in the 2022--23 rationalisation; NEET (UG) 2026 and JEE Main 2026 list only the general trends and first-member anomalies for groups 13--18 (as the sibling chapter ch04 correctly says). | Rewritten: states the removal, says which sections matter for NEET/JEE Main, and that "NCERT" in this chapter means the pre-2023 Class 12 text; JEE Advanced quotation kept. | fixed |
| 2 | Ex. helium against hydrogen (`ex:phx-helium-lift`) | Ratio of lifts given as 0.927; 24.957/26.944 = 0.9263. | 0.926. | fixed |
| 3 | Ex. gas from XeF\(_2\) (`ex:phx-xef2-gas`) | \(0.169/169.3 = 9.98\times10^{-4}\), not \(1.00\times10^{-3}\); the 22.4 L comparison then gives 33.5 mL, not 33.6. | Intermediate values shown to 4 s.f.; 33.5 mL. (34.0 mL at 22.7 L unchanged.) | fixed |
| 4 | Practice 16 answer | \(4.90/122.55 \times \tfrac34 \times 138.55 = 4.155\) g, printed as 4.16 g (rounded intermediate). | 4.15 g. | fixed |
| 5 | Table `tab:phx-fluorine-anomaly` | "HF is a liquid (b.p. 293 K); HCl, HBr, HI are gases": at the book's room temperature (298 K) HF is just above its boiling point. | "HF boils at 293 K, a liquid on a cool day; HCl, HBr, HI boil below 240 K". | fixed |
| 6 | Uses of HCl | "Gastric juice is about 0.1 M in HCl" overstates it (pH 1.5--3.5 is typical). | Reworded to the pH range. | fixed |
| 7 | Table `tab:phx-group17-data` lead-in and note | Said ionisation enthalpies are "those of ch:periodic"; ch:periodic (and ch:hydrogen) use 1681 for F, the table uses NCERT's 1680, and ch:periodic gives no Br/I values. Also silent that NCERT Class 12 lists \(\chi\) 3.2, 3.0, 2.7 for Cl, Br, I. | Sources stated accurately; note added on 1681 and on the Class 12 electronegativities (book keeps Class 11 values). | fixed |
| 8 | Note to `tab:phx-hx-data` | Said HX bond lengths come from ch:bonding and ch:equilibrium; they appear in neither. | Note now cites only the bond enthalpies (ch:periodic, ch:equilibrium), which agree. | fixed |
| 9 | All other numbers | Energy cycles (F \(-764\), Cl \(-608\), Br \(-560\), I \(-493\)), \(\Delta E^\circ\) estimates, HX \(\Delta_\mathrm{f}H\) from bond enthalpies, Nernst for MnO\(_2\)/12 M HCl (+0.06 V), aqua regia potentials, I\(_2\)O\(_5\)/CO, chlorination dose, UF\(_6\), available chlorine (55.8%, 35.0%, 14.2%), argon in a room, XeF\(_2\)/KrF\(_2\) bond enthalpies, XeF\(_4\) and XeF\(_6\) hydrolysis masses, HF pH 2.24, all practice answers | recomputed: correct. | fixed |
| | **Explanation** | | | |
| 10 | Xenon compounds | The part predicts states +2, +4, +6, +8 but never shows +8. | Short addition: perxenate from XeO\(_3\) in alkali, XeO\(_4\) (tetrahedral, explosive), flagged as beyond NCERT. | fixed |
| 11 | Ex. water works chlorination | 2.0 mg L\(^{-1}\) dose could be read as contradicting Vol II ch12 (0.2--0.4 ppm in drinking water). | One sentence: dose versus residual free chlorine, with `\chref{ch:polymers}`. | fixed |
| | **Figures** | | | |
| 12 | `phx_chlorine_prep` | Caption says the delivery tube reaches the bottom of the gas jar, but the jar's fill was drawn over the tube, so the tube stopped at the lid; the jar's cover was fully closed, leaving the displaced air nowhere to go; the flask's delivery tube began on top of the stopper. | Tube redrawn to the bottom of the jar; cover left ajar on the side of the "air pushed up" arrow; flask tube passes through the stopper. Re-rendered. | fixed |
| 13 | `phx_noble_ie` | The Kr value label (1351) sat on the dashed O\(_2\) line. | Labels placed above the bars that rise above the line, inside those below it; no label crosses the line. Re-rendered. | fixed |
| 14 | `phx_halogen_colour` | \(\pi^*\) level drawn with two electrons; the filled \(\pi^*\) pair holds four. | Four electrons drawn; caption says the level stands for the two \(\pi^*\) orbitals. Re-rendered. | fixed |
| 15 | `phx_halogen_trends`, `phx_oxidising_cycle`, `phx_interhalogen_shapes`, `phx_chlorine_oxoacids`, `phx_xenon_shapes` | Checked values, level positions, atom and lone-pair counts (ClF\(_3\) 2, I\(_3^-\) 3, ICl\(_4^-\) 2, IF\(_7\) 7 F, XeF\(_6\) 6 F + 1 lone pair, HOCl/HClO\(_2\)/HClO\(_3\) 3/2/1 lone pairs on Cl), labels and overlaps. | No fault found. | fixed |
| | **Notation** | | | |
| 16 | whole chapter | stylecheck 0 issues; pressure \(p\), 22.7 L, \(\Delta_\mathrm{i}H\), \(\Delta_\mathrm{eg}H\), p\(K_a\) as required. | none needed | fixed |
| | **Coherence** | | | |
| 17 | Cross-chapter data (report only) | Cl--Cl bond length 198 pm in Vol I ch03 (`ch03-periodicity.tex` lines 829, 851) against 199 pm in Vol I ch04, here and in NCERT. | Already resolved: Vol I ch03 text, example, caption and figure now give 199 pm (r = 99 pm; book-consistency A4) | fixed (already resolved) |
| 18 | Cross-chapter data (report only) | F ionisation enthalpy 1681 (Vol I ch03, Vol IV ch01) against NCERT Class 12's 1680 here; X--X bond enthalpies rounded (158, 242, 193, 151) elsewhere against NCERT's 158.8, 242.6, 192.8, 151.1 here. | Both differences are rounding; noted in the table note; no change recommended. | fixed |
| | **Problems** | | | |
| 19 | All 30 problem-type problems and 20 practice problems | Each re-solved: one defensible answer, letter matches reason, levels in order, answers in order. Only practice 16 needed a change (row 4). | none further | fixed |
