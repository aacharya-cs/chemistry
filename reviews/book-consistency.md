# Review log: book-wide consistency pass (Volumes I and II)

Pass of 2026-12-06, after the 21 chapter reviews. Scope: cross-chapter data, notation, cross-references and
syllabus statements. Every changed number recomputed in Python (standard library). After the edits: every touched
chapter rebuilt (0 errors, no overfull box over 1 pt), `qualitygate.py` PASS for all 21 chapters, `stylecheck.py`
0 issues, `latexmk -pdf main.tex` 0 errors and 0 undefined references.

## Correctness (data shared between chapters)

| # | where | problem | fix | status |
|---|---|---|---|---|
| 1 | Vol II ch03, "A note on two values" | Ethanoic acid Ka given as 1.75e-5, and the text claimed that Vol I ch06 rounds Ka to 1.8e-5 (pKa 4.74). It does not: ch06 uses 1.74e-5 and 4.76 | Now 1.74e-5 (pKa 4.76) "used throughout the book, including ch06"; 1.8e-5 / 4.74 kept only as "some older books" | fixed |
| 2 | Vol II ch09, Section on acidity | "rounded to 1.8e-5 in ch:equilibrium" was false | Now "the value used in ch:equilibrium" | fixed |
| 3 | Vol II ch03 (ex:elec-bicarbonate, fig. caption elec-extra-resonance-structure), ch07 (tab:alc-acidity, phenol-acidity list, ex:alc-bicarbonate, Summary, prob:alc-5-2), ch09 (bicarbonate example) | Picric acid pKa 0.4 in the text, against NCERT 0.71 | NCERT 0.71 in all text; K for the NaHCO3 reaction recomputed: 10^(6.4-0.71) = 4.9e5 (was 1e6). Measured value given in a note: ch07 table note (0.3-0.7, most often 0.4) and ch03 example (about 0.4, K about 1e6, same conclusion) | fixed |
| 4 | Vol I ch05, tab:thermo-bond-enthalpies | C-C 347, C=C 611, C≡C 837, O-H 463 disagreed with ch04's table (348, 614, 839, 464.5) | Aligned to ch04. ex:thermo-bond-ethene: 614+436 = 1050, 348+2(414) = 1176, ΔrH ≈ -126 (was -128; measured -137). prob:thermo-15-2: formed 2(799)+4(464.5) = 3456, ΔH ≈ -804 (was -798; measured -802) | fixed |
| 5 | Vol II ch05, alkanes intro | Mean C-H "about 413" against ch04's 414 | 414, labelled "mean bond enthalpies" | fixed |
| 6 | Vol II ch05, HBr addition estimate | Used C-H 413 | Mean 414: (266+366)-(414+293) = -75 (was -74) | fixed |
| 7 | Vol II ch05 (derivbox on halogenation, 1°/2°/3° hydrogen paragraph, peroxide-effect derivbox), Vol II ch03 ex:elec-radical-bde | 439/423/413/400 are bond-dissociation enthalpies of particular bonds, but the text did not separate them from the mean 414 | Values kept. The text now says they are bond-dissociation enthalpies of particular bonds, not the mean C-H enthalpy of ch04/ch05. The peroxide step names "a C-H on the secondary carbon of propene (BDE about 413)" | fixed |
| 8 | Vol II ch02, keto-enol paragraph | Bond enthalpies cited to ch:thermo, which has no C=O 745; C-O 358 and O-H 463 disagreed with ch04 | Cites ch04's table; C-O 360, O-H 464.5; enol total 1438.5 (was 1435); difference 68.5, still "about 70"; C=O 745 labelled as the aldehyde/ketone value | fixed |
| 9 | Vol I ch04, tab:bond-lengths-enthalpies | C=O 799 was listed as a mean, but 799 is the value in CO2 (ch05 says so); the 121 pm length is a carbonyl length | Table note: the enthalpy is the CO2 value (about 745 in aldehydes and ketones); the length is a typical carbonyl (116 pm in CO2) | fixed |
| 10 | Vol I ch05, ex:thermo-limestone | The 1106 K estimate was given with no measured value | Added: measured about 1170 K; the estimate uses ΔH and ΔS at 298 K as if they did not change with temperature | fixed |
| 11 | Vol I ch06, heterogeneous-equilibria paragraph | "reaches 1 bar at roughly 1100 K, the crossover temperature estimated in ch:thermo" mixed up the measured and estimated values | Now "about 1170 K, close to the about 1106 K estimated in ch:thermo (Example ref) from data at 298 K" | fixed |
| 12 | Vol I ch04, ex:bond-lattice-estimate and Fajans example | Ionic radii Na+ 102, Mg2+ 72, Al3+ 54 pm (Shannon) were cited to ch03, which uses Pauling/NCERT values (95, 65, 50) | Pauling values used. Ratio is now 4×276/205 = 5.4 (was 5.3), against 4.8 measured, so "within about 12 per cent" (was 10) | fixed |
| 13 | Vol II ch03 tab:elec-amine-basicity vs ch10 tab:amine-alkyl-data | Checked: all shared pKb values agree (NH3 4.75, CH3NH2 3.38, (CH3)2NH 3.27, (CH3)3N 4.22, C2H5NH2 3.29, (C2H5)2NH 3.00, (C2H5)3N 3.25, aniline 9.38, benzylamine 4.70) | ch03 now points forward to the ch10 table and fig:amine-basicity-gas-water | fixed |
| 14 | Vol II ch11, glucose rotations | The text uses the measured set (α +112, β +18.7, equilibrium +52.7) and notes NCERT's +52.5. This departs from the NCERT-first policy | Left as is. The mutarotation calculation needs a consistent measured triple, and the note shows that NCERT's value gives the same answer (-20°). Fructose -92.4 and sucrose +66.5 agree with ch02 | owner (recommend keep) |
| 15 | Born-Haber and related values (Vol I ch03, ch04, ch05) | Checked: Na +496, Cl -349, lattice +788 (separation, NCERT sign) and -788 for the forming step, NaCl ΔfH -411; all consistent | none needed | fixed |
| 16 | C-Cl 178/169 pm (Vol II ch03, ch06), electronegativities (one-decimal Pauling, all chapters), phenol and carboxylic-acid pKa values (ch03/ch07/ch09) | Checked: consistent. The chlorobenzene measured value (174 pm) is in ch06's note | none needed | fixed |

