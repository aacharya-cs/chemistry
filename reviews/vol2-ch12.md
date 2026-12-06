# Review log: Volume II, Chapter 12, Polymers and Chemistry in Everyday Life

File: `chapters/vol2/ch12-polymers.tex`; figures `figures/vol2/poly_*.tex`. Reviewed and upgraded 2026-12-06.
Reference-only chapter: kept compact, but corrected, explained from the foundations, illustrated, and brought
to the gate.

Census (`tools/census.py`), before → after: defbox 0 → 1, reactionbox 1 → 1, mechbox 1 → 1, tablebox 0 → 3,
exbox 0 → 5, archetype 3 → 3, misconception 0 → 5, motivbox 0 → 1, figure 2 → 6, words 1983 → about 7400.
Quality gate before: FAIL (no motivbox, TODO summary, 0 worked examples, 0 misconceptions, 8 practice problems,
no Tell/Trap). After: PASS (5 worked examples, 5 misconceptions, 3 problem types, 12 practice problems,
6 figures, 8 summary items).

## Correctness

| # | where | problem | fix | status |
|---|---|---|---|---|
| C1 | syllabus note | Said the topics were "reduced in CBSE"; in fact both chapters were deleted from the NCERT Class 12 textbook and CBSE syllabus in the 2023--24 rationalisation. Said nothing about JEE Advanced, whose syllabus (revised for 2024, unchanged for 2025 and 2026) still lists polymers and chemistry in everyday life. | Rewrote as a dated `\scopebox` ("checked December 2026"): deleted from NCERT/CBSE (2023--24) and JEE Main/NEET (2024); still in JEE Advanced, with the syllabus topics listed; "check the current brochure". | fixed |
| C2 | syllabus coverage | JEE Advanced lists drug--target interaction, antifertility drugs and cellulose; the chapter had none of these (one line on targets). | Added "Drugs and how they act" (enzymes: active site, competitive and allosteric inhibition; receptors: agonists, antagonists), antifertility drugs (norethindrone, ethynylestradiol) in the drug table, cellulose and cellulose acetate/nitrate under natural and semi-synthetic polymers. | fixed |
| C3 | reactionbox, nylon-6,6 equation | Water written as \(2n\,\mathrm{H_2O}\); exactly \((2n-1)\). | Written \((2n-1)\,\mathrm{H_2O}\) with a note that it is \(\approx 2n\) for large \(n\). | fixed |
| C4 | vulcanisation | "an accelerator such as zinc oxide": ZnO is an activator, accelerators are organic compounds. | "sulphur and additives (zinc oxide and an organic accelerator)". | fixed |
| C5 | drug table | "antacids" row listed ranitidine, cimetidine and omeprazole as antacids without saying they act differently; antipyretics duplicated the analgesic row; paracetamol implied anti-inflammatory. | Row now "neutralise acid; or (acid reducers) block its secretion", with \(\mathrm{Al(OH)_3}\) and lansoprazole added; antipyretic folded into the non-narcotic analgesic row; paracetamol marked "antipyretic, not anti-inflammatory"; tranquilliser, antibiotic, antiseptic (iodoform) and disinfectant (0.2--0.4 ppm chlorine) examples aligned with NCERT. | fixed |
| C6 | Example "monomer" (new) | Polyisobutylene first drafted as "used in inner tubes"; inner tubes are butyl rubber (isobutylene with a little isoprene). | Corrected in the text. | fixed |
| C7 | HDPE | Conditions missing. | 333--343 K, 6--7 atm, densities 0.97 vs 0.92 g cm\(^{-3}\) (NCERT values). | fixed |
| C8 | numbers | All new numbers recomputed in Python (standard library): PVC \(n = 1.25\times10^5/62.50 = 2000\); nylon-6,6 \(116.21+146.14-2(18.02)=226.32\), \(n=150\), 159 g water per kg; isoprene units per S--S bridge \(95/68.12 \div (5.0/32.06/2) = 17.9\); 30% S gives 2.2; soap \(2\times(0.080/40.08)\times306.47 = 1.22\) g L\(^{-1}\); polystyrene \(1.04\times10^5/104.15 = 999\); polypropene \(8.4\times10^4/42.08 = 1996\); \(\Delta H \approx 614-2(348) = -82\) kJ mol\(^{-1}\) with the book's bond enthalpies (Vol II ch01). | Values kept as computed. | fixed |
| C9 | Teflon | New sentence first used 485 kJ mol\(^{-1}\) (C--F in \(\mathrm{CF_4}\)), which clashes with the 452 used in ch06. | Uses 452 kJ mol\(^{-1}\), consistent with \chref{ch:halo}. | fixed |

