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
| 14 | Vol II ch11, glucose rotations | The text uses the measured set (α +112, β +18.7, equilibrium +52.7) and notes NCERT's +52.5. This departs from the NCERT-first policy | Left as is. The mutarotation calculation needs a consistent measured triple, and the note shows that NCERT's value gives the same answer (-20°). Fructose -92.4 and sucrose +66.5 agree with ch02 | fixed (owner's decision 2026-12-11: keep the measured set, note NCERT's +52.5) |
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
| 34 | CLAUDE.md line 13 ("polymers (reference only)"); tools/quality-rubric.md item 14 | Out of step with the chapter text; not edited (outside this pass's remit) | Recommend: CLAUDE.md "polymers and everyday chemistry (JEE Advanced only; scope under owner's review)"; rubric "Chapter 12 of Volume II covers topics that left the NCERT books (2022) and the JEE Main and NEET syllabi (2024) but remain in the JEE Advanced syllabus (unchanged since 2023)" | fixed (already resolved: CLAUDE.md line 13 and quality-rubric item 14 now carry the recommended wording) |

Sources: NCERT rationalised-content booklets (ncert.nic.in/pdf/BookletClass11.pdf, BookletClass12.pdf, May 2022);
CBSE curriculum 2026-27 (cbseacademic.nic.in, Chemistry_SecP2_2026-27.pdf); NTA JEE Main 2026 syllabus (linked from
jeemain.nta.nic.in/document/syllabus-2026/); NMC NEET (UG) 2026 syllabus (letter of 22-12-2025, hosted by NTA);
JEE Advanced 2026 syllabus (jeeadv.ac.in/documents/jee-advanced-2026-syllabus.pdf, archived copy; it states it is
unchanged from 2025, which is unchanged from the 2023 revision). The timing of NEET's 2024 removal rests on secondary
reports. The 2026 absence was confirmed in the NMC document.

## Four-volume consistency sweep (2026-12-10)

Cross-chapter layer after Vols III-IV were added. Data were extracted from all 36 chapters by a script (E° couples,
Ka/pKa/Kb/pKb/Ksp by species, radii, ionisation and electron-gain enthalpies, electronegativities, bond enthalpies and
lengths, ΔfH°, S°, R, F, N_A, h, c, k_B, molar volume, Kw, Kc(HI), vapour pressure of water) and every multi-valued
item was read in context.

### Part A: settled items

| # | quantity / item | files | before → after | reason |
|---|---|---|---|---|
| A1 | Haber ΔrH° | Vol I ch06 (Le Chatelier, temperature) | −92.4 → −92.2 kJ/mol, "twice ΔfH°(NH3) = −46.1; NCERT quotes −92.4" | Book value (Vol I ch05, Vol IV ch01, ch04 already −92.2); NCERT noted once |
| A2 | O–H bond enthalpy | Vol I ch05/ch04, Vol II ch02/ch05, Vol IV ch01, ch04 | checked; no change | 464.5 everywhere; Vol IV ch04 hydride table keeps NCERT 463 with its note |
| A3 | NH3 Kb | all | checked; no change | 1.77×10⁻⁵ (pKb 4.75) everywhere, including Vol IV ch04 and ch09 |
| A4 | Cl–Cl bond length | Vol I ch03 (covalent-radius text, ex:periodic-radius-additivity, fig:periodic-radius-definitions caption and drawing) | 198 → 199 pm; r(Cl) "about 99"; BrCl 114 + 99.5 = 213.5 ≈ 214 pm | Agree with Vol I ch04 and Vol IV ch05 (199) |
| A5 | MgCO3 decomposition | Vol IV ch02 ex:sblk-carbonate-stability, its table, fig:sblk-carbonates, practice answer | 101/175 → 100.6/174.9; 577 → 575 K | Same data as Vol IV ch08 ex:metal-calcine-mgco3 (ΔfH°, S° tables), which gives 100 600/174.9 = 575 K; ch02's values were roundings of these. ch02 now cites ch08 |
| A6 | Activation energy symbol | Vol III ch05 (text ×2, fig. surf-energy-curves, surf-isobars), Vol II ch11 (fig. bio-enzyme-profile caption and drawing) | E_\mathrm{a} → E_a | Book-wide italic E_a (Vol III ch03) |
| A7 | Formation constant symbol | Vol IV ch09 (Ag–ammonia passage, summary, practice answer) | K_f → β₂ | Symbol of Vol IV ch07 (and ch08); K_f is the cryoscopic constant of Vol III ch01 |
| A8a | prob:kin-1-3 | Vol III ch03 | JEE Advanced → JEE Main | One-step rate conversion; order stays NEET, JEE Main, JEE Main |
| A8b | prob:coord-2-3 | Vol IV ch07 | JEE Advanced → JEE Main | Recognising an ambidentate ligand; order kept |
| A8c | prob:soln-9-3 | Vol III ch01 | added (b): fraction of water frozen as ice at −0.500 °C (m = 0.269, 62.8% frozen) | Label now honest; recomputed in Python |
| A8d | prob:soln-3-2 | Vol III ch01 | added (b): liquid composition giving an equimolar vapour (p = 267 mmHg, x_A = 0.333) | One-line part was NEET-level; now JEE Main |
| A9 | Practice problem order | Vol IV ch06 | chromate/dichromate pH problem moved from 16 to 20 (answer moved in step) | Harder than 17-19; no \ref pointed to it |
| A10 | O second electron-gain enthalpy | Vol I ch03 | note added after +780: not measurable directly, found from Born-Haber cycles; NCERT Class 12 quotes +702 | Keep +780 (Vol I ch03, ch04, Vol IV ch04 agree) |
| A11 | N–N single bond | Vol II ch01 (text, fig:found-average-single-bond) | 163 → about 160 kJ/mol | Agree with Vol I ch04 and Vol IV ch04 |

