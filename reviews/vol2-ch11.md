# Review log: Volume II, Chapter 11, Biomolecules

File `chapters/vol2/ch11-biomolecules.tex`; figures `figures/vol2/bio_*.tex`. Review and upgrade pass,
2026-12-06. Numbers were recomputed in Python (standard library). Figure drawings with sugar rings, base
pairs and the enzyme profile were generated from computed coordinates, rendered at 150 dpi and inspected.

Census before: defbox 0, ideabox 0, methodbox 0, tablebox 0, derivbox 0, exbox 0, archetype 8,
misconception 0, motivbox 0, figures 5, words 3408.
Census after: defbox 3, ideabox 1, methodbox 1, tablebox 4, derivbox 1, exbox 7, archetype 8,
misconception 9, motivbox 1, figures 14, words 11016.
Gate: `python3 tools/qualitygate.py chapters/vol2/ch11-biomolecules.tex` PASS after a fresh build (0 errors,
0 overfull boxes); stylecheck 0 issues.

## Correctness

| # | where | problem | fix | status |
|---|---|---|---|---|
| C1 | Fig. glucose (old `bio_glucose_open_chain`) caption | Caption described the β anomer ("in the β anomer it is on the same face") but only α was drawn | New figure `bio_glucose_anomers` draws α ⇌ open chain ⇌ β; every OH checked: C2 down, C3 up, C4 down, C6 up; anomeric OH down (α) / up (β) | fixed |
| C2 | Mutarotation numbers | Checked: x = (52.7 − 18.7)/(112 − 18.7) = 34.0/93.3 = 0.364, so 36.4% α, 63.6% β; text "36%/64%" correct, but the averaging was asserted, not justified | Worked example added stating why rotation is additive and why mass fraction = mole fraction (same molar mass) | fixed |
| C3 | Invert sugar | "about −20°" unexplained; checked (52.7 − 92.4)/2 = −19.85°; NCERT's +52.5° for glucose gives −19.95° | Worked example with equal-mass weighting; note on NCERT's +52.5° (same answer to 2 s.f.). Fructose −92.4° and sucrose +66.5° agree with ch02 (grep: only other occurrence of 66.5 is ch02 line 440; −92.4 occurs only here) | fixed |
| C4 | Fructose | No statement that fructose is a reducing sugar although it is a ketone (common exam trap); its ring formation was stated only in words | Misconception box (enediol isomerisation in base); Fischer projection and α/β furanose Haworths drawn (`bio_fructose_furanose`); note that free fructose is mostly pyranose but furanose in sucrose | fixed |
| C5 | Reducing sugars, §Classification | Defined as "disaccharides in which the hemiacetal carbon of at least one unit is free" with no reason why; Le Chatelier argument (0.02% open chain still reacts completely) missing | New subsection "Reducing and non-reducing sugars" with ideabox; links to ch08 tests and Vol I equilibrium | fixed |
| C6 | Glucose evidence table | "five OH on different carbons (glucose is stable)" unexplained; saccharic acid reasoning incomplete (gluconic acid also gives it) | Table rebuilt as labelled tablebox with a "why" column; reduction to sorbitol and glycoside formation added (JEE Advanced syllabus: reduction, glycoside formation) | fixed |
| C7 | Zwitterions | Proton transfer asserted with no reason | p\(K_a\) argument (COOH 2.3 vs NH₃⁺ 9.6, factor 10⁷), links to ch09, ch10, Vol I equilibrium | fixed |
| C8 | Isoelectric point | Only "pI of glycine ≈ 6.0" in a caption; no definition or method | defbox, derivbox pI = ½(pKa1 + pKa2) from Ka1·Ka2 = [H⁺]² at [C] = [A]; glycine 5.97, alanine 6.02, aspartic acid 2.77 recomputed; worked example of glycine at pH 2.0 (69% cation), 7.4, 11 | fixed |
| C9 | Protein structure | Fibrous/globular examples fine; native state, salt-bridge chemistry and sickle-cell mechanism not explained | Expanded; α-helix (i → i+4) and β-sheet examples (keratin, silk) added | fixed |
| C10 | Practice answer 8 / Problem 7-2 | Checked: 18% G → C 18%, A = T = 32%; 30% A → T 30, G = C 20 | none needed | fixed |
| C11 | Hormones | Thin list | Classes with functions (glucocorticoids, mineralocorticoids, thyroxine/goitre, insulin–glucagon pair) per NEET "hormones: general introduction" | fixed |
| C12 | Opening | "Its content is tested in NEET (Unit 19) and JEE Main": unit numbers change yearly and were unverified | Removed the unit number | fixed |

## Explanation and foundations

