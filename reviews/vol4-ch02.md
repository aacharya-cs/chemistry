# Review log: Volume IV, Chapter 2, The s-Block Elements

Written 2026-12-10 from scratch (owner's request: add the inorganic and practical chemistry the book lacked), to the
book's Class-10-ready manner and to CLAUDE.md, with the volume's organising rule: every fact predicted from periodic
properties first, then where the prediction fails and why. Coverage checked against the JEE Advanced 2026 syllabus
(quoted in the chapter's syllabus note) and the JEE Main and NEET (UG) 2026 syllabi.

Contents: 24 worked examples, 14 misconceptions, 7 figures, 9 problem types, 15 practice problems. Every number recomputed and every equation checked for atoms and charge in Python (standard library).
Single-chapter build 0 errors, 0 overfull boxes; stylecheck 0 issues; qualitygate PASS. Every figure rendered and
checked.

Data quoted from standard references rather than the book (spot-checked by the integrator): sublimation and hydration enthalpies, carbonate ΔfH and S° (decomposition temperatures), flame emission wavelengths, Ksp of Ca(OH)2 and CaSO4; NCERT E° for Be (measured value in a note).

| # | where | finding | fix | status |
|---|---|---|---|---|
| 1 | whole chapter | new chapter | written and checked as above | fixed |

## Independent review (2026-12-10)

Every number in the text, examples, tables, problem solutions and practice answers recomputed in Python (script kept in the
reviewer's scratch folder); every equation checked for atoms and charge; all seven figures rendered at 150 dpi and inspected;
data grepped against Vol I ch03 (radii, ionisation enthalpies, Slater), ch04 (LiF lattice 1037 in fig. bond-lattice-enthalpy-falls),
ch05 (limestone 178 kJ, 161 J/K, 1106 K), ch06 (Ksp table: Mg(OH)2 1.8e-11, CaCO3 2.8e-9, BaSO4 1.1e-10; carbonic acid pKa1 6.37),
ch07 (E° table: Li -3.05, K -2.93, Ca -2.87, Na -2.71, Mg -2.36, F2 +2.87, I2 +0.54), Vol II ch05 (pKa water 15.7, NH3 38),
Vol IV ch01 (BeH2/MgH2 polymeric), ch09 (flame colours). No disagreement with other chapters found. Coverage matches the JEE
Advanced 2026 s-block text item by item.

| # | where | problem | fix | status |
|---|---|---|---|---|
| **Correctness** | | | | |
| 1 | Ex. sblk-carbonate-stability (table and Solve), fig. sblk-carbonates, Practice 10 answer | \(T=\Delta H/\Delta S\) for MgCO3 printed 575 K and for SrCO3 1372 K; with the data given, 101000/175 = 577 K and 235000/171 = 1374 K | corrected to 577 and 1374 K in all three places (figure file edited) | fixed |
| 2 | Sec. sblk-hydrogen, saline hydrides | Equation listed M = Mg, Ca, Sr, Ba as forming ionic MH2, contradicting the next bullet (and Vol IV ch01) that MgH2 is covalent and polymeric | equation restricted to Ca, Sr, Ba; note that Mg combines directly under pressure but its hydride is not ionic | fixed |
| 3 | Sec. sblk-air, nitrides | "The N\(^{3-}\) ion is very small": it is not (it is larger than O\(^{2-}\)) | reworded: forming N\(^{3-}\) is costly, and only the large lattice enthalpy with small Li\(^+\)/Mg\(^{2+}\) repays it | fixed |
| 4 | Ex. sblk-li-mg | \(z/r\) of Li\(^+\) "about 50% above sodium": 0.0167/0.0105 = 1.58 | "about 60%" | fixed |
| 5 | Sec. sblk-flame | "3s and 3p levels both close to the ionisation limit": the 3s level is 5.1 eV below it | reworded: the whole ladder of levels fits inside 5.1 eV, so the lowest step is about 2 eV | fixed |
| 6 | Sec. sblk-water, Practice 3 | "the metals are kept under kerosene": lithium floats on kerosene | added that lithium is coated in petroleum jelly or wax, or kept under argon | fixed |
| 7 | Sec. sblk-ammonia | dilute solution "conducts better than any salt solution": overclaim | "better than a salt solution of the same concentration" (as the later bullet already said) | fixed |
| 8 | Sec. sblk-na2co3, uses | anhydrous Na2CO3 "does not absorb carbon dioxide" as the reason it is a primary standard: misleading (it is hygroscopic and must be dried) | "dried by heating, is pure and stable and can be weighed accurately, unlike sodium hydroxide" | fixed |
| 9 | Sec. sblk-caco3 | "decomposes above about 1200 K" conflicts with 1106 K in Ex. sblk-carbonate-stability and Sec. sblk-quicklime | "above about 1100 K at 1 bar of CO2; NCERT quotes 1200 K, a typical kiln temperature" | fixed |
| 10 | Tab. sblk-group2-data; Sec. sblk-nacl | Measured values used where the old NCERT chapter prints others: Ca \(\Delta_\mathrm{i}H_1\) 590 (NCERT 596), Mg 738 (737), NaCl m.p. 1074 K (1081 K) | NCERT values given in a note, measured values kept (book policy) | fixed |
| 11 | whole chapter | all other numbers (about 120) verified: Mg\(^+\) disproportionation 396 kJ, Na flame 2.11 eV / 203 kJ, cycle sums 173/198/178/174/175 and -0.26 V, group-2 per-electron 243/208/168, KO2 239 L / 309 g, CaH2 1.08 L, saturated pH 10.52/12.35, BaSO4 1.4 mg/L, chlor-alkali 179/159/4.51 kg, Solvay 1.10/0.944/1.05 t, Na2CO3 pH 11.65 and 11.50, NaHCO3 5.30 g / 1.14 L / 36.9%, slaking -65.2 kJ / 1.16 MJ, limestone 88.2%, gypsum 15.7/20.9%, 18.6 g, all problem and practice answers | none needed | fixed |
| **Explanation** | | | | |
| 12 | whole chapter | Teaching sequence checked against the rubric: each concept motivated, defined, pictured, worked and given a misconception; limits stated (size rule "predicts trends reliably and close cases poorly"; energy cycle omits entropy) | no change needed | fixed |
| **Figures** | | | | |
| 13 | fig. sblk-solvay | The recycled-NH3 line ran from ammonia recovery into the bottom of the lime kiln and a second NH3 arrow left the kiln for the tower: it read as if ammonia passes through the kiln | rerouted: NH3 goes directly from the ammonia-recovery unit to the carbonation tower; NH4Cl line moved to the right of the recovery box; kiln CO2 arrow moved left, no crossings | fixed |
| 14 | fig. sblk-carbonates | bar labels 575 and 1372 K (see #1) | 577 and 1374 K | fixed |
| 15 | figs. sblk-trends, sblk-flame, sblk-li-cycle, sblk-ammonia, sblk-becl2 | checked: data match the tables, energy levels to scale (Li\(^+\)(g) 679, Na\(^+\)(g) 604), three H per NH3, lone pairs towards Na\(^+\), four Cl per Be in the chain, dative arrows from bridging Cl, no overlaps or clipping | no change | fixed |
| **Notation** | | | | |
| 16 | whole chapter | stylecheck 0 issues; p lower-case, 22.7 L, \(^\circ\), British spelling all correct | none | fixed |
| **Coherence** | | | | |
| 17 | data | Pauling ionic radii and metallic radii as Vol I ch03; E° as Vol I ch07 table; Ksp as Vol I ch06 table; pKa as Vol II ch05 | consistent; no change | fixed |
| **Problems** | | | | |
| 18 | all 27 problems and 15 practice problems | each has one defensible answer, letter matches reason, JEE Main before JEE Advanced in every type; practice answers in order | none needed (Practice 10 corrected under #1) | fixed |