### Part B: further conflicts found by the sweep

| # | quantity / item | files | before → after | reason |
|---|---|---|---|---|
| B1 | S–S bond enthalpy | Vol IV ch04 (group 16 anomaly text, prob:pno-2-2) | 265 → 266; four S–S 1060 → 1064 (still > 850 for two S=S) | Agree with Vol II ch01 (text and figure) |
| B2 | Ne first ionisation enthalpy | Vol IV ch05 (tab:phx-group18-data, fig:phx-noble-ie, a problem solution) | 2080 → 2081 | The table note says "ionisation enthalpies are those of ch:periodic", which uses 2081 |
| B3 | Symbol m in Vol III ch05 | ex:surf-colligative | m is both the mass of adsorbent (x/m) and the molality | Example now says that here only m is a molality, with a pointer to x/m |
| B4 | F first ionisation enthalpy | Vol IV ch05 halogen table 1680 vs 1681 elsewhere | left | NCERT Class 12 value, already explained in the table note |
| B5 | X–X bond enthalpies (158.8, 242.6, 192.8, 151.1 in Vol IV ch05 vs 158, 242, 193, 151 elsewhere) | Vol IV ch05 vs Vol I, II, IV ch01 | left | Rounding only, never in one passage |
| B6 | H2S Ka1 | Vol IV ch04 hydride table 1.3×10⁻⁷ (NCERT Class 12) vs 9.1×10⁻⁸ (Vol I ch06, Vol IV ch09) | left | Deliberate; ch04's table note already gives 9.1×10⁻⁸ |
| B7 | Si covalent radius | Vol I ch03 period figure 117, group-14 figure and Vol IV ch03 118 | left | NCERT's two tables differ by 1 pm; rounding only |
| B8 | F (Faraday) | Vol III ch02 electrolysis section uses 96 500 (stated "use F = 9.65×10⁴"), elsewhere 96 485 | left | Deliberate NCERT convention for Faraday's-law arithmetic, stated in the section |
| B9 | Checked, consistent | all | none | All E° couples quoted more than once (Zn, Cu, Ag, Fe³⁺/Fe²⁺, I₂, Cl₂, Br₂, Ni, Mn³⁺, Cr³⁺/Cr²⁺, AgCl/Ag, ...); every Ksp quoted twice or more (AgCl, AgBr, AgI, BaSO4, CaF2, Mg(OH)2, Fe(OH)3, Fe(OH)2, ZnS, CuS, MnS, Mn(OH)2, PbCl2, Ag2CrO4, Ca(OH)2); pKa/pKb of ethanoic, methanoic, benzoic, picric acids, phenol, 4-nitrophenol, water, ethanol, HCN (9.3/9.31, rounding), NH3, amines; ionic radii (Pauling) and group tables of Vol IV against Vol I ch03; ΔfH° (CO2, H2O, CH4, NH3, CO, CaO, SO2), S° (CO2, O2, H2, N2, NH3, MgO); R, N_A, h, c, k_B; 22.7 L (22.4 only as "older books"); Kw; Kc(HI) 54.8; water vapour pressure (23.8 mmHg = 3.17 kPa at 298 K) |

### Part C: duplicated toolkits

Labels `tk:...` were added to the earlier boxes so the later ones can point to them (Method~\ref).

