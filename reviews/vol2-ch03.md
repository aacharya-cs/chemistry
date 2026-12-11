# Review log: Volume II, Chapter 3, Electronic Effects, Reactive Intermediates and Acidity

File: `chapters/vol2/ch03-electronic-effects.tex`; figures `figures/vol2/elec_*.tex`. Reviewed 2026-12-06.
Source: `sources/Organic_Chemistry_source/src/03a.md`, `03b.md`, `03c.md` (all content kept; nothing
deleted except the errors listed below).

Census row before / after:

| | keybox | ideabox | tablebox | derivbox | exbox | archetype | beyondbox | misconception | remarkbox | motivbox | figures | words |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| before | 5 | 2 | 0 | 0 | 0 | 12 | 1 | 3 | 0 | 0 | 15 | 7091 |
| after | 5 | 2 | 7 | 1 | 14 | 12 | 1 | 10 | 1 | 1 | 20 | 14617 |

Gate: `python3 tools/qualitygate.py chapters/vol2/ch03-electronic-effects.tex` prints PASS after a fresh
`tools/chapter.sh` build (0 errors, 0 overfull boxes, 28 pages). Stylecheck: 0 issues (was 26).
All numbers recomputed in Python (standard library).

## Correctness

| # | where | problem | fix | status |
|---|---|---|---|---|
| C1 | Sec. polar bonds, line 47 | `\mathrm{C^{\delta+}{-}Cl^{\delta-}}`: Greek inside `\mathrm` printed as a ligature ("Cﬃ+") | written `\mathrm{C}^{\delta+}{-}\mathrm{Cl}^{\delta-}`; every other `\mathrm` with Greek removed (incl. `h\nu` in the radical-substitution example) | fixed |
| C2 | keybox −I order | Order `−COOH > −F` and `−OR > −OH` stated without evidence; `−COOH > −F` contradicts the measured acid strengths (FCH2COOH 2.59 vs malonic acid 2.83, 3.13 after the statistical factor of 2) | new tablebox `tab:elec-inductive-scale` (pKa of XCH2COOH for X = NO2, CN, F, Cl, Br, I, OCH3, OH, C6H5, H, CH3) and an order derived from it: NR3+ > NO2 > CN > F > Cl > Br > I ≈ COOH > OR > OH > C6H5 > H; −SO3H, −CHO, −COR noted as strongly −I; text notes that some books put COOH above F | fixed |
| C3 | reaction-types table | Elimination written `CH3CH2Br → CH2=CH2 + HBr` with KOH over the arrow (HBr cannot coexist with KOH; equation unbalanced in K) | `CH3CH2Br + KOH → CH2=CH2 + KBr + H2O` (ethanol) | fixed |
| C4 | prob:elec-6-4 | Solution not final: "tert-butyl ≈ benzyl < ... (In JEE answers the order tert-butyl < benzyl ... is accepted)" | question rewritten (isopropyl, benzyl, cyclopropylmethyl, tropylium) so it has one defensible order; reason for each step given | fixed |
| C5 | prob:elec-3-4 | Chloromethane C–Cl given as 177 pm; ch06 and NCERT table give 178 pm | 178 pm (NCERT), with the measured 174 pm for chlorobenzene in a note (book policy) | fixed |
| C6 | prob:elec-4-3 | "smallest heat of hydrogenation" ambiguous for negative numbers | "releases the least heat"; ΔhydH° given | fixed |
| C7 | prob:elec-10-4 | "about 3000 times" used with ethanol pKa ≈ 16 (gives 4000) | ethanol 15.9 used consistently (as in fig. and table); 10^3.5 ≈ 3000 shown | fixed |
| C8 | carbocation ideabox | Tropylium (most stable, on the ladder figure) missing from the order; vinyl/phenyl cation "very unstable" with a wrong reason (orbital "in the ring plane" said of vinyl) | tropylium added; vinyl and phenyl cations: less stable than even 1°, empty orbital at right angles to the π system, sp2 carbon | fixed |
| C9 | allyl/benzyl ≈ 2°/3° | Presented as fact; measurements place benzyl slightly below t-Bu, allyl slightly below i-Pr | kept the exam comparison, labelled approximate, and stated the measured relation in the ladder caption | fixed |
| C10 | ortho effect misconception | Explanation garbled ("conjugation ... slightly destabilises the carboxylate") | rewritten: ring donates into C=O, stabilising the neutral acid more than the anion; twisting removes it (steric inhibition of resonance); p-toluic 4.37 added for contrast | fixed |
| C11 | carbene/nitrene | Carbene geometry "sp2 or sp, bent"; nitrene in Hofmann stated as fact | singlet carbene sp2, bent, empty p, electrophilic; nitrene "often drawn", migration concerted with loss of bromide | fixed |
| C12 | pKa consistency | Ethanoic acid 4.76 here and in ch09; Vol I ch06 uses Ka 1.8e-5 → 4.74 | kept 4.76 (measured, matches ch09) and added a sentence reconciling it with Vol I's rounded Ka | fixed (already resolved, 2026-12-11: Vol I ch06 now uses Ka 1.74e-5, pKa 4.76) |
| C13 | all data | Checked: carbonate 129 pm, ethanoate 127 pm, hydrogenation −120/−208 (difference 152), alkene table, chloroacid table, phenol table, amine pKb (NCERT Table values), BDEs 439/423/413/400, guanidinium 13.6, pKb conversions 10.62, 4.62, pyridine 8.8, pyrrole ≈18 | values agree with ch05, ch06, ch07, ch09, ch10 and NCERT; conversions recomputed | fixed |
| C14 | °C | "pKa + pKb = 14 at 25 °C" mixed units with 298 K data elsewhere | 298 K | fixed |

