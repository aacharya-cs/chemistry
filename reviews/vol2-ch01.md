# Review log: Volume II, Chapter 1, Foundations: Carbon, Structure and Names

File: `chapters/vol2/ch01-foundations.tex`; figures `figures/vol2/found_*.tex`. Reviewed and upgraded
2026-12-06. Every figure rendered at 150 dpi before and after its fix. Numbers recomputed in Python
(standard library): alkane isomer counts (Pólya enumeration: 2, 75, 366 319), sum of carbon's first four
ionisation enthalpies (14 282 kJ/mol), boiling-point increments, π-bond enthalpy (614 - 348 = 266), every
DoU, every σ/π count, every molar mass, and the locant sets of every benzene example (brute force over all
starting positions and directions).

Census row (`tools/census.py`), before -> after: keybox 2->2, ideabox 3->3 (one ideabox retitled, one
added, one merged), methodbox 0->2, tablebox 0->5, derivbox 0->2, exbox 5->12, archetype 12->12,
beyondbox 2->2, misconception 3->9, motivbox 0->1, figures 15->16, words 6903->12 344. Quality gate: FAIL (41 reasons) -> PASS.

## Correctness

| # | where | problem | fix | status |
|---|---|---|---|---|
| C1 | Fig. positional-prefixes-benzene | The panel labelled "1,4-dichlorobenzene" was drawn with the two Cl atoms *meta* (ring vertices 1 and 5). | Redrawn with Cl on vertices 1 and 4; labels give the o-/m-/p- names in full. | fixed |
| C2 | Fig. common-ring-systems | Pyridine had no N (the N was placed after the ring closed, so it was never drawn); furan and thiophene were drawn with a C=O / C=S double bond to the heteroatom (Kekulé pattern started at the wrong vertex); pyrrole's ring was not closed. | All four redrawn with correct Kekulé structures (heteroatom single-bonded to two carbons, N--H on pyrrole, N in pyridine ring); tetrahydrofuran added for the alicyclic heterocycle. | fixed |
| C3 | Fig. monosubstituted-benzenes, caption | `\ce{C6H5-}` printed phenyl and benzyl as *anions* (C6H5 with a superscript minus). | Written as `\mathrm{C_6H_5{-}}`; caption also states the ring H count. | fixed |
| C4 | Wöhler equation | `\ce{->[\Delta]}` printed a black box instead of Δ; ammonium cyanate written NH4CNO. | Equation rewritten as NH4OCN -> NH2CONH2 with "heat"; same formula CH4N2O stated and linked to isomerism. | fixed |
| C5 | Degrees of carbon | "Methane ... by convention treated with the primary class" contradicts Ch. 6, which lists methyl separately (CH3 > 1° > 2° > 3°). | Methyl carbon (bonded to no carbon) described as its own class, "an extreme primary carbon", with a link to the halo chapter. | fixed |
| C6 | Functional-group seniority text | "Groups with more bonds from carbon to oxygen rank higher" is false for nitrile (above aldehyde, no O). | Re-explained as oxidation level = number of bonds from that carbon to O or N (3: acids and derivatives, nitriles; 2: aldehydes, ketones; 1: alcohols, amines); order within a level stated as convention. | fixed |
| C7 | Archetype 9 method; Fig. seniority | "... amine > alkene > alkyne" presented C=C/C≡C as principal groups. | Footnote on figure and method text: not principal groups, expressed by -ene/-yne and numbered after the principal group. | fixed |
| C8 | Key idea on DoU | "DoU ≥ 4 with six or more C is *the* fingerprint of a benzene ring": overclaimed. | "Strongly suggests ... and is the first thing to test". | fixed |
| C9 | Fig. boiling-points caption | "Each CH2 raises the boiling point by roughly 20-30 °C": recomputed increments are 73, 47, 42, 37 °C for C1-C5 alkanes and about 19-20 °C for alcohols. | Caption now says 20-30 °C from five carbons on, more for the first alkanes, and that the alkane-alcohol gap narrows. | fixed |
| C10 | Fig. common-ring-systems caption | "The bases of DNA ... are built from" pyridine/furan/thiophene/pyrrole: DNA bases are pyrimidines and purines. | Caption: pyridine is the parent of vitamin B6, haem is four pyrroles, DNA bases are pyrimidine and purine rings, relatives of pyridine. | fixed |
| C11 | Isomerism paragraph | "C20H42 has more than 366,000" isomers (vague). | Exact count 366 319 (recomputed by enumeration). | fixed |
| C12 | Hybridisation text | "the carbon and oxygen of a carbonyl group are both sp2" stated without the count for O. | Count given (one double bond + two lone pairs = 3 groups); limits added (lone-pair angles 104.5°, 107°; amide N is sp2; hybridisation is a description). | fixed |
| C13 | Problem 12-1 | Option "(c) isohexane only" is ambiguous (isohexane is a legitimate common name of the compound). | Replaced with "2-propylpropane" (misses the longest chain). | fixed |
| C14 | Practice problem 8 (old) | Question named the answer ("4-hydroxybenzoic acid's methyl ester"). | Asked from the formula only. | fixed |
| C15 | Fig. butan-1-ol, wedge-dash panel | Muddled drawing: an extra carbon with H above and H below, "R" floating, labels overlapping; did not show a tetrahedral C1. | Redrawn: chain and OH in the plane, one H wedge, one H hash, at C1. | fixed |