## Explanation and foundations

| # | where | problem | fix | status |
|---|---|---|---|---|
| E1 | opening | No hook; the chapter opened on the syllabus note. | Opening paragraph linking everyday materials to the reactions of Vol II; `motivbox` "What this chapter does, and what it builds on" with links to ch:bonding, ch:orgfound, ch:hydrocarbons, ch:acids, ch:amines, ch:biomolecules, ch:roadmap. | fixed |
| E2 | 12.1.1 | Polymer defined with no reason why size changes properties; repeat unit, degree of polymerisation, homo/copolymer not defined (copolymer defined only in passing in the rubber section, after use). | New section "What a polymer is, and why size matters" (London forces summed over the chain, entanglement); `defbox` for polymer, monomer, repeat unit, \(n\), homopolymer, copolymer; averages; Example `ex:poly-degree`. | fixed |
| E3 | classification | Four bare lists; no reason why branching lowers density, why H-bonds give fibres, or why thermosets cannot be remoulded. | Each class explained (packing, hydrogen bonds with link to ch:bonding, chains sliding, covalent network); misconception "thermosets melt higher". | fixed |
| E4 | addition polymerisation | Mechanism given without why alkenes polymerise, what a fish-hook means, or why \(\mathrm{CH_2{=}CHX}\) adds head to tail; "radical chain-transfer produces a branched polymer" unexplained; Ziegler--Natta unexplained. | Enthalpy argument from bond enthalpies; mechbox expanded (why benzoyl peroxide, what each electron does, combination and disproportionation, why chains are long); head-to-tail from radical stability (link to the peroxide effect); back-biting explains LDPE branches; Ziegler--Natta "stated without proof, because ..."; Example `ex:poly-monomer`; misconception "polythene is an alkene". | fixed |
| E5 | condensation | No reason why monomers must be bifunctional, or why exact 1:1 ratios and removal of water matter; no reason nylon is a strong fibre; Bakelite cross-linking chemistry not explained. | Paragraph on bifunctionality and step growth; hydrogen bonding between nylon chains (link to proteins); Bakelite via electrophilic attack of methanal at o/p of phenol (ch:alcohols), hydroxymethylphenols, three reactive positions → network; Example `ex:poly-nylon-mass`; misconception on nylon numbering. | fixed |
| E6 | rubber | No explanation of elasticity; 1,4-polymerisation of a diene assumed (it is not taught in ch05). | 1,4-addition explained through the allylic radical (link ch:electronic); elasticity as an entropy effect (link ch:thermo); gutta-percha (trans) contrast; vulcanisation: why raw rubber fails, where S bonds (allylic C--H); Example `ex:poly-sulphur`; Buna naming explained. | fixed |
| E7 | biodegradable polymers | Stated "bacteria can hydrolyse" without why ordinary plastics persist. | Enzymes cut specific bonds; all-carbon chains have none; misconception "plant-derived = biodegradable". | fixed |
| E8 | drugs | Table only; how a drug acts never explained; antacid/antihistamine distinction (H\(_2\) vs H\(_1\)) absent; aspirin's action absent. | Drug--target section; paragraph explaining antacids, H\(_2\) blockers, proton-pump inhibitor, antihistamines (H\(_1\)), aspirin (prostaglandins), antiseptic vs disinfectant; penicillin β-lactam strain explained with angles; misconception on excess \(\mathrm{NaHCO_3}\). | fixed |
| E9 | food | Aspartame's heat instability asserted; antioxidant action vague. | Aspartame: hydrolysis of its amide and ester (link ch:acids); sucralose has neither. Antioxidants: rancidity is a radical chain carried by ROO\(^\bullet\); BHT/BHA donate the phenolic H and give a hindered, resonance-stabilised radical (a termination step). Sweeteners made a `tablebox`. | fixed |
| E10 | soaps and detergents | Why water alone cannot remove grease not said; saponification written in words; micelle formation unexplained; detergents listed without how they differ. | Polar/nonpolar argument; balanced saponification of glyceryl tristearate; head and tail, critical micelle concentration, emulsion, mutual repulsion; hard-water equation and Example `ex:poly-hard-water`; head charge for each detergent type, preparation of sodium lauryl sulphate, why branched chains resist bacteria. | fixed |