## Explanation and foundations

| # | where | problem | fix | status |
|---|---|---|---|---|
| E1 | opening | No "What this chapter does" motivbox; links to Vol I absent | motivbox added linking electronegativity (ch:periodic), polarity, resonance, hybridisation (ch:bonding), Ka/pKa (ch:equilibrium), ch:orgfound, and forward to ch05–ch10 | fixed |
| E2 | homolysis/heterolysis | Why polar solvents favour heterolysis not explained; curly-arrow conventions never stated | energy argument (charge separation, solvation) and the arrow rules (start at bond/lone pair, never at + or H; two fish-hooks per homolysis) added; worked example ex:elec-fission-arrows | fixed |
| E3 | inductive effect | Fall-off asserted, not shown; alkyl +I explanation vague ("spreads charge over more bonds"); no limits | ex:elec-inductive-decay computes the 2.5-fold drop per bond from chlorobutanoic acids; table of XCH2COOH; physical reason for +I; misconception (no electrons travel); limits (small; gas-phase reversal of alcohol acidity) | fixed |
| E4 | electromeric effect | Definition only, no picture, no comparison with I | new figure, remarkbox comparing I and E effects, why π electrons shift easily | fixed |
| E5 | resonance | No link to Vol I resonance; how to generate structures with arrows not taught; why delocalisation lowers energy not said | link to sec:bond-resonance; arrow-pushing patterns listed; energy argument (stated without proof); worked example on amide resonance (sets up amide basicity); resonance energy derived by Hess's law; limits (planarity, steric inhibition) | fixed |
| E6 | mesomeric effect | Nitrobenzene −R described but not drawn; why meta never charged not explained; no method for classifying a group | new nitrobenzene figure; meta explanation; ex:elec-classify-groups; fluorine case; limits | fixed |
| E7 | hyperconjugation | Why the H on the cationic carbon does not count not explained; table not a tablebox; no worked counting | explanation (orthogonal to p); tablebox with but-1-ene and 2-methylpropene added (values used in prob 4-3 now in the text); ex:elec-count-alpha-h linked to Saytzeff; misconception; limits | fixed |
| E8 | aromaticity / Hückel | 4n+2 rule stated with no reason; non-aromatic COT and 10π dianion not explained | Frost-circle figure and explanation (stated without full proof); ex:elec-aromatic-classify (C5H5+, COT, COT2−, cycloheptatriene); misconception; limits (monocyclic, planarity) | fixed |
| E9 | carbocations | Geometry asserted (no VSEPR link); stability order a list; oxocarbenium paradox unexplained; no worked ranking; rearrangement reasoning thin | VSEPR link; each rung explained; methoxymethyl case; ex:elec-rank-carbocations; ex:elec-rearrangement (methyl shift); misconception on hydride shifts | fixed |
| E10 | carbanions, radicals | Why s-character stabilises, why conjugated carbanions planarise, why radical differences are smaller, how BDE measures radical stability: not explained | added; ex:elec-radical-bde (23 and 39 kJ/mol, selectivity vs statistics); misconception on mixing the orders; table made a tablebox | fixed |
| E11 | nucleophiles/electrophiles | No link to Lewis definitions; no worked classification; protic-solvent order given as universal | link to sec:eqm-three-theories-increasing; ex:elec-classify-reagents; limit: aprotic order reversed | fixed |
| E12 | reaction types | Labels not explained (which species is "attacking"); no worked example | explanation + ex:elec-reaction-type; table a tablebox | fixed |
| E13 | acidity | Why A− (not HA) decides strength stated but not argued; direction of proton transfer (basis of NaHCO3 test) not derived; exceptions to the factor order not given; water 15.7 unexplained | argument (charge on A− only); derivbox log K = ΔpKa; ethyne vs ammonia exception; note on 15.7 = Kw/55.5; misconception | fixed |
| E14 | alcohols/phenols/acids | Why alcohols are weaker than water absent; reagent table unexplained; no quantitative bicarbonate example; no cross-family ranking | added; ex:elec-bicarbonate (K = 160, 2.5e-4, 1e6); ex:elec-rank-acids; ratios for nitrophenols (700, 50) and chloroacids (80, 10^4) | fixed |
| E15 | basicity | Water orders listed without explaining why methyl and ethyl series differ; aniline resonance not connected to phenol; guanidine resonance not drawn | explanation; link to phenol figure; new guanidinium figure; ex:elec-rank-bases; misconception (tertiary always strongest) | fixed |

