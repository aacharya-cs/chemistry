# Review log: Volume IV, Chapter 7, Coordination Compounds

Written 2026-12-10 from scratch (owner's request: add the inorganic and practical chemistry the book lacked), to the
book's Class-10-ready manner and to CLAUDE.md, with the volume's organising rule: every fact predicted from periodic
properties first, then where the prediction fails and why. Coverage checked against the JEE Advanced 2026 syllabus
(quoted in the chapter's syllabus note) and the JEE Main and NEET (UG) 2026 syllabi.

Contents: 28 worked examples, 18 misconceptions, 12 figures, 10 problem types, 20 practice problems. Every number recomputed and every equation checked for atoms and charge in Python (standard library).
Single-chapter build 0 errors, 0 overfull boxes; stylecheck 0 issues; qualitygate PASS. Every figure rendered and
checked.

Data quoted from standard references rather than the book (spot-checked by the integrator): Δo and pairing energies, stability constants (silver, nickel, EDTA, cyanide complexes), carbonyl CO stretches; isomer counts verified by enumeration.

| # | where | finding | fix | status |
|---|---|---|---|---|
| 1 | whole chapter | new chapter | written and checked as above | fixed |

## Independent review (2026-12-10)

Read in full as an examiner. Every number recomputed in Python (scratch scripts `nums.py`, `isomers.py`): molar masses
and AgCl ratios, all wavenumber/kJ/nm conversions in the chromium and Δo/P tables, CFSE tables and examples, spin-only
moments, stability-constant sums, ΔG° values, free [Cu²⁺] and [Ag⁺], AgX solubilities in NH₃ and thiosulphate,
Cd chelate thermodynamics, hardness titrations, 18-electron and EAN counts, all practice answers. Every equation
balanced (atoms and charge). Every isomer count in Table tab:coord-isomer-counts re-enumerated independently by
brute force over the octahedral rotation group (24) and full group (48), and square planar D4h: all 15 rows agree
(MA2B2C2 5/6, MABCDEF 15/30, M(AA)B2C2 3/4, M(AB)3 2/4, etc.). Every IUPAC name and formula checked; every 3D drawing
(geometries, cis/trans, fac/mer, both [Co(en)3]³⁺ and cis-[CoCl2(en)2]⁺ enantiomer pairs, carbonyl structures)
checked position by position. All 12 figures rendered at 150 dpi and inspected.

| # | where | problem | fix | status |
|---|---|---|---|---|
| **Correctness** | | | | |
| 1 | Table tab:coord-hybrid, CN 5 row | [Fe(CO)5] given as sp³d using \(nd_{z^2}\) (outer). In valence bond theory Fe(0) pairs to 3d⁸ and uses its empty \(3d_{z^2}\): dsp³ (inner), consistent with the "order of letters records the shells" sentence below. | Row changed to dsp³, \((n-1)d_{z^2}, ns, 3\times np\). | fixed |
| 2 | Sec. coord-biology, haemoglobin | CO binds Hb "about 200 times" more strongly; Vol IV ch03 and ch10 (NCERT) say 300. | "about 300 times (the NCERT figure; measured values are 200--250)". | fixed |
| 3 | Ex. coord-free-cu, Check | "free ion is \(10^{-13}\) of the total"; computed 5.6e-16/0.010 = 5.6e-14. | "about \(6\times10^{-14}\)". | fixed |
| 4 | Ex. coord-cfse-tetra, Check | "difference is small for d⁷; cobalt(II) is one of the few ions that forms tetrahedral complexes readily": unquantified and overclaimed (the absolute difference, 4800 cm⁻¹, is not small; d⁵, d⁶ high spin, d¹⁰ lose less). | Replaced with the quantitative comparison: loss 0.27Δo for d⁷ against 0.84Δo for d⁸ Ni(II) (linked to prob:coord-7-3), so Co(II) goes tetrahedral far more readily than Ni(II). | fixed |
| 5 | Sec. coord-cfse, hydration enthalpies | "the others above it" ambiguous for negative enthalpies. | "more exothermic than it". | fixed |
| 6 | Practice answer 20 | 274 kJ mol⁻¹ → 437 nm presented as the absorption of [Co(NH3)6]³⁺; the band is observed near 475 nm because for d⁶ the first band is not exactly Δo (the keybox says the formula is exact only for d¹). | Note added in the answer. | fixed |
| 7 | whole chapter | All other numbers, names, equations and counts verified correct (no other change). | none | fixed |
| **Explanation** | | | | |
| 8 | whole chapter | Checked against rubric B: each concept motivated, defined, pictured, worked, misconception and limits (VBT limits, CFT limits, 18-electron limits, spin-only approximation) present. No gaps needing new text. | none | fixed |
| **Figures** | | | | |
| 9 | fig:coord-cft-dorbitals | Label "ligand (point charge)" ran into the \(d_{xy}\) panel label. | Label and leader moved down between the panels; re-rendered, clear. | fixed |
| 10 | fig:coord-carbonyls | The right CO of [Cr(CO)6] and the left CO of [Mn2(CO)10] ran together ("CO CO"); the bridging carbons of [Co2(CO)8] were unlabelled vertices. | Cr and Mn horizontal bonds shortened, Mn2 and Co2 panels respaced; bridging C labelled. Re-rendered, clear; counts checked (Mn 5+5, Co 3+3+2 bridging). | fixed |
| 11 | other 10 figures | Rendered and checked: ring sizes (en, ox 5-membered), EDTA donors, geometries and wedges, cis/trans and fac/mer positions, MABCD trans partners, enantiomer arcs (mirror images exact), box diagrams, splitting to scale (0.6/0.4, Δt/Δo = 0.44), Δo 156 vs 274 drawn in proportion, colour wheel opposites, Ti³⁺ λmax at 498 nm, π* phases and larger C lobe. | none | fixed |
| **Notation** | | | | |
| 12 | Vol IV ch09 line ~535 (not this chapter) | ch09 writes the formation constant of [Ag(NH3)2]⁺ as \(K_\mathrm{f}\); ch07 uses \(\beta\) and says why (to avoid the cryoscopic \(K_\mathrm{f}\)). | Already resolved: ch09 writes K = K_sp beta_2 and explains the symbol | fixed (already resolved) |
| **Coherence** | | | | |
| 13 | cross-book data | Ksp (AgCl, AgBr, AgI) agree with Vol I ch06; ionic radii F⁻ 136, Cl⁻ 181, Al³⁺ 50 pm agree with Vol I ch03, Vol III ch04, Vol IV ch01/ch03; Mond temperatures and log β₂ ≈ 38 for [Au(CN)2]⁻ agree with ch08; CO 112.8 pm agrees with ch03 (113). | none | fixed |
| **Problems** | | | | |
| 14 | all problem types and practice | Each answer recomputed; letters match solutions; levels in order; 20 practice answers in order. | none | fixed |
| 15 | prob:coord-2-3 | Labelled JEE Advanced but routine (pick the non-chelating ligand). Order still honest. | Already resolved: prob:coord-2-3 relabelled JEE Main | fixed (already resolved) |
| **Syllabus** | | | | |
| 16 | scope | JEE Advanced 2026 coordination text and NCERT unit fully covered (Werner, naming, all isomerism types, VBT, CFT oct/tet, spin-only, colour, spectrochemical series, stability, applications, carbonyls). | none | fixed |

After the review: single-chapter build 0 errors, 0 overfull boxes; stylecheck 0 issues; qualitygate PASS.