| # | where | problem | fix | status |
|---|---|---|---|---|
| E1 | Opening | No "What this chapter does" motivbox | Added, with links back to ch02, ch08, ch09, ch10 and Vol I ch04, ch06, and forward to ch12, ch13 | fixed |
| E2 | §Classification | No definition box; "hydrates of carbon" debunked in one clause | defbox; worked example (classifying five sugars); misconception box on Cx(H2O)y | fixed |
| E3 | §Glucose open chain | No preparation of glucose (NCERT); D-(+) explained only as "OH on C5 right" | Preparation from sucrose and starch; D vs (+) separated, with misconception box on D/L vs (+)/(−); epimers defined (galactose C4, mannose C2) | fixed |
| E4 | §Cyclic structure | Failures listed without saying what each implies; why C5–OH and a six-membered ring not explained; anomer undefined | Each failure tied to "aldehyde mostly absent but regenerable = hemiacetal"; ring size from chair (ch02); defbox for anomeric carbon and anomers; methodbox Fischer → Haworth; misconception (anomers are not enantiomers; mutarotation is not racemisation); limits of the Haworth model stated | fixed |
| E5 | §Disaccharides | Glycosidic link defined but naming (α-1,4) not explained; no structures | Naming explained; tablebox; Haworth figure of maltose, lactose, sucrose; misconception on why sucrose is non-reducing | fixed |
| E6 | §Polysaccharides | Why β makes straight chains and α helices stated briefly | Expanded; iodine test mechanism; glycogen branching ↔ rapid release; figure added | fixed |
| E7 | §Amino acids | No table of the 20 amino acids, no classification neutral/acidic/basic | tablebox of all 20 (symbol, side chain, class, essential); classification text | fixed |
| E8 | §Peptides | Planarity only in a caption | Text paragraph with bond lengths (C–N 132 pm vs 147 and 127 pm); worked example (Gly-Ala vs Ala-Gly, n − 1 bonds, 3! sequences, molar mass 146.14) | fixed |
| E9 | Denaturation | Mechanism of each denaturant not given; confusion with hydrolysis not addressed | Own subsection: energies of weak vs covalent bonds, what each agent does, reversibility; misconception box | fixed |
| E10 | Enzymes | Only a connection box | Own subsection: naming, active site, E + S ⇌ ES → E + P, lock-and-key/induced fit, lower Eₐ (figure), specificity, temperature/pH optima; kinetics deferred to the planned Class 12 volume | fixed |
| E11 | Nucleic acids | Primes, purine/pyrimidine, why A–T two and G–C three H-bonds unexplained | Donor/acceptor explanation, purine + pyrimidine constant width, antiparallel 5′/3′; worked example (100 bp, 30% A → 240 H-bonds); Chargaff misconception; DNA fingerprinting (NCERT) | fixed |
| E12 | Vitamins | Fat/water solubility not explained by structure; "most cannot be made" unqualified | Structural explanation (like dissolves like; vitamin C four OH); misconception box (vitamin D in skin, K/B from gut bacteria) | fixed |

## Figures

| # | where | problem | fix | status |
|---|---|---|---|---|
| F1 | Old `bio_glucose_open_chain` (Haworth) | C4's upper H collided with the C5 numeral; C2/C3 inner labels crowded; numerals in `\tiny` (< 6.5 pt); β anomer missing though captioned; Fischer had no carbon numbers | Replaced by `bio_fischer_sugars` (D-glyceraldehyde, D-glucose, D-fructose Fischer, numbered, reference OH red) and `bio_glucose_anomers` (enlarged rings, scriptsize numerals); old file deleted | fixed |
| F2 | `bio_mutarotation_glucose_both` | "equilibrium +52.7°" label sat on the red curve; y-axis not labelled [α]_D; 36/64 composition not shown | Ticks at +18.7, +52.7, +112; label moved clear of curves with the composition | fixed |
| F3 | `bio_amino_acid_acidic` | N⁺–C bond squashed ("H₃N⁺·CH"); captions under structures misaligned (fixed `\hspace`); net charges and pH ranges missing | Redrawn with `\chemname`, explicit charges, net charge and pH < pI / = pI / > pI under each form | fixed |
| F4 | `bio_dipeptide_because_nitrogen` | Only the product; caption's resonance/planarity claim not drawn | Replaced by `bio_peptide_bond`: Gly + Ala → Gly-Ala + H₂O, plus the two resonance structures with lone pairs and charges (first attempt printed Cα as "Cff" because of Greek in `\mathrm`; fixed with `\mathnormal`) | fixed |
| F5 | `bio_schematic_dna_double` | Labels "A=T"/"G≡C" used bond symbols for hydrogen bonds; letters overlapped the rungs and the strands at crossings; no 5′/3′ ends shown | Redrawn: rungs only where the pair is visible, letters in white boxes, dotted H-bond gap, 5′/3′ ends on both strands, legend text | fixed |
| F6 | Missing figures | No drawings of fructose ring, disaccharides, polysaccharide linkage, L-amino acids, protein structure levels, enzyme energy profile, nucleotide chain, base pairs | New: `bio_fructose_furanose`, `bio_disaccharides` (maltose α-1,4; lactose β-1,4 with turned-over glucose; sucrose α1–β2, every substituent checked), `bio_polysaccharides`, `bio_l_amino_acid`, `bio_protein_levels`, `bio_enzyme_profile` (curves computed, no spline overshoot), `bio_nucleotide_chain`, `bio_base_pairs` (Kekulé structures of A, T, G, C with valences checked; A···T two, G···C three H-bonds) | fixed |
| F7 | All figures | Overfull box from disaccharide notes (2.7 pt) and protein-levels draft (108 pt) | Widths reduced; build has 0 overfull boxes | fixed |
| F8 | Vitamin table | 47 pt overfull | Rebuilt as tablebox with p-columns | fixed |