## Figures (all rendered at 150 dpi or more and inspected)

| # | figure | problem | fix | status |
|---|---|---|---|---|
| F1 | fig:elec-two-ways-bond | Fish-hooks drawn as a zigzag over a too-short Cl–Cl bond; heterolysis curly arrow overlapped the CH3 label; no lone pairs; labels beside the schemes caused crowding | redrawn: longer Cl–Cl, two fish-hooks from the bond to each Cl, lone pairs and radical dots, curly arrow below the C–Br bond to Br, Br− with four lone pairs, captions under each scheme | fixed |
| F2 | fig:elec-effect-chlorine-1 | White text on the palest circles (C4, C3) nearly invisible; arrows all one weight | dark text on pale circles, arrow width decreasing with distance; caption explains δδ+ | fixed |
| F3 | fig:elec-ethanoate-ion-moving | Caption describes electron movement but no curly arrows drawn; no lone pairs; hybrid drawn as two single bonds | two curly arrows (lone pair → C–O; C=O π → O), lone pairs and charges, hybrid with dashed partial π bonds and ½− charges, labels | fixed |
| F4 | fig:elec-enthalpies-hydrogenation-kj | Red arrow overlapped "(hypothetical)"; "−360 (expected)" and "benzene + 3H2" overlapped by arrows; −208 label on the arrow line | redrawn: level labels above their lines, arrows beside non-overlapping labels, 3 × (−120) shown, resonance energy 360 − 208 labelled | fixed |
| F5 | fig:elec-resonance-phenol-oxygen | No curly arrows; negative charges were tiny dashes; O+ lone pair missing | curly arrows for each step, ⊖ charges with lone pairs at o/p, O+ with one lone pair; meta never charged stated | fixed |
| F6 | fig:elec-resonance-nitrobenzene (new) | −R effect of NO2 described in text, no figure | four structures with arrows, ⊕ at o, p, o | fixed |
| F7 | fig:elec-hyperconjugation-carbocation-electrons | "C+" label sat on the bond midway (read as a third atom) and overlapped the p lobe; no arrow in the no-bond resonance | C+ label on the cationic carbon; unlabelled methyl carbon labelled C; curly arrow from C–H bond to C–C bond | fixed |
| F8 | fig:elec-counting-electrons-pyridine | Cyclopentadienyl charge invisible, tropylium charge tiny; pyridine lone pair not drawn; pyrrole H overlapped N; no explanation of each count | redrawn: lone pairs on C−, pyridine N (in plane, outward), pyrrole N (N at bottom, H clear); furan added; each column states the count | fixed |
| F9 | fig:elec-frost-circles (new) | Hückel rule unexplained, no MO picture | Frost circles for benzene, C5H5−, cyclobutadiene with electron occupancy (coordinates computed in Python) | fixed |
| F10 | fig:elec-intermediate-geometries (new) | Only carbocation geometry drawn; radical and carbanion shapes described in text only | three-panel orbital picture (empty p; one electron in p; sp3 lone pair, pyramidal) | fixed |
| F11 | fig:elec-carbocation-left-approximate | Geometry panel duplicated by F10; ladder gave no reasons; allyl/benzyl equalities unqualified | ladder only, reason for each rung, (C6H5)2CH+ added, caption states the equalities are approximate | fixed |
| F12 | fig:elec-resonance-stabilisation-allyl | No curly arrows; ⊕ charges barely visible | arrows on allyl and on each benzyl step; visible ⊕; caption text no longer collides with para ⊕ | fixed |
| F13 | fig:elec-1-2-hydride | Drawing small; labels positioned with \hspace and misaligned under structures | enlarged, tabular layout with names under each cation; arrow from C–H bond to C+ checked | fixed |
| F14 | fig:elec-energy-profiles-one | One-step curve ran below the x-axis at the right ("products" on the curve); Ea arrow overlapped "reactants"; two-step curve had a barely visible intermediate and TS1 label on the peak | redrawn with half-cosine segments (stationary points exact), labelled TS, TS1 (slow step), TS2, intermediate, Ea; one tikzpicture, now cached | fixed |
| F15 | fig:elec-p-scale-spans | ethanol/H2O leader lines crowded; no indication that high values are estimates | staggered labels that never cross leaders, HCOOH and H2CO3 added, axis label says values above ~16 are estimates | fixed |
| F16 | fig:elec-carboxylic-acids-stronger | Ethoxide bond rendered as a dot (CH3CH2·O−); phenoxide shown with no delocalisation though the caption claims it | ethoxide drawn with bonds and lone pairs; phenoxide ↔ one carbanion structure; ethanol pKa 15.9 | fixed |
| F17 | fig:elec-extra-resonance-structure | No arrows; nitro bonds rendered as short dotted stubs | four curly arrows from O− through the ring to the nitro O; nitro bonds lengthened; lone pairs | fixed |
| F18 | fig:elec-availability-nitrogen-lone | Pyrrole box text broke mid-word ("sex- tet"); "≈ none" not a value | wider boxes, pyrrole pKb ≈ 18 (pKa of conjugate acid ≈ −4, C-protonated), aniline 9.38 | fixed |
| F19 | fig:elec-guanidinium-resonance (new) | guanidinium resonance described only in text | three equivalent structures with arrows | fixed |
| F20 | fig:elec-electromeric-effect (new) | electromeric effect had no figure | +E (ethene + H+) and −E (CN− on propanone) with arrows | fixed |
| F21 | all figures | 15 of 15 figures were not cited in the text | every figure cited with Figure~\ref where it should be looked at | fixed |

