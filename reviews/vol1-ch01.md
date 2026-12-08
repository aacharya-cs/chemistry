# Review log: Volume I, Chapter 1 (Some Basic Concepts of Chemistry)

File: `chapters/vol1/ch01-basic-concepts.tex`, figures `figures/vol1/basic_*.tex`. Review and upgrade pass, 2026-12-06.
Source checked against `sources/Physical_Chemistry_source/physchem.md` ("# Some Basic Concepts of Chemistry"): nothing in the
source was lost in conversion.

Census row before: defbox 0, keybox 7, ideabox 5, methodbox 0, tablebox 0, derivbox 0, exbox 0, archetype 23, beyondbox 1,
misconception 3, remarkbox 0, motivbox 0, figures 12, words 6239.
After: defbox 1, keybox 6, ideabox 5, methodbox 1, tablebox 1, derivbox 4, exbox 20, archetype 25, beyondbox 0, misconception 13,
remarkbox 1, motivbox 1, figures 14, words 15377.
Gate: `python3 tools/qualitygate.py chapters/vol1/ch01-basic-concepts.tex` PASS; single-chapter build 0 errors, 0 overfull boxes;
stylecheck 0 issues. All numbers recomputed in Python (standard library).

## Correctness

| # | where | problem | fix | status |
|---|---|---|---|---|
| 1 | Note "Which molar volume: 22.7 or 22.4 L?" | Said that a bare "STP" in a problem means 22.4 L, the exam default; contradicted the owner's decision | Replaced by the derivation V_m = RT/p = 0.08314 × 273.15 / 1 = 22.71 L mol⁻¹ at STP (273.15 K, 1 bar); one sentence that older books use 22.4 L at 273 K, 1 atm; 24.8 L at 298 K, 1 bar | fixed |
| 2 | Volume strength of H₂O₂ (text) | Used 22.4 L: molarity x/11.2, normality x/5.6; "20 volume" = 1.79 M, 3.57 N | New derivbox with 22.7 L: molarity x/11.35, normality x/5.675, strength 34.0c g L⁻¹; 20 volume = 1.76 M, 3.52 N, 59.9 g L⁻¹ (6.0 % w/V); note on the older 11.2/5.6 | fixed |
| 3 | Problems 22.1, 22.2 (now 25.2, 25.3) | Answers depended on 22.4 ("11.2 volume" = 2 N, 1 M; 20 volume = 6.07 %) | 25.2 recast as "22.7 volume" = 2.00 M, 4.00 N; 25.3 recomputed: 1.76 M, 59.9 g L⁻¹, 5.99 % ≈ 6.0 % | fixed |
| 4 | Problem 14.2 (now 16.2) | 0.56 L H₂ "at STP (22.4)" | Recast so that the answer stays clean with 22.7: 0.65 g metal gives 227 mL H₂ = 0.0100 mol = 0.0200 eq; equivalent mass 32.5 (zinc) | fixed |
| 5 | Problem 18.1 (now 22.3) | KMnO₄ + KI "in weakly basic solution" said to give I₂; NCERT: in neutral or faintly alkaline solution iodide is oxidised to iodate | Rewritten (JEE Advanced): acid, MnO₄⁻→Mn²⁺, n = 5, 4 mol KMnO₄ → 10 mol I₂; faintly alkaline, MnO₄⁻→MnO₂, n = 3, I⁻→IO₃⁻ (6 e⁻) → 2 mol IO₃⁻ | fixed |
| 6 | Problem 8.2 (now 10.1) | 2 × 667 = 1334 g mol⁻¹ (rounding before doubling) | 2 × 32 / 0.048 = 1333 g mol⁻¹ | fixed |
| 7 | Mole definition | Gave the pre-2019 definition (atoms in 12 g of C-12) as current | defbox with the 2019 SI definition (exactly 6.02214076 × 10²³ entities); the old definition explained and shown to agree to < 1 part in 10⁹ | fixed |
| 8 | Temperature conversion | "K = °C + 273.15" mixed unit symbols with quantities | T/K = t/°C + 273.15 and t_F/°F = (9/5)(t/°C) + 32; kelvin written without a degree sign | fixed |
| 9 | Percentage yield | "always ≤ 100 %" | A yield above 100 % signals an impure or wet product; stated | fixed |
| 10 | Law of definite proportions | "Water is always 1:8 by mass" stated as exact | 2.016 : 16.00, very nearly 1 : 8; limits added (non-stoichiometric Fe₀.₉₅O, isotopic variation) | fixed |
| 11 | n-factor of acids | "number of ionisable H⁺" with no caveat | Only O-bound H are acidic: H₃PO₃ basicity 2, CH₃COOH 1; n-factor depends on the reaction (H₃PO₄ → NaH₂PO₄ has n = 1; Na₂CO₃ 2 or 1) | fixed |
| 12 | Empirical-formula worked example and its figure | Moles of H given as 6.7 (that is the mass); 6.7/1.008 = 6.65 | 6.65 in text and figure | fixed |
| 13 | Mass spectrum figure | Abundances 75.8/24.2 while the text uses 75.77/24.23 | Figure labels 75.77 and 24.23 | fixed |
| 14 | Molarity–molality conversion (problem types 15, 17) | Formula written with M for molarity and M_w for molar mass (clash) | m = 1000c/(1000d − cM) derived in a derivbox; c = 10yd/M for mass percentage | fixed |
| 15 | All retained problems | — | Recomputed: Cl 35.45; CH₂O ratios 3.33 : 6.65 : 3.33; Mg₂P₂O₇ 49.9 %; 8 : 9 multiple proportions (Fe₃O₄/Fe₂O₃); limestone 90.9 %; NaCl 2.79 m; ethanol 18.5 m; H₂SO₄ 1.04 m; oleum 40 %; MgSO₄·7H₂O x = 6.99; Kjeldahl 42 %; KMnO₄ 31.6/52.7/158; ammonia example (H₂ limiting, 3307 mol, 56.3 kg); airbag 65 g NaN₃ → 1.5 mol N₂, 34 L | fixed |