## Explanation and foundations

| # | where | problem | fix | status |
|---|---|---|---|---|
| E1 | Opening | No "What this chapter does" motivbox; no links to Vol I. | Motivbox added linking ch:periodic, ch:bonding (and ch:atom, in text), and forward to ch:isomerism, ch:electronic, ch:hydrocarbons. Every section now opens with why it comes next and closes leading into the next. | fixed |
| E2 | Tetravalence | "would cost far too much energy" with no number. | Sum of four ionisation enthalpies (about 14 300 kJ/mol) given. | fixed |
| E3 | Four talents | The opening promises "middling electronegativity" but the body never explains it. | New paragraph: C 2.5 vs H 2.1, O 3.5, N 3.0; nearly nonpolar C-H, polar C-O/C-N; why skeletons are spectators (ties to functional groups). | fixed |
| E4 | Catenation | The text claimed C-C is comparable with C-H and C-O bonds but gave no values; lone-pair weakening and Si-Si length asserted without numbers; S catenation not mentioned. | C-H 413, C-O 358 kJ/mol given (consistent with Vol II ch05); N-N/O-O lone-pair argument with bond distance; Si-Si 235 pm vs C-C 154 pm; S8 note. | fixed |
| E5 | Multiple bonding | No reason given why Si does not form π bonds. | Poor sideways overlap of larger, farther-apart 3p orbitals. | fixed |
| E6 | Hybridisation | Rested on Vol I without saying so precisely; "groups" not connected to the steric number; s-character percentages unexplained; no worked example. | Linked to steric number of ch:bonding; derivbox for % s-character; physical reason (2s penetrates closer) linked to ch:atom; exbox assigning every atom in propenenitrile and ethanal; new Fig. shapes-methane-ethene-ethyne. | fixed |
| E7 | σ and π bonds | π-bond enthalpy implicit; no misconception. | π part = 614 - 348 = 266 kJ/mol stated; misconception "double bond twice as strong so alkenes unreactive"; σ count = atoms - 1 check added to example. | fixed |
| E8 | Four ways to draw | Lewis structure (in the brief and NCERT) not mentioned; zigzag not explained; no worked example converting condensed to bond-line. | Complete formula identified as the Lewis structure with lone pairs (now drawn on O); zigzag explained by 109.5°; new exbox condensed -> bond-line; hexan-2-one example gets a DoU check. | fixed |
| E9 | Classification | Only a tree; no text defining aliphatic, alicyclic, aromatic, heterocyclic; benzenoid/non-benzenoid (NCERT) missing; heterocycles not split. | Full paragraph with definitions; tree redrawn to NCERT scheme (alicyclic/aromatic under both homocyclic and heterocyclic, benzenoid/non-benzenoid). | fixed |
| E10 | Functional groups | No worked example; no reason why the skeleton is a spectator. | Electronegativity reason; exbox on lactic acid and vanillin; sulphonic acid row added (it is in the seniority order). | fixed |
| E11 | Homologous series | Dispersion forces not linked back; no worked use; no misconception or limit. | Link to ch:bonding; exbox on the general formula of alkanoic acids (C5H10O2, 102 g/mol); misconception "identical chemical properties" with the methanoic acid / methanal exceptions. | fixed |
| E12 | Degrees of carbon | No reason given why it matters; no misconception. | Links to carbocations, SN1/SN2, oxidation of alcohols; misconception "branched molecule = tertiary alcohol". | fixed |
| E13 | DoU | Valency reasoning compressed into one paragraph; the 2C+2 maximum not derived; no limits. | derivbox (2C+2 from bonding positions; ring/π each remove 2 H; X, O, N corrections); example notes ring vs π ambiguity (propene vs cyclopropane) and hydrogenation test; misconception box (counting O, triple bond as 1, ions). | fixed |
| E14 | IUPAC anatomy | Primary prefix "cyclo" (NCERT terminology) missing; word roots beyond ten missing. | Primary/secondary prefixes explained; undec, dodec, icos; origin of meth/eth/prop/but. | fixed |
| E15 | Naming alkanes | Rules a bare list; no reason each rule exists; "first point of difference" not worked; substituent numbering of complex groups unexplained. | Rules in a methodbox with the uniqueness reason; exbox 3,3,5-trimethylheptane; why isopropyl = 1-methylethyl; complex-substituent example. | fixed |
| E16 | Functional-group naming | No misconception; ethers, esters, amines never explained though used in problems and practice; the "-carbaldehyde/-carbonitrile" forms and "oxo for an in-chain CHO" not explained. | Misconception (principal group decides numbering: 3-methylbutan-1-ol); paragraph on alkoxyalkanes, alkyl alkanoates, alkanamines/N-alkyl; bracketed suffix forms in table and text; oxo vs formyl explained. Extra worked name (4-chloropentan-2-one). | fixed |
| E17 | Alkenes/alkynes | "-en" before "-yne" not justified; no misconception; no example with a principal group plus C=C beyond allyl alcohol. | Reason (alphabetical, e dropped); misconception on triple-bond priority; exbox 3-hydroxypent-4-enoic acid. | fixed |
| E18 | Rings and benzene | Cycloalkene numbering and ring-versus-chain parent not covered; no benzene naming worked example. | Cycloalkene rule (3-methylcyclohex-1-ene); ring vs chain (older rule vs current IUPAC); exbox 2-chloro-4-nitrophenol and 1-chloro-2,4-dinitrobenzene (locant sets checked by brute force). | fixed |
| E19 | Naming algorithm | Figure only; the algorithm never run on an example. | exbox running all five steps on 5-hydroxy-4-methylpent-2-enal, with the DoU check. | fixed |