| # | quantity / item | files | before → after | reason |
|---|---|---|---|---|
| C1 | Weighted averages | Vol II ch11, ch12 (earlier: Vol I ch01) | ch11 keeps only the inversion x = (P − P2)/(P1 − P2); ch12 keeps only the general Σwx/Σw form with unnormalised weights; both point to Vol I ch01 | Duplicates of Vol I ch01 |
| C2 | Product rule for counting | Vol II ch08, ch11 (earlier: Vol II ch02) | ch08 item 1 and ch11's multiplication rule and 2ⁿ now point to ch02; ch08 keeps the aldol counting, ch11 keeps n! and mᵏ | Duplicates |
| C3 | pKa difference as a factor | Vol II ch07, ch09, ch10 (earlier: Vol II ch03) | ch07 keeps only the proton-transfer K = Ka(HA)/Ka(HB) and examples; ch09 becomes a two-line collection pointing to ch03 and ch08; ch10 keeps the pKb form and examples | Duplicates of ch03's rule and mental values |
| C4 | Ratio of two forms from pH and pKa | Vol II ch11, ch12 (earlier: Vol II ch08) | ch11 keeps the two ratios and rules of thumb with a pointer; ch12 keeps the acid-fraction steps and landmarks with pointers to ch08's two toolkits | Duplicates of ch08 |
| C5 | Repeated fraction fⁿ | Vol II ch04 (earlier: Vol II ch03) | points to ch03; keeps "removed = 1 − fⁿ, not n(1 − f)" | Duplicate |
| C6 | Order from a ratio of rates | Vol III ch03 (earlier: Vol II ch06) | points to Vol II ch06 for the simple cases; keeps fractional orders and the logarithm formula | Duplicate |
| C7 | Millimoles | Vol I ch07 (earlier: Vol I ch01) | points to ch01; keeps milliequivalents (example now in meq) | Duplicate |
| C8 | Slope of a straight line | Vol I ch08 (earlier: Vol I ch03) | slope item points to ch03; intercept and x-crossing kept | Partial duplicate |
| C9 | Coulomb energy | Vol I ch04 (earlier: Vol I ch02 physics toolkit) | item 1 points to ch02's U = −kZe²/r; sign, distance, charge, per-mole points kept | Partial duplicate |
| C10 | Checked, kept | Vol I ch05/ch06 logarithms (ch05 introduces ln and defers to ch06 by design); Vol I ch06/ch08 proportion (ch06 announces ch08's extension); Vol I ch08 units and Vol III ch04 pm³, Vol IV ch08 mass fraction, Vol III ch02/ch05, Vol IV ch09 logarithm boxes | none | Each already points back and adds something specific |

Build: every touched chapter 0 errors, 0 overfull, stylecheck 0, qualitygate PASS. Full book: 1604 pages, 0 errors, 0 undefined references, 0 overfull boxes; stylecheck 0 issues in 36 files.

## Cross-volume links (2026-12-10)

Forward links from Volumes I and II to the Class 12 physical (III) and inorganic (IV) volumes, new links inside
III and IV, and chapter-level `\chref`s in III and IV upgraded to a section. Each link is one clause or sentence;
none is in a problem solution or practice answer.

**New links, Volume I and II**

| from (file, section) | to (label) |
|---|---|
| I ch01, mole concept: basicity of H3PO3 | sec:pno-p-oxoacids |
| I ch01, problem type Oleum (\method) | sec:pno-sulphuric-acid |
| I ch01, classification of matter: colloids | ch:surface |
| I ch02, isotopes: heavy water | sec:hgen-heavy-water |
| I ch03, position of hydrogen | sec:hgen-part-position |
| I ch03, the four blocks | ch:sblock, ch:pblock-bc to ch:pblock-halnoble, ch:dfblock |
| I ch03, lanthanoid contraction | sec:dfblk-lanthanoid-contraction |
| I ch03, chlorine--fluorine anomaly (connection) | sec:phx-oxidising |
| I ch03, diagonal relationships | sec:sblk-lithium, sec:sblk-beryllium |
| I ch03, inert-pair effect | sec:pbc-inert-pair |
| I ch04, diborane | sec:pbc-diborane |
| I ch04, back-bonding in BF3 | sec:pbc-bf3 |
| I ch04, NaCl lattice misconception | sec:solid-ionic-structures |
| I ch04, VSEPR six-domain shapes | sec:phx-interhalogen-shapes, sec:phx-xenon-shapes |
| I ch04, Drago's rule | sec:pno-hydride-angles |
| I ch04, hydrogen bonding: structure of ice | sec:hgen-water-structure |
| I ch05, enthalpy of solution | sec:sblk-contest |
| I ch05, Gibbs energy remark: blast-furnace coupling | sec:metal-part-thermo |
| I ch05, maximum work: fuel cells | sec:echem-fuel-cells |
| I ch06, Haber connection box | sec:pno-ammonia, sec:pno-sulphuric-acid |
| I ch06, strong and weak electrolytes | sec:echem-part-conductance |
| I ch07, corrosion (connection) | sec:echem-corrosion |
| I ch07, permanganate titrations | sec:dfblk-permanganate, sec:qual-permanganate |
| I ch07, volume strength of H2O2 | sec:hgen-part-peroxide |
| I ch07, dichromate titrations | sec:envir-cod, sec:dfblk-dichromate |
| I ch07, electrochemical series: lithium | sec:sblk-reducing |
| I ch07, problem type arch:redox-19 (\method) | sec:phx-bleaching-powder |
| I ch08, three states (solid) | ch:solidstate |
| I ch08, critical temperature | tab:surf-tc-adsorption |
| I ch08, surface tension | sec:surf-unbalanced |
| II ch04, azeotrope misconception | sec:soln-azeotropes |
| II ch04, adsorption chromatography | sec:surf-adsorption-terms |
| II ch04, Lassaigne: Prussian blue | ch:coordination |
| II ch06, freons (with the note that CFCs absorb only below about 220 nm) | sec:envir-cfc |
| II ch06, DDT | sec:envir-pesticides |
| II ch08, Tollens' reagent complex | ch:coordination |
| II ch12, Ziegler--Natta catalyst | sec:coord-industry |
| II ch12, micelles as association colloids | sec:surf-classification, sec:surf-surfactants |
| II ch12, hard water | sec:hgen-hard-water |
| II ch12, phosphate builders | sec:envir-eutrophication |
| II ch13, practical organic chemistry | ch:qualanalysis, sec:qual-part-organic |

**New links, Volume III**

| from (file, section) | to (label) |
|---|---|
| III ch01, osmotic pressure for large molecules | ex:surf-colligative |
| III ch02, electrolytic conduction: solid electrolytes | sec:solid-impurity |
| III ch02, electrolytic refining | sec:metal-electrorefining |
| III ch02, Example ex:echem-aluminium | sec:metal-hall-heroult |
| III ch03, method of initial rates | sec:qual-clock |
| III ch03, first-order reactions: BOD | sec:envir-bod |
| III ch03, homogeneous catalysis | sec:dfblk-catalysis |
| III ch03, shape-selective zeolites | sec:pbc-zeolites |
| III ch05, applications of adsorption: froth flotation | sec:metal-froth |
| III ch05, colloids around us: alum | ex:pbc-alum-water |

**Chapter-level links upgraded to a section (Volumes III and IV)**: III ch01 (2: surf-colloid-size,
echem-variation-concentration), ch02 (1: kin-activation-energy), ch04 (2: dfblk-radii, kin-arrhenius), ch05 (2:
kin-activation-energy, soln-part-colligative); IV ch01 (8: echem-corrosion, metal-part-thermo, echem-fuel-cells,
pbc-diborane, echem-part-nernst, pbc-g14-halogens, envir-control-water, envir-part-greenhouse), ch02 (15:
echem-part-electrolysis, hgen-part-hydrides, pno-nitric-acid, echem-secondary, echem-corrosion,
echem-concentration-cells, hgen-hard-water, pbc-alums, soln-fp-depression, phx-chlorine-properties,
envir-heavy-metals, echem-faraday, metal-leaching, metal-iron, phx-bleaching-powder), ch03 (11: coord-cft-picture,
surf-charge, qual-confirm-three, metal-ellingham-line, solid-crystalline-amorphous twice, surf-adsorption-terms,
metal-iron, coord-part-carbonyls, coord-synergic, envir-ghg), ch04 (3: envir-nox, pbc-g14-halogens,
envir-part-ozone), ch05 (2: qual-anion-confirm, metal-part-cyanide), ch06 (5: coord-part-carbonyls,
coord-high-low-spin, coord-cft-picture, kin-part-catalysis, envir-heavy-metals), ch07 (2: qual-anion-confirm,
metal-part-cyanide), ch08 (9: dfblk-magnetic, envir-sox, pno-sulphuric-acid, sblk-oxoacid-salts,
dfblk-interstitial-alloys, coord-stability-constants, solid-impurity, soln-fp-depression, coord-synergic), ch09 (4:
coord-colour, solid-nonstoichiometric, coord-spectrochemical, surf-purification), ch10 (11:
metal-calcination-roasting, pno-sulphuric-acid, metal-iron, coord-synergic, echem-corrosion, phx-chlorine-uses,
dfblk-dichromate, metal-leaching, surf-applications, surf-around-us, pbc-zeolites). Chapter-level links in the
motivboxes and "What to carry forward" paragraphs were left as they are, because they point to whole chapters.

Suggested and adjusted: fig:hgen-water-structure does not exist (the ice structure is a section), so the link goes to
sec:hgen-water-structure; for Drago's rule the more precise sec:pno-hydride-angles replaces sec:pno-part-hydrides;
for back-bonding sec:pbc-bf3 (where BF3 back-bonding is treated) replaces sec:pbc-diborane, which is linked from
the diborane paragraph instead. Already present and kept: selective precipitation to sec:qual-group-scheme
(I ch06), Si--Si catenation to ch:pblock-bc (II ch01), Raoult and osmotic molar mass (II ch04, ch12).