## Explanation and foundations

| # | where | problem | fix | status |
|---|---|---|---|---|
| 1 | Opening | Began with a section heading; no hook, no motivbox | Hook (counting molecules by weighing) and motivbox "What this chapter does, and what it builds on", linking forward to ch:atom, ch:periodic, ch:bonding, ch:thermo, ch:equilibrium, ch:redox, ch:gases and Vol II ch:purification, ch:isomerism | fixed |
| 2 | Three levels | No statement of what chemistry is or why it matters (NCERT 1.1) | Definition and short paragraph on the importance of chemistry; scale of particles (10⁻¹⁰ m) | fixed |
| 3 | States of matter | Bulleted list only; the kinetic-energy-versus-attraction idea asserted once | Each state explained from the competition; interconversion by heating/cooling and pressure; misconception (particles do not expand or change on melting/boiling); limits (glasses, plasma) | fixed |
| 4 | Classification | Elements as atoms vs molecules not distinguished; how mixtures and compounds are separated not said | Monatomic and molecular elements (He, O₂, P₄, S₈); physical vs chemical separation; "homogeneous ≠ pure"; worked example iron + sulphur, mixture vs compound | fixed |
| 5 | Properties | Intensive/extensive defined by examples only | Reason given (doubling test; ratio of two extensive quantities is intensive); signs of a chemical change | fixed |
| 6 | SI units | Base units listed in prose; no mass vs weight, no bar/atm, no 2019 constants | tablebox of the seven base units; derived units; litre and bar; mass vs weight; full prefix list; misconception on cubing prefixes | fixed |
| 7 | Scientific notation, dimensional analysis | Stated, never used | Arithmetic rules with examples; worked example converting 0.997 g cm⁻³ to 997 kg m⁻³ | fixed |
| 8 | Density and temperature | "Worked example:" paragraph; absolute zero and why kelvin not explained | exbox (iron identified by density, s.f. reasoning); kelvin proportional to mean kinetic energy; temperature differences | fixed |
| 9 | Significant figures | Rules in one sentence; rounding not covered; calculation rule in an untitled keybox | Why one estimated digit (new scale figure); rules as a list with ambiguity of trailing zeros; titled keybox; NCERT rounding convention (round half to even); worked example with addition vs multiplication; misconception (calculator digits); limits | fixed |
| 10 | Laws of combination | Two-line bullets; no history, no reasons, no limits | Lavoisier's sealed-vessel experiments; misconception (burning log, rusting iron); remarkbox E = mc² estimate (3 × 10⁻¹² kg per 18 g of water, 2 parts in 10¹⁰); definite-proportions exbox (CuO samples); why multiple proportions implies atoms; H₂O/H₂O₂ second example | fixed |
| 11 | Gay-Lussac and Avogadro | The H₂ + Cl₂ → 2 HCl puzzle that forced the molecule idea was missing | Puzzle and Avogadro's resolution explained; misconception (volume is not conserved; only gases); Cannizzaro 1860 | fixed |
| 12 | Dalton's theory | One paragraph; postulates not linked to the laws | Numbered postulates; each law derived from them; modern modifications (subatomic particles, isotopes, isobars, nuclear change, non-stoichiometry) | fixed |
| 13 | Atomic mass | u defined without its value; relative atomic mass not defined; why carbon-12 not said | History of reference atoms; 1 u = 1.66054 × 10⁻²⁴ g; A_r; general formula Ā = ΣxᵢAᵢ; misconception (no atom has mass 35.45 u) | fixed |
| 14 | Formula mass | Why ionic compounds have no molecules not explained | Ionic lattice explained; electron mass negligible | fixed |
| 15 | Molar mass | "numerically equal" asserted | derivbox: N_A × 1 u = 1 g mol⁻¹, so M in g mol⁻¹ equals the mass in u | fixed |
| 16 | Molar volume | 22.7 used with no justification | Avogadro's law gives one molar volume for all gases; V_m = RT/p computed, borrowing pV = nRT from ch:gases; limits (real gases) | fixed |
| 17 | Mole worked examples | One "Worked examples" paragraph | Two exboxes (water: moles, molecules, atoms; CO₂: volume at STP and molecules); misconception ("one mole of oxygen"; molecular vs molar mass) | fixed |
| 18 | Empirical formula | Procedure in one sentence; non-integer ratios not handled; molar mass source not said | methodbox (5 steps with the multiply-by-2/3/4 rule); exbox Fe₂O₃ (1 : 1.50); misconception (early rounding); vapour density derived from Avogadro (M ≈ 2 × VD); limit (isomers, ch:isomerism) | fixed |
| 19 | Balancing equations | Not taught although every later section balances | Balancing by inspection; exbox propane; state symbols; coefficients read as molecules, moles and gas volumes, never masses | fixed |
| 20 | Stoichiometry | Atom conservation (POAC) used in problem types but never introduced | Paragraph introducing the principle with the FeS₂ example | fixed |
| 21 | Limiting reactant | No worked example with real amounts; identification method only in problem types | Everyday analogy; moles ÷ coefficient rule; exbox ammonia synthesis (H₂ limiting despite more moles); misconception | fixed |
| 22 | Yield and purity | Defined only | Causes of < 100 % yield (link to ch:equilibrium); exbox on purity and percentage yield with gas volume at STP | fixed |
| 23 | Concentration | Solute/solvent not defined; % w/V missing; ppm ≈ mg L⁻¹ not explained | Definitions; % w/w, % w/V, % V/V, ppm, mole fraction with reasons; exbox comparing mass % and mole fraction of one solution | fixed |
| 24 | Molarity, molality, dilution | Molarity–molality link not derived in the text; volume additivity assumed silently | exbox (making 0.400 M; 2.78 m); derivbox (m from c and d; c from mass % and d); mixing formula; limit (50 mL ethanol + 50 mL water ≈ 97 mL); dilution exbox made a flask procedure | fixed |
| 25 | Equivalent concept | Why equivalents react 1:1 asserted | derivbox (each equivalent is a mole of H⁺ or of electrons; H₂SO₄ + 2 NaOH check); exbox solved by equivalents and by moles; misconception (c₁V₁ = c₂V₂ in a titration); note that NCERT has dropped normality but JEE uses it | fixed |
| 26 | Redox preview | ON rules only; worked example as a paragraph | Oxidation/reduction defined as electron loss/gain first; exbox deriving the permanganate–oxalate equation from half-reactions, with charge check | fixed |
| 27 | Titrations | Back-titration example inline; meniscus reading not explained | exbox for chalk purity; keybox; new figure for the bookkeeping; percentage and volume strength explained | fixed |