## Figures

| # | where | problem | fix | status |
|---|---|---|---|---|
| F1 | hybridisation-orbital-bookkeeping | "ground state" and "excited state" titles overlapped the 2p boxes; no energy axis. | Titles moved above; energy axis; label "(each 1/4 s, 3/4 p)". | fixed |
| F2 | three-hybridisation-states | sp2 p orbital drawn at a slant in the plane of the hybrids (not perpendicular); "p" label far from the orbital; no angles; caption said "solid colours" for translucent lobes. | Redrawn: sp2 hybrids in a perspective plane with the p orbital vertical; sp with p_y and p_z labelled; 109.5° arc; caption rewritten. | fixed |
| F3 | bonds-ethene-cloud | σ bond unlabelled in ethyne; π unlabelled. | σ label in both panels, π label in ethene; caption names the sp2-sp2 overlap. | fixed |
| F4 | butan-1-ol | See C15; no lone pairs on O in the "complete" formula; panels unlettered. | Lone pairs on O; panels (a)-(d) referenced in text and caption. | fixed |
| F5 | classification-organic-compounds | Heterocyclic branch had only aromatic examples; no benzenoid/non-benzenoid; "e.g." in a node. | Redrawn (manual positions, no overlap) to the NCERT tree; "for example". | fixed |
| F6 | common-ring-systems | See C2, C10. | Redrawn; caption explains implied CH/CH2. | fixed |
| F7 | degrees-carbon-2 | chemfig bonds CH2-CH-CH3 had shrunk to hyphens between wide labels (inconsistent with the long bonds at C2). | Redrawn in TikZ with uniform bonds, C1-C5 numbering, H count in the legend; caption gives 15 + 2 + 1 = 18. | fixed |
| F8 | 4-ethyl-2 | Same shrunken-bond defect; only one numbering shown though the caption compares two. | Redrawn in TikZ with both numberings and the {3,5}/{2,4} comparison. | fixed |
| F9 | anatomy-iupac-name | "primary suffix: saturation" vague (and a first fix overlapped its neighbours at 150 dpi). | "-ane, -ene or -yne" on three short lines; re-rendered, no overlap. | fixed |
| F10 | seniority-order-functional | C=C/C≡C shown as if principal groups. | Footnote added; layout checked (first placement overlapped the prefix box; moved below). | fixed |
| F11 | naming-algorithm-last | Step 2 text "contains it, max multiple bonds, longest" cryptic; sec-/tert- not italic. | Reworded; italics. | fixed |
| F12 | monosubstituted-benzenes | Systematic names missing for phenol, benzoic acid, benzonitrile; nitrile drawn as text "CN". | Names added (benzenol, benzenecarboxylic acid, benzenecarbonitrile, as NCERT); C≡N drawn. Ring Kekulé patterns checked (six bonds each). | fixed |
| F13 | positional-prefixes-benzene | See C1. | Redrawn. | fixed |
| F14 | (new) shapes-methane-ethene-ethyne | The text described tetrahedral, planar and linear shapes and the wedge convention with no molecular drawing. | New figure with wedge-dash methane, planar ethene, linear ethyne. | fixed |
| F15 | all 15 figures | None was cited in the text (gate failure). | Every figure cited where it is meant to be looked at. | fixed |
| F16 | average-single-bond, boiling-points-straight | Data checked (bond enthalpies match Vol I/II usage; boiling points are literature values). | No drawing change needed; captions improved (C9). | fixed |

