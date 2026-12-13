# Second careful pass (2026-12-11 to 2026-12-13)

Fourteen reviewers, two or three chapters each (about 7,000 lines), asked to read every line, recompute every number
in Python, check every equation for atom and charge balance, check every change made since commit ec5c60d, and read
the figure source behind every caption that names values. Twelve finished; the reviewers of Vol III ch02-04 and
ch08-10 stopped early at the account's usage limit, after a few edits that were then checked by hand (all correct;
those six chapters had the full first pass). No final answer in the book was found wrong.

## Fixed (selected; about 75 fixes in all)

| where | problem | fix |
|---|---|---|
| Vol II ch07 | Ether cleavage by HI: reasoning about iodide as leaving group was backwards; propene hydration "creates a charge" (H3O+ is already charged); phenol "attacks unpolarised Br2" | Corrected |
| Vol II ch10 | HNO2 + 1° aliphatic amine and azo-coupling equations balanced neither atoms nor charge; N-inversion rate quoted for substituted amines was ammonia's; 9.30 g (9.31); Me3N b.p. 276 K | Corrected |
| Vol II ch10 figure | N-bromoamide anion drawn with one lone pair on N (two needed) | Second lone pair added; rendered and checked |
| Vol II ch02 | Racemic lactic acid explained by "no chiral influence" (microbes are chiral; different microbes give opposite forms); Summary said one stereocentre always gives chirality (meso exception belongs to two or more) | Corrected |
| Vol II ch09 | Oxidation-level check said the Br carbon "stays at level 1" (it ends at level 0) | Corrected |
| Vol II ch11 | Pentaethanoate given an open-chain formula with a free CHO, contradicting the next subsection | Clarified |
| Vol I ch03 | "Biggest proportional jump" in radius claimed for group 1 (false: Na to K is larger than Li to Na); Na+ "two more protons" than Ne+ (one) | Corrected |
| Vol I ch04 | A broken sentence left by the first pass; "seventh arrangement"; lone pairs called point-like; AsH3 92 vs 91.8° in Vol III | Corrected |
| Vol I ch07 | log K 15.6 / K 3.6e15 (15.57 / 3.7e15); a broken definition sentence | Corrected |
| Vol I ch08 | The first pass's N_A sweep turned the molecule count of gas A into the Avogadro constant in the Dalton derivation | Restored |
| Vol III ch05, ch07 | Chiral-complex check claimed two chelate rings or no symmetry (all-cis MA2B2C2 is a counterexample); table citations claiming entries the tables lack (IF7, sp3d3) | Corrected |
| Vol III ch02, ch03, ch08, ch10 | Solvay CO2 balance; carbon does not combine directly with Cl2/Br2/I2 (NCERT); 318 kg per tonne is nearer a third; N2 946 is the strongest in that table, C≡O stronger still; stale Si-Si sentence | Corrected |
| Many chapters | Rounding slips (12.27^2, 1717, 77.11, 2.164, Boltzmann factors, 3600-fold), undefined symbols (N_A, k^n, DoU), misplaced index entries, "next section" errors, an uncited table, Summary lines out of step with the revision sheets | Corrected |
| Vol I ch03 | An attribution of +702 kJ/mol to "the NCERT Class 12 book" that no reviewer could confirm | Now "other sources quote values as low as +702" |
| Vol II ch08 figure | Bar label 2×10^3 against 2.3×10^3 in the text | Relabelled |

## Owner (judgement calls, unchanged)

Formal-charge notation, °C vs K in Vol II and halide nucleophilicity wording (pending from the first pass); p-dichlorobenzene
m.p. 326 K measured vs NCERT 323 K; kinetic isotope effect "five to ten" (typical 6-7); ten essential amino acids (NCERT)
vs nine (modern); hybrid labels italic in some Vol I ch04 figures; water f.p. 273.0 K (NCERT table) vs 273.15 K.
"Volume~II ... (\chref{...})" in the same sentence repeats the volume name in about 30 places; grammatical, left.