## Figures

| # | where | problem | fix | status |
|---|---|---|---|---|
| 1 | fig:basic-three-states-matter | Liquid particles overlapped one another (centres 0.38 apart for radius 0.2); "gas" label sat higher than "solid" and "liquid"; gas arrows started at particle centres | Liquid repacked (23 particles, all centres ≥ 0.40 apart, disordered, touching); labels on a common baseline; arrows start at the surface; caption says what to notice (liquid nearly as dense as solid) | fixed |
| 2 | fig:basic-classification-matter-pure | Boxes of unequal height and misaligned rows; the separations the text describes were not shown | Uniform box sizes; dashed arrows "physical methods" (mixtures → pure substances) and "chemical change only (electrolysis of water)" (compounds → elements); He and NaCl examples; caption explains the arrows | fixed |
| 3 | fig:basic-si-prefixes-logarithmic | "City block" plotted at 10^3.5 m (about 3 km; wrong); virus at 10⁻⁸ m (typical 20–300 nm); centi, named in the text, missing | Football field at 10² m; virus at 10⁻⁷ m; grain of salt at 10^-3.5 m; centi tick and label; decade minor ticks; caption corrected | fixed |
| 4 | fig:basic-accuracy-versus-precision | Labels at different heights; dots small; target centre unmarked | Labels top-aligned; larger dots; centre marked; caption names systematic vs random error | fixed |
| 5 | fig:basic-law-multiple-proportions | **Bars not to scale and contradictory**: the 16 g oxygen bar of CO was drawn shorter than the 12 g carbon bar, and the 32 g bar equal to it; no axis; atom labels small | Redrawn to scale (0.05 cm per gram) with a mass axis, bar values, legend; molecules moved clear of the bars and the axis label | fixed |
| 6 | fig:basic-gay-lussac-s | O₂ molecules touched their neighbours and read as rows of four atoms; boxes cramped | Larger boxes, molecules spaced; caption counts molecules (4 per box, 8 H₂O) and atoms (16 H, 8 O) | fixed |
| 7 | fig:basic-mass-spectrum-chlorine | Peaks not labelled with their isotopes though the caption refers to ³⁵Cl; values inconsistent with the text; average label against the line | Isotope labels; 75.77/24.23; label moved | fixed |
| 8 | fig:basic-mole-hub-chemical | Two-headed arrows each carrying both ÷M and ×M, so direction was ambiguous; gas volume had only ×22.7 (no reverse) and no units | Redrawn with one-way arrow pairs, each with its own operation; ÷/× 22.7 L mol⁻¹; symbols m, n, N, V in the boxes; caption explains the directions | fixed |
| 9 | fig:basic-empirical-molecular-formula | Moles of H 6.7 (correct value 6.65) | Corrected | fixed |
| 10 | fig:basic-limiting-reactant-molecular | Checked: 6 H₂ + 4 O₂ → 6 H₂O + 1 O₂ correct; no overlaps | Caption adds the atom count check (12 H, 8 O) | fixed |
| 11 | fig:basic-molarity-versus-molality | The "1.000 kg of solvent" was not shown: the balance was a bare rectangle and the beaker floated above it; flask unstoppered | Balance with pan and a display reading 1.000 kg, beaker on the pan, solvent labelled; flask stopper, solute key; caption rewritten | fixed |
| 12 | fig:basic-titration-titrant-known | **"Read volume" arrow pointed half-way down the liquid column**, not at the meniscus; flask liquid stood clear of the flask walls; no tap; graduations unnumbered | Arrow to the bottom of the meniscus (drawn); liquid fills the flask cross-section; tap drawn; 0 and 50 mL marked; caption explains reading by difference | fixed |
| 13 | New: fig:basic-significant-figures-scale | Significant figures (certain + one estimated digit) had no picture | Millimetre scale read as 11.36 cm, certain and estimated digits labelled | fixed |
| 14 | New: fig:basic-back-titration | Back-titration bookkeeping only in words | Bar to scale: 30 meq added = 20 meq reacted + 10 meq left over, with the measurements that give each | fixed |
| 15 | All figures | — | Rendered at 150 dpi after every edit and checked for overlaps, clipping and text size (≥ \scriptsize); no `#` in \tikzfig files | fixed |

