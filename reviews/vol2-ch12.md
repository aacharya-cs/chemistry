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
| O1 | CLAUDE.md, `tools/quality-rubric.md` (A14), `chapters/vol2/opening.tex` | These call the chapter "reference only" because it left JEE Main and NEET, which is true, but JEE Advanced (2024--2026 syllabi) still lists polymers and chemistry in everyday life. | Add "but still in the JEE Advanced syllabus" wherever the status is described (the chapter's own note now says so). Consider whether the chapter should stay "reference only" or be treated as JEE Advanced content; if the latter, a later pass could add more JEE Advanced problems. Resolved 2026-12-11: CLAUDE.md (owner decision 2026-12-06), rubric item 14, vol2 opening and the chapter scopebox all call it full JEE Advanced content, not in JEE Main/NEET. | fixed (already resolved) |
| O2 | Vol I, ch04 bonding | London (dispersion) forces are used in Vol II (ch01, ch02, ch05, ch06, here) but Vol I never defines them; ch04 only mentions "dispersion forces" in passing. This chapter defines them briefly. | Add a short defined treatment of van der Waals/London forces to Vol I ch04 (or ch08) so Vol II can link to it. Resolved 2026-12-11: Vol I ch04 now has a defbox "London (dispersion) forces" with worked example and misconception; Vol I ch08 has sec:gas-intermolecular-forces. | fixed (already resolved) |
| O3 | `chapters/vol2/ch07-alcohols.tex` (another agent's file) | For a while (around 07:34) `ch07-alcohols.tex` held the upgraded **Vol I equilibrium** chapter (`\ncertchapter{6}{Equilibrium}\chlabel{ch:equilibrium}`), so `ch:alcohols` was undefined and `ch:equilibrium` duplicated; the file was later restored by its owner, and this chapter's gate passes again. Not edited here. | Check that `reviews/vol1-ch06.md` and `chapters/vol1/ch06-equilibrium.tex` hold the intended equilibrium upgrade (it may have been written to the wrong path and lost), and diff ch07 against git. Resolved 2026-12-11: ch07-alcohols.tex holds the alcohols chapter; ch:equilibrium is defined once, in chapters/vol1/ch06-equilibrium.tex (the upgraded chapter, log reviews/vol1-ch06.md). | fixed (already resolved) |

## JEE Advanced expansion (2026-12-06)

Owner's decision (2026-12-06): because the JEE Advanced 2026 syllabus still lists polymers and chemistry in everyday
life, the chapter becomes full JEE Advanced content (resolves O1 above for this chapter). Syllabus verified from the
official PDF, jeeadv.ac.in/documents/jee-advanced-2026-syllabus.pdf (creation date 11 December 2025; "Note: The
syllabus for JEE Advanced 2026 remains the same as JEE Advanced 2025"). Wording, quoted in the scopebox:
*Polymers*: "Types of polymerization (addition, condensation); Homo and copolymers; Natural rubber; Cellulose; Nylon;
Teflon; Bakelite; PVC; Bio-degradable polymers; Applications of polymers." *Chemistry in Everyday Life*:
"Drug-target interaction; Therapeutic action, and examples (excluding structures), of antacids, antihistamines,
tranquilizers, analgesics, antimicrobials, and antifertility drugs; Artificial sweeteners (names only); Soaps,
detergents, and cleansing action." Average molar masses, mechanisms and the older-syllabus polymers are not named;
the scopebox says they are included because questions on these headings assume them.

Census (`tools/census.py`), before → after: defbox 1 → 2, tablebox 3 → 6, derivbox 0 → 2, exbox 5 → 9,
archetype 3 → 6 (problems in them 10 → 25), misconception 5 → 9, figure 6 → 11 (tikz 2 → 6), words 7414 → 13289.
Gate: PASS before and after (after: 9 worked examples, 9 misconceptions, 6 problem types, 21 practice problems,
11 figures, 11 summary items). Build: 0 errors, 0 overfull boxes; stylecheck 0 issues.

### Coverage and explanation

| # | where | problem | fix | status |
|---|---|---|---|---|
| J1 | scopebox; `opening.tex` map row and "The Examinations" | Described the chapter as kept for JEE Advanced candidates; opening still said "rationalisation of 2022--23" (the NCERT list is 2022, reprints 2023--24). | Scopebox now says the chapter is examined in JEE Advanced and not in JEE Main or NEET (checked December 2026) and quotes the syllabus. Opening: ch12 row lists the new content, "examined in JEE Advanced only"; the examinations paragraph matches the scopebox dates. | fixed |
| J2 | sec:poly-classification | Cellulose (named in the syllabus) only mentioned in passing; chain/step growth not introduced. | Cellulose paragraph (β-1,4 links, hydrogen-bonded fibres, why it neither melts nor dissolves, acetate and nitrate esters as re-engineered intermolecular forces); chain growth versus step growth introduced as a second classification. | fixed |
| J3 | sec:poly-addition-polymerisation | No kinetic chain length, no effect of termination mode on chain length or end groups, no chain transfer, no ionic chain growth. | Paragraph on kinetic chain length, combination vs disproportionation, chain transfer; Example ex:poly-end-group (0.040% Br, two Br per chain, M = 4.0e5, n = 3.8e3, kinetic chain 1.9e3); cationic (2-methylpropene, BF3/H2O) and anionic (acrylonitrile, styrene) chain growth from intermediate stability; misconception on combination vs disproportionation. | fixed |
| J4 | sec:poly-condensation-polymers | Bakelite: no two-stage (Novolac/curing) explanation, no stoichiometry; melamine structure not described; no table of condensation polymers with repeat units. | Novolac (acid, less than one methanal per phenol) then curing; maximum phenol:methanal 2:3; melamine C3H6N6 and its -NH-CH2-NH- network; tab:poly-condensation (monomers, repeat units, uses). | fixed |
| J5 | new sec:poly-molar-mass | Number- and mass-average molar masses absent. | Motivation (what each measurement counts); defbox; derivbox deriving both averages and Mw = Mn + σ²/Mn ≥ Mn; PDI (protein 1, step growth about 2, stated without proof); how measured; Example ex:poly-averages (equal numbers 2.0e4/2.5e4/1.25; equal masses 1.5e4/2.0e4/1.33); misconception: 1% styrene in 1.0e5 polystyrene drops Mn to 9.4e3, Mw 9.9e4. | fixed |
| J6 | new sec:poly-step-chain | Step growth asserted, never quantified. | Flask-halfway comparison; tab:poly-step-chain; derivbox Carothers equation X̄n = 1/(1−φ) and the stoichiometric-imbalance result [N(NH2)+N(COOH)]/[N(NH2)−N(COOH)] (199 for a 1% excess), derived by counting molecules; nylon salt; Example ex:poly-carothers (Mn 3.4e4 needs φ = 0.9967; φ = 0.99 gives 1.1e4); misconception "90% reacted = 90% polymer". Extent of reaction written φ, not Carothers' p, because p is pressure book-wide; averages written M̄n, M̄w, X̄n with upright subscripts so they are not confused with n. | fixed |
| J7 | new sec:poly-copolymers | Copolymer defined but types and composition absent. | Why copolymerise; random, alternating, block, graft with examples (Buna-S/N, nylon-6,6, SBS, HIPS); exam note on nylon-6,6 as copolymer; Buna-S units and 1:1 repeat unit; Example ex:poly-copolymer-composition (25% styrene by mass: ratio 5.8:1, mole fraction 0.148). | fixed |
| J8 | sec:poly-rubber, sec:poly-biodegradable-polymers | Repeat units of synthetic rubbers, PHBV, nylon-2-nylon-6 and PLA not given. | tab:poly-rubbers (natural, neoprene, Buna-S, Buna-N: monomers, units, uses; why Buna rubbers vulcanise); repeat units of PHBV, nylon-2-nylon-6 (displayed), PLA. | fixed |
| J9 | sec:poly-drugs-medicines | No classification of drugs (pharmacological effect, action, structure, target); tranquilliser and antimicrobial actions not explained; competitive vs allosteric distinction not tied to substrate concentration. | Four classifications with the reason for each; competitive inhibition reversible by excess substrate; tranquillisers (noradrenaline, iproniazid/phenelzine as enzyme inhibitors; equanil; barbiturates); antimicrobials (salvarsan, prontosil/sulphanilamide, broad vs narrow spectrum and why); antifertility drugs; misconception "antibiotics cure a cold". Structures of drugs and sweeteners kept out, as the syllabus excludes them. | fixed |
| J10 | Summary | No molar mass, step/chain or copolymer items. | Three new items (molar mass, chain vs step growth, copolymers); addition-polymerisation and drugs items extended; "What to carry forward" links the averages to ch:basic. | fixed |

### Figures (audited at 150 dpi)

| # | where | problem | fix | status |
|---|---|---|---|---|
| JF1 | fig:poly-condensation-links | Condition and caption lines in `\scriptsize` carrying subscripts ($-$H$_2$O, NH$_2$, COOH): below the 6.5 pt floor. | Lines in `\footnotesize` with plain words ("water lost", "amine end", "acid end"); long line split. | fixed |
| JF2 | fig:poly-soap-micelle-trapped | Na$^+$ labels in `\scriptsize` (superscript below floor); right-hand labels with subscripts in `\footnotesize`; after enlarging, the lower leader line touched an Na$^+$ label. | Na$^+$ and subscripted labels `\small`; leader moved. The minus signs inside the head discs stay `\scriptsize` (glyphs in a symbol, not text). | fixed |
| JF3 | fig:poly-radical-chain-steps, fig:poly-vulcanisation-disulphide-bridges | "heat" and the cross-link caption line in `\scriptsize`. | `\footnotesize`. Otherwise checked: two fish-hooks from the O--O bond, three for the addition to C=C, red new bonds; S on allylic CH in each chain. | fixed |
| JF4 | fig:poly-chain-architectures, fig:poly-rubber-monomers | Checked: labels legible, cis repeat units correct (both chain CH2 on the same side), Cl at C2 of chloroprene. | none needed | fixed |
| JF5 | (new) fig:poly-bakelite-crosslinking | Bakelite network described, never drawn. | chemfig: phenol + methanal → o- and p-hydroxymethylphenol; Novolac (CH2 bridges ortho to OH, red); a ring bridged at 2, 4 and 6 (CH2–Ar). First render put the "para" CH2OH meta to OH and crowded the arrow; fixed and re-rendered; CH2–Ar bonds lengthened after they rendered as dots. | fixed |
| JF6 | (new) fig:poly-step-chain-growth | Requested chain- vs step-growth molar-mass plot. | pgfplots, log axis: X̄n = 1/(1−φ) with points at 0.90 (10) and 0.99 (100); chain growth a high horizontal line. Step-growth label first overlapped the curve; moved. | fixed |
| JF7 | (new) fig:poly-molar-mass-distribution | Averages had no picture. | Mass distribution M e^(−M/M̄n) with M̄n and M̄w = 2M̄n marked (clip off so the labels show). | fixed |
| JF8 | (new) fig:poly-copolymer-types | Copolymer types not drawn. | Random, alternating, block and graft bead chains with key; graft branches drawn downward to clear the block row. | fixed |
| JF9 | (new) fig:poly-enzyme-inhibition | Drug--target interaction not drawn. | Substrate in active site; competitive inhibitor in the site; allosteric inhibitor distorting it. Panel captions overlapped at first; panels respaced. | fixed |
| JF10 | `tools/chapter.sh` (not edited) | The two-pass single-chapter build leaves the `\polymerdelim` brackets out of fig:poly-condensation-links and fig:poly-rubber-monomers now that the chapter is longer (positions settle only on a third pass). A three-pass build of the same chapter shows them correctly; the full-book `latexmk` build runs to convergence. | Recommend a third pdflatex pass in `tools/chapter.sh`. Resolved 2026-12-11: tools/chapter.sh now runs pdflatex three times. | fixed (already resolved) |

### Problems

| # | where | problem | fix | status |
|---|---|---|---|---|
| JP1 | Problem Types | Three types; no mechanism, molar-mass or copolymer problems. | Six types: monomers/repeat units (added prob:poly-1-4: nylon-6,10, neoprene and PHBV from repeat units); chain-growth mechanism (new, 3 problems: phenyl radical, cationic 2-methylpropene, kinetic chain length 1500 → M̄n 3.13e5 by combination, 1.56e5 by disproportionation, head-to-head link); degree of polymerisation and average molar mass (new, 6: Mw ≥ Mn, φ = 0.95 → 20, 30/40/30% → 3.6e4, 4.33e4, 1.20; nylon-6 φ = 0.995; 10 g + 10 g mixture 1.82e4/5.5e4/3.0 and 1.25 g to halve Mn; 1.01:1.00 diamine:diacid → X̄n 201, M̄n 2.3e4); copolymer composition (new, 3: Buna-N 7.0% N → 26.5% AN, ratio 2.7; nylon-2-nylon-6 repeat 170.21, 16.5% N, 200 units); structure and properties (added prob:poly-5-4: Bakelite 1.5 methanal per phenol, 9.41 g phenol → 11.21 g Bakelite with 4.50 g methanal); drugs (added prob:poly-6-5: competitive vs allosteric, iproniazid). Old types 2 and 3 renumbered 5 and 6 (labels prob:poly-5-*, prob:poly-6-*; no references elsewhere in the book). Levels NEET, JEE Main, JEE Advanced in order in every type. | fixed |
| JP2 | Practice Problems | 12 problems, one numerical. | 21 problems, answers in the same order; new: ionic mechanisms, φ for X̄n = 50 (0.98), averages for 2.0e4/8.0e4 chains (equal numbers 5.0e4/6.8e4/1.36; equal masses 3.2e4/5.0e4/1.56), terylene (n = 200, 188 g water per kg), PHBV 20% HV units → 22.5% by mass, copolymer types, Novolac vs Bakelite, antibiotics and colds, Mg$^{2+}$ hard water (0.61 g stearate per litre). | fixed |
| JP3 | numbers | Every new number recomputed in Python (standard library, atomic masses C 12.011, H 1.008, N 14.007, O 15.999, Br 79.904). One slip caught: the 4-bromophenyl end group was first written 155.0; C6H4Br is 156.0 (end groups 312 g mol⁻¹), conclusion unchanged. | Corrected. | fixed |
| JO1 | CLAUDE.md line 13, `tools/quality-rubric.md` A14 | Still describe the chapter as "scope under the owner's review" / topics that left NCERT and JEE Main (outside this pass's remit). | Recommend: CLAUDE.md "polymers and everyday chemistry (examined in JEE Advanced only)"; rubric A14 add "and the chapter covers them at JEE Advanced depth". Resolved 2026-12-11: CLAUDE.md says "full JEE Advanced content, owner's decision 2026-12-06"; rubric item 14 says it is written as full JEE Advanced content. | fixed (already resolved) |

## Class-10-ready enrichment of the whole main text (2026-12-09)

Same brief as Vol I ch01. Two writers. All existing content, labels and numbers kept; every new number recomputed.

| # | where | change | status |
|---|---|---|---|
| Y1 | polymers | Why size matters; classification reasons; addition energetics and heat example; radical counting; properties from repeat units (ideabox); functionality (Figure poly-functionality); amide-link mechanism; monomer-finding method subsection; weighted-average toolkit and Mn/Mw table example; Carothers table and imbalance example; rubber entropy (Figure poly-rubber-entropy) | fixed |
| Y2 | everyday life | Reordered from Class 10: soaps first, then drugs, then food (motivbox updated); saponification masses; micelles from the hydrophobic effect (Figure poly-micelle-formation); scum as Ksp vs Qsp; competitive inhibition by Le Chatelier, sulpha drugs (Figure poly-sulpha-paba); antacid example; benzoate pH toolkit and example | fixed |
| Y3 | every section | Check-your-understanding box | fixed |