## Figures

| # | where | problem | fix | status |
|---|---|---|---|---|
| F1 | fig:poly-soap-micelle-trapped | Chemistry wrong: the zig-zag tails were drawn **outside** the grease circle (from r 0.8 to 1.7 around a grease disc of r 0.75), so the tails sat in the water, contradicting the text. The key listed "Na\(^+\) ions in the surrounding water" but no Na\(^+\) was drawn. Labels floated beside the drawing with no leader lines. | Redrawn: tails run inward into a larger grease droplet, charged heads (with minus signs) sit at its surface, eight Na\(^+\) ions drawn in the water, "water" labelled, three labels with leader lines to a head, a tail and an Na\(^+\); a single stearate ion drawn with its formula. Checked at 150 dpi: no overlaps. | fixed |
| F2 | fig:poly-vulcanisation-disulphide-bridges | "S--S" labels in `\tiny` (6 pt, below the 6.5 pt minimum) sitting on the bridge lines; bridges did not meet the wavy chains; no chemistry shown although the text says the bridges form at allylic positions. | Bridges now end on the chains and are red; labels enlarged; added a chemfig panel with one cross-link between two polyisoprene chains, each S on an allylic CH (carbon counts checked: each chain segment CH\(_2\)--C(CH\(_3\))=CH--CH(S)--CH\(_2\)). Now `\figinput`. | fixed |
| F3 | (new) fig:poly-chain-architectures | Text described linear, branched and cross-linked structures with no picture. | New figure: three panels with labels and examples; label/chain overlap and a crossing branch fixed after rendering. | fixed |
| F4 | (new) fig:poly-radical-chain-steps | Mechanism had no drawing and no fish-hooks. | New chemfig scheme: homolysis of benzoyl peroxide (two fish-hooks from the O--O bond to each O), loss of CO\(_2\), phenyl radical adding to ethene (three fish-hooks: radical electron and one π electron to the new bond, one π electron to the far carbon), propagation, termination; new C--C bonds red. Arrow end points corrected over three renders. | fixed |
| F5 | (new) fig:poly-condensation-links | Condensation polymers had no structures. | New figure: nylon-6,6 and terylene monomers and bracketed repeat units with the amide and ester bond in red. First render had \((\mathrm{CH_2})_6\) misparsed by chemfig as a branch (missing atoms, bonds through text): braced and bonds lengthened; para-substituted ring checked. | fixed |
| F6 | (new) fig:poly-rubber-monomers | Isoprene and chloroprene structures and the *cis* repeat unit not drawn. | New figure: numbered dienes and bracketed *cis*-1,4 repeat units of natural rubber and neoprene (both chain CH\(_2\) groups on the same side of C2=C3). | fixed |

## Notation