## Notation

| # | where | problem | fix | status |
|---|---|---|---|---|
| 1 | Molarity keybox, dilution, problem types 15, 17 | Molarity written M, clashing with molar mass M (and with the unit M) | Molarity c (unit M = mol L⁻¹, upright), [A] noted; c₁V₁ = c₂V₂; formula m = 1000c/(1000d − cM) | fixed |
| 2 | Molality | m used for molality and mass in one passage | Molality m as NCERT; mass of solvent w in the concentration section; stated explicitly | fixed |
| 3 | Pressure | P in M = mRT/PV and n = PV/RT | Lower-case p throughout | fixed |
| 4 | STP | 0 °C, 1 bar with 22.4 as exam default | STP = 273.15 K and 1 bar, V_m = 22.7 L mol⁻¹ throughout; older 22.4 L at 1 atm noted once | fixed |
| 5 | Normality and n-factor | N (normality) and n (n-factor) collided with N (number) and n (moles); flagged only after use | n-factor always written as a word in formulae (E = M/n-factor), as in ch:redox; equivalent mass E as in ch:redox; N for normality flagged at its definition | fixed |
| 6 | Average atomic mass | Ā in text but M̄ in problem types | Ā throughout; relative atomic mass A_r defined | fixed |
| 7 | Temperature | K used as a variable | T (K) and t (°C) | fixed |
| 8 | Molar volume | "V_gas, STP" | V_m defined; n = V/V_m | fixed |
| 9 | Style | Em dashes (about 40), "e.g.", "i.e.", hard-coded "Chapter 5", "Chapter 6", "Section 1.6.2"-style references, untitled boxes | Removed; \chref/\ref everywhere; every box titled | fixed |