## Notation

| # | where | problem | fix | status |
|---|---|---|---|---|
| N1 | Throughout | Em dashes (`---`) in opening, classification, mutarotation, connection boxes, enzymes, nucleic acids | Replaced by commas, colons, parentheses | fixed |
| N2 | Fructose | `[\alpha]_D` with italic D | `[\alpha]_\mathrm{D}` throughout | fixed |
| N3 | §Glucose | Hard-coded "Figure 11.1" | `Figure~\ref{fig:bio-fischer-sugars}`; all 14 figures cited by `\ref` | fixed |
| N4 | Problems | Arrows typed as Unicode →, "≈ 6", A=T, G≡C for base pairs | `\(\to\)`, values given, A\(\cdots\)T, G\(\cdots\)C | fixed |
| N5 | D/L | D and L upright everywhere (checked) | none needed | fixed |

## Coherence

| # | where | problem | fix | status |
|---|---|---|---|---|
| H1 | Section openings | Sections began without saying why they come next | Linking sentences at the start of each part and subsection (carbohydrates → proteins → nucleic acids) | fixed |
| H2 | Data tables | Two untitled `center` tables | Labelled, cited tableboxes (glucose evidence, disaccharides, amino acids, vitamins) | fixed |
| H3 | Summary | Empty (`TODO(upgrade)`) | Nine bold-led items and "What to carry forward" with `\chref` links | fixed |
| H4 | Ending | Hormones paragraph ended abruptly | Ends by returning to glucose regulation (insulin/glucagon) | fixed |
| H5 | Cross-chapter data | Sucrose +66.5° matches ch02; ethanoic acid p\(K_a\) 4.76 matches ch09 | none needed | fixed |

## Problems

| # | where | problem | fix | status |
|---|---|---|---|---|
| P1 | All 8 problem types | No `\tell` or `\trap` | Added to each | fixed |
| P2 | Problem types 1, 2, 3, 5, 6, 7 | No JEE Advanced problems | Added: galactaric (meso) vs glucaric acid; % α from +60.2° (44.5%); which sugars reduce and mutarotate; pI of aspartic acid 2.77; 27 tripeptides and M(Gly-Ala-Val) = 245.27; 50 bp with 130 H-bonds → 30 G···C, 20% T (all recomputed) | fixed |
| P3 | Solutions | Several bare letters | Reasons added to every multiple-choice solution | fixed |
| P4 | Practice problems | Only 8 (gate minimum 10) | 12 problems with answers in the same order (new: Haworth of β-glucose, rotation of 80:20 mixture = +93.3°, pI of alanine 6.02, egg denaturation vs hydrolysis, vitamin solubility) | fixed |

No `owner` items.

## Class-10-ready enrichment of the whole main text (2026-12-09)

Same brief as Vol I ch01. One writer. All existing content, labels and numbers kept; every new number recomputed.

| # | where | change | status |
|---|---|---|---|
| I1 | carbohydrates | Glucose evidence clue by clue, formula and acetyl-count examples; ring-closure mechanism (Figure bio-ring-closure), why six-membered, Fischer-to-Haworth rules, anomers; galactose Haworth example; fructose enediol; reducing sugars by Le Chatelier; disaccharide mass and amylose examples | fixed |
| I2 | proteins | Zwitterion extent derived (K about 2e7), pI derivation and lysine example, glycine percentage table; planar peptide in four steps; hydrophobic effect by entropy; denaturation versus hydrolysis; enzyme optima | fixed |
| I3 | nucleic acids, vitamins, hormones | N-glycosidic and phosphate links; base-pair donor/acceptor patterns, complementary-strand example; codon count; vitamin solubility | fixed |
| I4 | correctness | Hydrogen-bond energy 10–40 kJ/mol (matches Vol I ch04, was 5–30); amide C–N harmonised to 133 pm across ch03, ch09 and ch11 (ch03's check that 136 pm is "nearer the single bond" was also arithmetically wrong; rewritten) | fixed |
| I5 | every section | Check-your-understanding box | fixed |