## Coherence (laboratory tests and cross-references)

| # | where | problem | fix | status |
|---|---|---|---|---|
| 17 | Vol II ch07, sec:alc-reactions-three-kinds (a) | Ceric ammonium nitrate test explained only in ch13 | Item added: reagent, yellow → red, Ce(IV)-alkoxide ligand exchange, phenols give a brown/green precipitate | fixed |
| 18 | Vol II ch08, oxidation tests | Schiff's test given in one line | Added: the reagent (fuchsin decolourised by SO2), magenta restored by aldehydes and the reason, ketones and glucose negative | fixed |
| 19 | Vol II ch08, sec:carbonyl-acidity-hydrogens; ch04 Lassaigne | Nitroprusside for methyl ketones explained only in ch13 | ch08: enolate + nitroprusside → red. ch04: nitroprusside formula, sulphide adds to the NO ligand, forward link to ch08 | fixed |
| 20 | Vol II ch11, end of sec:bio-polysaccharides | Molisch's test explained only in ch13 | Paragraph added: procedure, violet ring, hydrolysis → dehydration to furfural/HMF → condensation with α-naphthol | fixed |
| 21 | Vol II ch11, end of sec:bio-denaturation | Biuret, ninhydrin and xanthoproteic tests explained only in ch13 | Three-item list: reagent, observation and chemistry for each (Cu(II)-peptide N complex, needs two or more peptide bonds; Ruhemann's purple; nitration of Tyr/Trp, orange in alkali) | fixed |
| 22 | Vol II ch10, reduction of nitro compounds | Selective reduction with NH4HS/Na2S appeared only in ch13 | Paragraph added: 1,3-dinitrobenzene → 3-nitroaniline, with the reason it stops after one group | fixed |
| 23 | Vol II ch13, opening, tables, reagent dictionary, "tests met for the first time" | ch13 claimed to be the only place these tests were explained | Opening reworded. Table rows and the reagent dictionary now \ref the new sections. The subsubsection became one-line recalls with \chref/\ref; only the acrolein test is still new | fixed |
| 24 | Vol II ch04 motivation/summary paragraph | Claimed ch10 "explains why diazonium salts fail Lassaigne's test" and ch11 uses "the Kjeldahl factor for proteins". Neither is true | Reworded: diazonium salts are the compounds that fail the test (ref to the Lassaigne section in ch04); ch11 uses ninhydrin on paper chromatograms (now true) | fixed |
| 25 | Vol II ch10 / ch04 | ch04 says ch10 purifies aniline by steam distillation; ch10 did not | ch10: aniline freed with NaOH and steam-distilled (\chref{ch:purification}) | fixed |
| 26 | Vol I opening, map | Redox row omitted galvanic cells, electrode potentials and ΔG° = -nFE° (owner's decision); gases row omitted liquefaction | Rows completed | fixed |
| 27 | Vol II opening, map | ch12 described as "reference only" | Row lists the content, marked "JEE Advanced only" | fixed |

## Notation

| # | where | problem | fix | status |
|---|---|---|---|---|
| 28 | Vol II ch12, ex:poly-hard-water | n(Ca2+) = ... mol L^-1 (an amount symbol with a concentration unit) | c(Ca2+); value 2.00e-3 mol L^-1 and 1.22 g L^-1 / about 12 g rechecked | fixed |
| 29 | Global grep: 22.4 / 11.2 / 5.6, ^\ominus, Δ subscripts, bare R for Rydberg, \chi, Δ_iH and Δ_egH, normality | No violations. 22.4 appears only as "older books"; normality is defined locally in Vol I ch01/ch07 and Vol II ch04 (meq) | none needed | fixed |

## Syllabus statements (verified December 2026)

| # | where | problem | fix | status |
|---|---|---|---|---|
| 30 | Vol I ch08 scopebox | "2023 rationalisation" and "JEE Main and NEET followed in 2024" were imprecise. The list of JEE Advanced topics left out absolute temperature, intermolecular interactions, surface tension and viscosity. The formative-only CBSE treatment was missing | Rewritten as dated status: NCERT rationalised-content list (2022; reprints 2023-24); CBSE 2026-27 formative only; out of JEE Main from 2024, absent from JEE Main 2026 and NEET (UG) 2026; full JEE Advanced 2026 list (unchanged since 2023) | fixed |
| 31 | Vol II ch12 scopebox | "2023-24 rationalisation" and "JEE Advanced revised for 2024" were wrong: the JEE Advanced revision dates from 2023, and the NCERT list from 2022 | Corrected as above, with CBSE 2026-27 formative-only. "Short reference" wording dropped (scope unchanged) | fixed |
| 32 | Vol I and Vol II openings | Statements were undated and partly inaccurate ("no longer in the rationalised CBSE syllabus"; "reference chapter ... not expanded") | Dated December 2026, consistent with the scopeboxes, pointing to the chapters for details | fixed |
| 33 | Vol II ch13, laboratory preparations | "named in the JEE Main practical syllabus": NEET (UG) 2026 names the same four | Now names the unit in both syllabi and the four compounds | fixed |
| 34 | CLAUDE.md line 13 ("polymers (reference only)"); tools/quality-rubric.md item 14 | Out of step with the chapter text; not edited (outside this pass's remit) | Recommend: CLAUDE.md "polymers and everyday chemistry (JEE Advanced only; scope under owner's review)"; rubric "Chapter 12 of Volume II covers topics that left the NCERT books (2022) and the JEE Main and NEET syllabi (2024) but remain in the JEE Advanced syllabus (unchanged since 2023)" | owner |

Sources: NCERT rationalised-content booklets (ncert.nic.in/pdf/BookletClass11.pdf, BookletClass12.pdf, May 2022);
CBSE curriculum 2026-27 (cbseacademic.nic.in, Chemistry_SecP2_2026-27.pdf); NTA JEE Main 2026 syllabus (linked from
jeemain.nta.nic.in/document/syllabus-2026/); NMC NEET (UG) 2026 syllabus (letter of 22-12-2025, hosted by NTA);
JEE Advanced 2026 syllabus (jeeadv.ac.in/documents/jee-advanced-2026-syllabus.pdf, archived copy; it states it is
unchanged from 2025, which is unchanged from the 2023 revision). The timing of NEET's 2024 removal rests on secondary
reports. The 2026 absence was confirmed in the NMC document.