## Notation

| # | where | problem | fix | status |
|---|---|---|---|---|
| N1 | throughout | 24 em dashes; one "e.g." | rewritten with commas, colons, parentheses | fixed |
| N2 | captions, keybox | −I written as math italic `$-I$` / `-I:` | upright −I in prose and captions; `-\mathrm{I}` in the keybox | fixed |
| N3 | alkene table | `\Delta H_{\text{hydrogenation}}` | `\Delta_\mathrm{hyd}H^\circ`, defined under the table | fixed |
| N4 | 8 boxes | empty box titles | titled | fixed |
| N5 | tables | four data tables were plain `center` tabulars | labelled, cited `tablebox`es (7 in all) | fixed |
| N6 | names | "p-cresol" without systematic name; "chloroform" kept as exam name | 4-methylphenol given; 4-methylaniline with p-toluidine | fixed |

## Coherence

| # | where | problem | fix | status |
|---|---|---|---|---|
| H1 | sections | Parts and sections began without saying why they come next | opening sentences for each part and bridging sentences at the ends of sections | fixed |
| H2 | resonance misconception | flicker misconception repeated Vol I ch04 | pointed back to ch:bonding instead of repeating | fixed |
| H3 | opening | "Chapters 5 to 10" typed by hand | replaced by \chref links in the motivbox | fixed |
| H4 | summary | `TODO(upgrade)`; no summary | nine bold-led items and "What to carry forward" with \chref links | fixed |
| H5 | data across chapters | grep of pKa/pKb, bond lengths, resonance energy across both volumes | consistent except O1 | fixed |