| # | where | problem | fix | status |
|---|---|---|---|---|
| N1 | throughout | Three em dashes (`---`). | Removed. | fixed |
| N2 | names | "hexamethylenediamine" without the systematic name; monomers in the addition table given only as formulae. | Hexane-1,6-diamine (hexamethylenediamine), ethane-1,2-diol (ethylene glycol), 2-hydroxypropanoic (lactic) acid; IUPAC names added to the monomer column. | fixed |
| N3 | data tables | Untitled `center` tables. | Labelled `tablebox`es: tab:poly-addition (with repeat units), tab:poly-drugs, tab:poly-sweeteners; cited where used. | fixed |
| N4 | radicals, charges | Consistent with ch05: radical dots as \(^{\bullet}\) in math, charges in math. | Checked. | fixed |

## Coherence

| # | where | problem | fix | status |
|---|---|---|---|---|
| H1 | structure | No transitions between sections; the everyday-life part had no introduction. | Each section now opens with the question it answers; short bridge paragraph into Part 2. | fixed |
| H2 | summary | `TODO(upgrade)`; no summary. | Eight bold-led items and "What to carry forward" with \chref links. | fixed |
| H3 | consistency with other chapters | Checked against ch05 (polymerisation paragraph, radical mechanism format), ch06 (C--F 452), ch09 (saponification), ch11 (peptide bond), ch01 (bond enthalpies 614/348). | No contradictions remain. | fixed |
| H4 | duplication | Copolymer definition appeared after Buna-S/N were named. | Defined once in the defbox. | fixed |

## Problems

| # | where | problem | fix | status |
|---|---|---|---|---|
| P1 | all problem types | No `\tell` or `\trap`; method of type 2 was a list of facts. | Tell, Method and Trap written for all three; type 2 retitled "Structure and properties" with a reasoning method. | fixed |
| P2 | levels | No JEE Advanced problems, although JEE Advanced is the one examination that still lists the chapter. | Added prob:poly-1-3 (degree of polymerisation, head-to-tail), prob:poly-2-3 (cross-link density, nylon vs polythene), prob:poly-3-4 (H\(_1\) vs H\(_2\) antagonists). Levels in order. | fixed |
| P3 | solutions | MCQ solutions gave the letter only. | Each states letter and reason. | fixed |
| P4 | practice | 8 problems (gate minimum 10); no numerical problem. | 12 problems, including a radical mechanism, bifunctionality, a degree-of-polymerisation calculation (recomputed) and biodegradability; answers in the same order. | fixed |

## For the owner

| # | where | problem | recommendation | status |
|---|---|---|---|---|
| O1 | CLAUDE.md, `tools/quality-rubric.md` (A14), `chapters/vol2/opening.tex` | These call the chapter "reference only" because it left JEE Main and NEET, which is true, but JEE Advanced (2024--2026 syllabi) still lists polymers and chemistry in everyday life. | Add "but still in the JEE Advanced syllabus" wherever the status is described (the chapter's own note now says so). Consider whether the chapter should stay "reference only" or be treated as JEE Advanced content; if the latter, a later pass could add more JEE Advanced problems. | owner |
| O2 | Vol I, ch04 bonding | London (dispersion) forces are used in Vol II (ch01, ch02, ch05, ch06, here) but Vol I never defines them; ch04 only mentions "dispersion forces" in passing. This chapter defines them briefly. | Add a short defined treatment of van der Waals/London forces to Vol I ch04 (or ch08) so Vol II can link to it. | owner |
| O3 | `chapters/vol2/ch07-alcohols.tex` (another agent's file) | For a while (around 07:34) `ch07-alcohols.tex` held the upgraded **Vol I equilibrium** chapter (`\ncertchapter{6}{Equilibrium}\chlabel{ch:equilibrium}`), so `ch:alcohols` was undefined and `ch:equilibrium` duplicated; the file was later restored by its owner, and this chapter's gate passes again. Not edited here. | Check that `reviews/vol1-ch06.md` and `chapters/vol1/ch06-equilibrium.tex` hold the intended equilibrium upgrade (it may have been written to the wrong path and lost), and diff ch07 against git. | owner |