## Coherence

| # | where | problem | fix | status |
|---|---|---|---|---|
| 1 | Every section | Sections began without saying why they come next | Each part opens with its motivation and closes into the next (laws → theory → "how heavy are atoms?" → mole → formulae → stoichiometry → concentration → equivalents) | fixed |
| 2 | Mole section | beyondbox about the mole in industry was not "beyond the syllabus" but a "why it matters" note | Converted to `connection`; airbag numbers checked | fixed |
| 3 | Problem type 6 | A `connection` box was nested inside an archetype | Moved after the archetype | fixed |
| 4 | Summary | Missing (TODO) | Nine bold-led items and "What to carry forward" with \chref links to ch:atom, ch:periodic, ch:bonding, ch:thermo, ch:equilibrium, ch:redox, ch:gases, ch:purification | fixed |
| 5 | Cross-chapter data | — | N_A, R (0.08314 L bar), atomic masses (H 1.008, C 12.01, O 16.00, Cl 35.45), KMnO₄ n-factors 5/3/1 and equivalent masses agree with ch:redox | fixed |

## Problems

| # | where | problem | fix | status |
|---|---|---|---|---|
| 1 | All 23 problem types | No \tell or \trap anywhere | Tell, Method and Trap written for every type | fixed |
| 2 | Levels | Seventeen problems had a bare "JEE"; several types out of difficulty order (7, 8, 13, 14, 20, 23) | Decided honestly (all became JEE Main; JEE Advanced kept only for the KMnO₄/KI medium problem); reordered NEET → JEE Main → JEE Advanced; prob: labels renumbered (only internal references) | fixed |
| 3 | Problem type 1 | Mixed Dulong–Petit with significant figures | Split: type 1 significant figures (three problems, one new MCQ, one new density in kg m⁻³), type 4 Dulong–Petit with the law flagged as empirical, stated without proof (3R ≈ 25 J mol⁻¹ K⁻¹) | fixed |
| 4 | Problem types 9 and 21 | Both "halogen/gravimetric estimation"; 9.2 (AgCl → %Cl) duplicated 21.2 | Merged into type 11 "Gravimetric estimation of elements"; duplicate 9.2 deleted | fixed |
| 5 | Problem types 4 and 5 | Overlapping "counting" types | Split by purpose: type 6 atoms/molecules from mass or volume (new STP volume problem), type 7 ions and electrons | fixed |
| 6 | Problem type 15 vs 17 | Molarity→molality appeared in both | Type 17 is now mass %/mole fraction/molarity (new problem: % NaOH in 2 m solution); 15.1 moved to type 18 | fixed |
| 7 | Laws of combination; dilution | No problem types | New type 2 (conservation of mass NaHCO₃ problem; multiple proportions; definite proportions) and type 19 (dilution and mixing) | fixed |
| 8 | Oleum | Only one problem | Second problem: 20 % free SO₃ → 104.5 % oleum | fixed |
| 9 | Hydrates, POAC, eudiometry | Wording ("x g of Ca(HCO₃)₂ ... for 0.5 mol"), missing NEET entry problems | Reworded; NEET problems added (CH₄ oxygen volume at STP; FeS₂ moved into POAC) | fixed |
| 10 | Practice problems | 10 problems, all routine; answer 1 had a broken nested list (item (a) inside a sub-enumerate) | 16 graded problems covering classification, s.f., units, STP volume, formulae, limiting reactant, mole fraction/molality, normality, n-factor trap, volume strength; answers same count and order, all recomputed | fixed |