## Problems

| # | where | problem | fix | status |
|---|---|---|---|---|
| P1 | all 12 archetypes | no \tell or \trap | added a specific Tell and Trap to each | fixed |
| P2 | prob 1-2, 6-1, 8-2, 9-1, 11-1, 12-1 | letter given without the reason | reason added | fixed |
| P3 | practice | 8 problems (gate needs 10) | 14 problems, graded, covering E effect, aromatic N, carbanions, reaction type, bicarbonate K, pKb from pKa; answers same count and order, recomputed | fixed |
| P4 | levels | checked NEET → JEE Main → JEE Advanced order in all 12 types | correct; no relabelling needed | fixed |

## Owner items

| # | item | recommendation | status |
|---|---|---|---|
| O1 | Ethanoic acid pKa: Vol I ch06 uses Ka = 1.8e-5 (pKa 4.74) in problems; Vol II ch03 and ch09 use the measured 4.76 (Ka 1.75e-5) | keep both: add one sentence in Vol I ch06 (sec:eqm-acid-base-ionisation) that the measured value is 4.76 and the problems round Ka. This chapter already says so from its side. Resolved 2026-12-11: Vol I ch06 now uses Ka 1.74e-5, pKa 4.76 throughout (reviews/vol1-ch06.md C3); this chapter says 1.8e-5/4.74 only for "some older books". | fixed (already resolved) |
| O2 | −I order: this chapter now puts −F above −COOH (supported by pKa data); some JEE coaching lists put −COOH first | accept the data-based order; if the owner prefers to match coaching lists, keep the note that books differ Resolved 2026-12-11: keybox gives the data-based order (−F > −Cl > −Br > −I ≈ −COOH) and the text notes that some books put −COOH above −F, with the malonic-acid evidence. | fixed (already resolved) |

## Class-10-ready enrichment of the whole main text (2026-12-09)

Same brief as Vol I ch01 (see reviews/vol1-ch01.md). Two writers. All existing content, labels and numbers kept;
every new number recomputed in Python.

| # | where | change | status |
|---|---|---|---|
| L1 | fission, inductive | Heterolysis Hess example (431 vs 1394 kJ/mol); why induction fades (Figure elec-inductive-decay, repeated-fraction toolkit); electromeric effect from loose π electrons | fixed |
| L2 | resonance, hyperconjugation, aromaticity | Curly-arrow method box and arrow-recipe table; ranking contributors; orbital picture of hyperconjugation (Figure elec-hyperconj-orbitals); why 4n+2, polygon toolkit, benzene vs cyclobutadiene derivation, tropylium Frost example | fixed |
| L3 | intermediates, reagents, acidity | Arrow-following method box; stability orders explained (vinyl cation, carbanions); nucleophile/electrophile picture (Figure elec-nucleophile-meets-electrophile); energy-profile reading; pKa-difference toolkit, ΔG° = 2.303RT pKa (Figure elec-acid-energy-ladder), acid-ranking method, phenol and base examples, aspirin ionisation | fixed |
| L4 | correctness | C=O 121 pm (matches Vol I); inductive limit "2 to 3 pKa units (3.1 for NO2)"; all five nucleobases aromatic; methanol (15.5) about as acidic as water, ethanol weaker; vinyl cation carbon is sp; "faster the more stable the intermediate"; CH2 is a triplet | fixed |
| L5 | every section | Check-your-understanding box | fixed |
