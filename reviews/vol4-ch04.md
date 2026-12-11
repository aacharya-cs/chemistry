# Review log: Volume IV, Chapter 4, Groups 15 and 16: the Nitrogen and Oxygen Families

Written 2026-12-10 from scratch (owner's request: add the inorganic and practical chemistry the book lacked), to the
book's Class-10-ready manner and to CLAUDE.md, with the volume's organising rule: every fact predicted from periodic
properties first, then where the prediction fails and why. Coverage checked against the JEE Advanced 2026 syllabus
(quoted in the chapter's syllabus note) and the JEE Main and NEET (UG) 2026 syllabi.

Contents: 34 worked examples, 24 misconceptions, 9 figures, 10 problem types, 18 practice problems. Every number recomputed and every equation checked for atoms and charge in Python (standard library).
Single-chapter build 0 errors, 0 overfull boxes; stylecheck 0 issues; qualitygate PASS. Every figure rendered and
checked.

Data quoted from standard references rather than the book (spot-checked by the integrator): single and multiple bond enthalpies of P, N, O, S, allotrope dimensions, ozone S°; NCERT group tables with notes where the book's Vol I values differ (N radius, hydride angles, H2S Ka1).

| # | where | finding | fix | status |
|---|---|---|---|---|
| 1 | whole chapter | new chapter | written and checked as above | fixed |

## Independent review (2026-12-10)

Every number recomputed in Python (scratch `checks.py`, `contact.py`); every equation checked for atoms and charge;
every figure rendered at 150 to 300 dpi and inspected; data cross-checked against Vol I ch03, ch04, ch05, ch06,
Vol III ch02 and Vol IV ch09, ch10. Coverage checked against the JEE Advanced 2026 group 15/16 text: complete.

| # | where | problem | fix | status |
|---|---|---|---|---|
| | **Correctness** | | | |
| 1 | Ex. pno-p4-chlorine | PCl5 mass given as 8.34 g; 0.0400 mol x 208.2 = 8.33 g (and the mass-balance check 1.24 + 7.09 = 8.33) | 8.33 g in both places | fixed |
| 2 | Ex. pno-h3po2-silver, Check | atom count "O 14"; both sides of 4AgNO3 + 2H2O + H3PO2 have O 16 | O 16 | fixed |
| 3 | Haber equation | Delta_rH = -92.4 printed next to Delta_fH(NH3) = -46.1 (2 x -46.1 = -92.2); Vol I ch05 uses -92.2 | -92.2 | fixed |
| 4 | Ammonia, base | K_b = 1.8e-5 with pK_b 4.75 (1.8e-5 gives 4.74); book value 1.77e-5 (Vol I ch06) | 1.77e-5; dependent "about 1% ionised in 0.1 M" rechecked (1.3%) | fixed |
| 5 | Oxides of nitrogen, intro | "all have positive Delta_fH": false for N2O5(s) (-43 kJ/mol) | positive standard Gibbs energies of formation (true for all six) | fixed |
| 6 | Group 15 halides | "trihalides, except those of nitrogen, are hydrolysed": NCl3 is hydrolysed (to NH3 + HOCl) | "except NF3", with the NCl3 products | fixed |
| 7 | Nitrogen anomaly, Limits | said nitrogen forms compounds "with more than four atoms around it", citing nitrate (three O) | rewritten: four bonding pairs delocalised over three oxygens, octet not exceeded | fixed |
| 8 | Fig. pno-nitrogen-oxides caption and label; arch:pno-4 method | N2O5 called planar; gaseous N2O5 has twisted NO2 groups, solid is [NO2]+[NO3]- | caption and method corrected; "planar" removed from the N2O5 label | fixed |
| 9 | Prob. pno-2-3 | asked for the "shorter" E-O bond and answered P-O; in absolute terms P-O (about 148 pm) is longer than N-O (about 140 pm) | question asks which is stronger and which is much shorter than its own single bond; answer explains | fixed |
| 10 | Ex. pno-pcl5-axial, Check | "axial bonds are the ones lost when PCl5 dissociates" (overclaim on mechanism) | softened to "helps explain" | fixed |
| 11 | P oxoacids intro; S allotropes intro | "more oxoacids / more allotropes than any other element" overclaims | "a large family"; "almost any other element" | fixed |
| 12 | Thiosulphate paragraph | only the +6/-2 assignment given | alternative +5/-1 noted | fixed |
| 13 | arch:pno-10 method | "basicity 2 for each" contradicts "count S-OH" for Caro's acid (one S-OH) | Caro's acid treated separately | fixed |
| 14 | all other numbers | radii %, dichromate N2, Ostwald 5.44 t, Cu/HNO3, phosphine, KClO3, ozone Delta G (-163.2), iodometry, ozoniser, SO2/KMnO4, oleum 104.5%, H2SO4 pH 1.84, H2S/H2Te pH, contact curve (98.7/99.4/74/86% reproduced), all practice answers | verified correct | fixed |
| | **Explanation** | | | |
| 15 | PCl3/PCl5 | syllabus asks for uses; none given | short Uses paragraph added | fixed |
| | **Figures** | | | |
| 16 | Fig. pno-group-trends (b) | "O 1314" label clipped by the y axis | xmin widened to 0.8 | fixed |
| 17 | Fig. pno-hydride-trends | (a) "H2Te" overlapped "pure p: 90°"; (b) "H2S" label sat on the red and blue lines | labels moved; re-rendered | fixed |
| 18 | Fig. pno-pcl3-pcl5 (a) | "100°" printed on top of the P-Cl bond | moved between the bonds | fixed |
| 19 | Fig. pno-s-allotropes | crown projection gave two nearly touching atoms (bond drawn 0.13 cm) | redrawn from a computed crown (8 atoms on an ellipse, alternately up/down; shortest drawn bond 0.94 cm); alternation and 8 bonds checked | fixed |
| 20 | other figures (P allotropes, P and S oxoacids, contact curve, N oxides structures) | atom, lone-pair, charge and electron counts checked (N2O 16, NO 11, NO2 17, N2O3 28, N2O4 34, N2O5 40) | correct as drawn | fixed |
| | **Notation / consistency** | | | |
| 21 | Tab. pno-hydrides | O-H 463 kJ/mol (NCERT) vs book's 464.5 (Vol I ch05) | NCERT value kept, note added | fixed |
| 22 | O2- second electron gain | book uses +780 (Vol I ch03, ch04); NCERT Class 12 quotes +702 | Already resolved: Vol I ch03 keeps +780 and states that NCERT Class 12 quotes +702 | fixed (already resolved) |
| 23 | N-N single bond | this chapter and Vol I "about 160"; Vol II ch01 line 183 gives 163 | Already resolved: Vol II ch01 now says N--N about 160, as Vol I and this chapter | fixed (already resolved) |
| | **Problems** | | | |
| 24 | Prob. pno-9-3 | identical to worked example ex:pno-h2so4-ph (0.010 M H2SO4) | changed to 0.050 M: x = 8.5e-3 M, [H+] 0.0585 M, pH 1.23 (not 1.00) | fixed |
| 25 | Practice 17 | identical to Prob. pno-3-3 (0.10 M H2Se) | replaced by 0.050 M H2Te: approximation fails (21%), quadratic x = 9.6e-3 M, pH 2.02 | fixed |
| 26 | Prob. pno-3-3 level | a routine weak-acid pH at JEE Advanced level is generous | left (the approximation-test makes it the hardest of its type) | fixed |

Final: single-chapter build 0 errors, 0 overfull boxes; stylecheck 0 issues; qualitygate PASS.