## Notation

| # | where | problem | fix | status |
|---|---|---|---|---|
| N1 | whole chapter | 23 stylecheck issues: em dashes (`---`), "e.g."/"i.e." in text and problems; "e.g." also inside two figures. | All removed. | fixed |
| N2 | text, captions | Hard-typed "Chapter 2", "Chapter 3". | `\chref{ch:isomerism}`, `\chref{ch:electronic}`. | fixed |
| N3 | all boxes | 12 boxes with empty titles. | Titled; exboxes labelled `ex:found-...`. | fixed |
| N4 | data tables | Hybridisation, functional-group, alkyl-group, suffix/prefix and common-name tables were bare `center` tables. | `tablebox`es with `tab:found-...` labels, cited in the text. | fixed |
| N5 | section title | Straight quotes `"organic"` printed as two closing quotes. | `` ``organic'' ``. | fixed |
| N6 | names | "allene", "acetonitrile", "styrene", cresol etc. given without the systematic name at first use. | Systematic names added (propadiene, ethanenitrile, ethenylbenzene, methylphenol, phenylmethanol, methoxybenzene). | fixed |

## Coherence

| # | where | problem | fix | status |
|---|---|---|---|---|
| H1 | Summary | Missing (TODO). | Eight bold-led items and a "What to carry forward" paragraph linking ch:isomerism, ch:electronic, ch:purification, ch:hydrocarbons. | fixed |
| H2 | Sections | Parts began without saying why they come next and ended abruptly. | Opening and closing sentences for each part and most subsections. | fixed |
| H3 | Cross-volume data | Checked against other chapters: ethyne p\(K_a\) 25, ethene 44 (ch03), benzene C-C 139 pm (ch05), C-H 413 (ch05), carbon electronegativity 2.5 (ch06). All consistent. | None needed. | fixed |

## Problems

| # | where | problem | fix | status |
|---|---|---|---|---|
| P1 | All 12 problem types | No `\tell` and no `\trap`. | Both written for every type. | fixed |
| P2 | Several NEET problems | Open questions labelled NEET with no options. | Converted to four-option MCQs (1-1, 2-1, 3-1, 4-1, 7-1) with the letter and the reason in the solution. | fixed |
| P3 | Problem 4-3 | Asked for "the skeletal structure" without drawing it. | Structure drawn; asks for condensed formula, molecular formula and name. | fixed |
| P4 | Problem 9-5 | Did not say why the chain runs through CHO rather than CN. | Both chain choices compared (5 vs 4 carbons). | fixed |
| P5 | Practice problems | 8 < 10; not graded; classification and functional-group naming of enals untested. | 12 problems, graded, with matching answers (added: ring classification, bond-line + name + degree of (CH3)3CCH2OH, pent-3-enal, C5H8 structure problem). | fixed |
| P6 | All solutions | Recomputed (σ/π counts, DoU, locant sets, formulae). All correct; 2-2 and 2-1 given an independent check (σ = atoms - 1 + rings). | None needed beyond the checks. | fixed |

## Owner

No item needs an owner decision. Note for the owner (outside this chapter, not acted on):
`tools/stylecheck.py` currently reports many duplicate labels between `chapters/vol2/ch07-alcohols.tex`
and Vol I ch01/ch06 (`arch:basic-*`, `sec:eqm-*`, `ch:equilibrium`), apparently a scratch-file collision
in another agent's chapter. It does not affect this chapter's gate.

## Class-10-ready enrichment of the whole main text (2026-12-09)

Same brief as Vol I ch01 (see reviews/vol1-ch01.md). One writer. All existing content, labels and numbers kept;
every new number recomputed in Python.

| # | where | change | status |
|---|---|---|---|
| F1 | why carbon | Class 10 opening; valency check; catenation by bond energies (Si–O vs C–O); hybridisation from a count (keybox); σ/π counting | fixed |
| F2 | drawing, classifying | Bond-line reading method box, hidden hydrogens (Figure found-skeletal-hydrogens); classification example; why functional groups matter | fixed |
| F3 | series, DoU | Arithmetic-progression toolkit (14n + 2); degrees of carbon; DoU examples and impossible formulae | fixed |
| F4 | IUPAC | Word-root table; locant-comparison toolkit; drawing from a name (Figure found-name-to-structure); about 30 worked names in both directions; correcting wrong names | fixed |
| F5 | every section | Check-your-understanding box | fixed |