No `owner` items.

## Class-10-ready enrichment of the whole main text (2026-12-09)

Owner's request: the same enhancement as Vol I ch06-ch08 (why-first openings from Class 9-10, `\inwords` glosses,
small-step derivations, "Maths toolkit" boxes, plan/table/check worked examples, misconceptions, limits, a
check-your-understanding box per section). Two writers (sections up to Dalton; masses to titration), one brief.
All existing content, labels and numbers kept; every new number recomputed in Python.

| # | where | change | status |
|---|---|---|---|
| B1 | matter, measurement | Class 9 links; states with heating curve (Figure basic-heating-curve), classification by particle size, physical versus chemical change; toolkits for scientific notation (index laws derived), dimensional analysis and significant figures (rules explained); 9 new examples | fixed |
| B2 | laws, Dalton | Each law with a particle picture (Figure basic-laws-particle-picture), example and limits; multiple-proportions method; Avogadro's diatomic argument; derivation of the laws from Dalton's postulates (Table basic-laws-postulates); Example basic-dalton-oxygen | fixed |
| B3 | masses, mole | Weighted average toolkit; counting by weighing (Figure basic-counting-by-weighing) and where analogies break; mole ladder of six conversions; why gases share a molar volume (22.7 L at STP) | fixed |
| B4 | formulae, stoichiometry | Decimal-ratio toolkit, magnetite and vapour-density examples; stoichiometry map (Figure basic-stoichiometry-map); limiting reactant with a before-change-after table; 13 new examples | fixed |
| B5 | concentration, titration | Why each concentration measure exists, comparison Table basic-concentration-units; millimole toolkit; standard solution, mixing, direct titration and 20-volume H2O2 examples | fixed |
| B6 | correctness | Rice-grain analogy: a mole of grains covers the land about 80 m deep, not "about a kilometre" | fixed |
| B7 | every section | Check-your-understanding box (4 items) | fixed |
