# Review log: Volume II, Chapter 5, Hydrocarbons (`chapters/vol2/ch05-hydrocarbons.tex`)

Review and upgrade pass, 2026-12-06. Gate: `python3 tools/qualitygate.py chapters/vol2/ch05-hydrocarbons.tex`
PASS after a fresh `tools/chapter.sh vol2/ch05-hydrocarbons` (0 errors, 0 overfull boxes, stylecheck 0 issues).
All numbers recomputed in Python (standard library).

Census (tools/census.py), before -> after:
defbox 0->1, keybox 2->2, ideabox 2->2, reactionbox 3->3, mechbox 4->4, methodbox 0->1, tablebox 0->4,
derivbox 0->2, exbox 1->11, archetype 12->12, misconception 3->9, beyondbox 1->0 (became a remarkbox, see C7),
remarkbox 0->1, motivbox 0->1, figures 8->12, words 6030->14470.

## Correctness

| # | where | problem | fix | status |
|---|---|---|---|---|
| 1 | EAS mechbox, step 1 text | "positive charge is delocalised over the other five carbons, specifically onto the carbons ortho and para" (self-contradictory: only three carbons carry it) | rewritten: charge on the two *ortho* carbons and the *para* carbon; arenium ion stated to be non-aromatic (loop broken at sp3 C) | fixed |
| 2 | Directive influence, sterics paragraph | "Steric hindrance usually makes *para* the major product", immediately followed by toluene data 58% *ortho* : 38% *para* (contradiction) | explained the 2:1 statistical factor; toluene stays mainly *ortho*; *tert*-butylbenzene about 80% *para*; note on why exam answers name *para* | fixed |
| 3 | Octane-number connection | "Branched alkanes form more stable tertiary radicals during combustion, so their radical chains propagate more steadily" (unsupported overclaim) | replaced by the empirical statement plus "the detailed reason ... is beyond this book" | fixed |
| 4 | Free-radical mechbox and ideabox | Cl-Cl given as 243 kJ/mol, Vol I ch05 uses 242; "H-abstraction is exothermic for chlorine" stated without qualification (for methane it is +8 kJ/mol with ch03's 439) | Cl-Cl 242 (consistent with Vol I); exothermicity stated for propane's 2° H (-18) with the methane value in the new energetics table | fixed |
| 5 | Ideabox on iodination | "iodination does not occur at all (it is endothermic overall and reversible)": no numbers, and NCERT's practical route (oxidant removes HI) missing | new derivbox + Table tab:hydro-halogenation-energetics (F -420, Cl -101, Br -27, I +57 kJ/mol, step by step); iodination with HIO3/HNO3 added | fixed |
| 6 | Ag/Cu acetylide equations | unbalanced (no NH4+/NH3 on the right) | balanced: `+ 2NH4+ + 2NH3` (atom and charge balance checked) | fixed |
| 7 | Relative-reactivity table | temperatures in °C (25 °C, 127 °C) contrary to the book's K rule | 298 K and 400 K; table made a labelled tablebox with a note on temperature dependence | fixed |
| 8 | Friedel-Crafts misconception | failure stated only for "strongly deactivating (-NO2, -COR)"; FC also fails on -CN, -COOH etc.; rearrangement stated without condition | "deactivating *meta*-directing group", "under the usual conditions"; aniline explained (NH2 complexes AlCl3, becomes deactivating) | fixed |
| 9 | Beyond box (benzo[a]pyrene) | "the first cancer ever linked to an environmental chemical" (overclaim); B[a]P ring count not given | "one of the first cancers ever linked to an environmental cause"; "(five rings)" | fixed |
| 10 | Problem 2-4 | labelled JEE Advanced but is a one-line ratio calculation | relabelled JEE Main (prob:hydro-2-4 kept); new JEE Advanced problem prob:hydro-2-5 (2-methylbutane, four products 27.8/23.1/35.2/13.9%; bromination ~90% tertiary) | fixed |
| 11 | Alkane reactions | "Methane: ... hydrolysis of Al4C3" in Problem Type 1 method but nowhere in the text | Al4C3 + 12H2O -> 3CH4 + 4Al(OH)3 added to the reaction box (balanced) | fixed |
| 12 | Bromonium figure (old) | product drawn with both Br in the plane "up" and "down" while R/H also in plane: stereochemistry ambiguous | redrawn edge-on with wedges (see F4); text now states *trans*-but-2-ene -> *meso*, *cis* -> racemate | fixed |

## Explanation and foundations

| # | where | problem | fix | status |
|---|---|---|---|---|
| 1 | Alkanes, structure | inertness asserted, not explained; conformations not linked | why inert: strong bonds, near-zero polarity, no lone pairs/π (link ch:electronic nucleophiles/electrophiles); conformations and 12.5 kJ/mol barrier with \chref{ch:isomerism} | fixed |
| 2 | Preparations of alkanes | carbon-count rules stated without mechanisms | outline mechanisms of Wurtz (carbanion + SN2), Kolbe (anode oxidation, decarboxylation of RCOO•, radical coupling; cathode reaction), decarboxylation; new exbox ex:hydro-butane-routes | fixed |
| 3 | Physical properties | bare list | dispersion forces, contact area, pentane 309 K vs 2,2-dimethylpropane 283 K, why insoluble (H-bond cost), density | fixed |
| 4 | Free-radical halogenation | no fish-hook arrows; no reason why the halogens differ; selectivity explained only qualitatively | fish-hook drawings of initiation and H-abstraction in the mechbox; energetics derivbox; quantitative selectivity: Arrhenius (stated without proof) gives barrier differences RT ln(3.8) = 3.3 and RT ln(82) = 14.7 kJ/mol against a 10 kJ/mol radical-stability difference (and 4.0 / 24.5 vs 23 for 3°); Hammond ideabox; new figure F2; methodbox; misconception (statistical factor); limits (polyhalogenation, when useful) | fixed |
| 5 | Combustion | no worked use | exbox ex:hydro-fuel-energy (55.5 vs 47.9 kJ/g, 16% more for methane); steam reforming and KMnO4 oxidation of 3° C-H added | fixed |
| 6 | Alkene structure | π bond weakness and reactivity only asserted; no physical properties | π ≈ 614 - 348 = 266 kJ/mol; why nucleophilic; *cis/trans* dipole, b.p. 277/274 K and m.p. 134/167 K | fixed |
| 7 | Lindlar vs Na/NH3 | stereochemistry asserted in a caption only | paragraph: surface *syn* delivery and why poisoning stops at the alkene; dissolving-metal sequence (e-, H+, e-, H+) and the trans carbanion | fixed |
| 8 | Saytzeff rule | "more stable" without evidence; no limit | hyperconjugation count (6 vs 2 α-H), heats of hydrogenation 127/120/116 kJ/mol (consistent with ch03 table), transition-state argument; limit: bulky base gives Hofmann product | fixed |
| 9 | Dehydration | carbocation route and rearrangement named only | three-step mechanism written; exbox ex:hydro-dehydration-shift (3,3-dimethylbutan-2-ol -> 2,3-dimethylbut-2-ene) | fixed |
| 10 | Electrophilic addition | exothermicity asserted; Markovnikov not linked to Hammond/energy profile; HX reactivity order absent | ΔH(HBr + ethene) ≈ -74 kJ/mol from bond enthalpies; Hammond argument + new figure F5; HI > HBr > HCl > HF explained; exbox ex:hydro-markovnikov-shift; misconception on the "H to the carbon with more H" shortcut (CF3CH=CH2) | fixed |
| 11 | Peroxide effect | why only HBr given as bare assertions | fish-hook mechanism drawing; derivbox with step enthalpies (HCl: -85/+18; HBr: -27/-47; HI: +32/-114 kJ/mol); unifying principle (more stable intermediate) | fixed |
| 12 | Other additions | bromonium formation and Br2 polarisation thin; hydration mechanism not written; role of Zn in ozonolysis missing | expanded each; exbox ex:hydro-ozonolysis-back; misconception ozonolysis vs hot KMnO4 | fixed |
| 13 | Alkyne acidity | s-character argument terse; no quantitative use | full orbital argument with pKa 25/44/50 (ch03 values); exbox ex:hydro-ethyne-acidity (K = 10^13 with NH2-, 5×10^-10 with OH-); ideabox gains acetylide alkylation; misconception | fixed |
| 14 | Alkyne additions | slower addition and gem-dihalide regiochemistry unexplained | vinyl cation (sp, s-character) explained; second HBr step: Br lone pair (+R); enol -> keto reason; exbox ex:hydro-alkyne-hydration | fixed |
| 15 | Benzene structure | Kekulé's difficulty (1,2-dibromobenzene) missing; resonance energy number not sourced | added; 3×120 - 208 = 152 ≈ 150 kJ/mol linked to fig:elec-enthalpies-hydrogenation-kj | fixed |
| 16 | Aromaticity | Hückel's rule (in the brief and syllabus) absent from the chapter | new subsection sec:hydro-aromaticity-huckel: defbox, MO origin "stated without proof", exbox ex:hydro-huckel (cyclopentadiene, C5H5-, C7H7+, COT, naphthalene), misconception (COT) | fixed |
| 17 | EAS | no curly arrows; no energy profile; electrophile generation partly unexplained; no worked use | curly-arrow mechbox (π -> E+, B- -> H, C-H -> ring); new figure F10; generation of each electrophile with equations (FeBr3 complex, acylium resonance); exbox ex:hydro-fc-propylbenzene (acylation + Clemmensen); benzylic oxidation explained | fixed |
| 18 | Directive influence | activation and direction not separated; alkyl and halogen cases not explained; *meta* directors argued only in a caption | rate vs position stated as two questions; four cases (lone-pair donors, alkyl, withdrawing, halogens) each argued from the arenium ion; new figure F12 (nitro); exbox ex:hydro-second-substitution; misconception (halogens) | fixed |

## Figures

| # | figure | problem | fix | status |
|---|---|---|---|---|
| 1 | fig:hydro-propagation-steps-form | termination box unconnected; steps unnumbered; not cited | dashed arrow to termination; "step 1/step 2" labels; cited in text | fixed |
| 2 | fig:hydro-halogenation-profiles (new) | quantitative selectivity had no picture | two-panel energy profile (Cl early TS, Br late TS) drawn to the text's 3/10/15 kJ estimates; labels kept inside panels after a first render showed overlaps | fixed |
| 3 | fig:hydro-stereoselective-reduction-alkynes | names in a separate line far from the structures ("cis (top) trans (bottom)"); not cited | two rows, names under each structure with \chemname, syn/anti noted; cited | fixed |
| 4 | fig:hydro-addition-bromine-through | curly arrow drawn from a text label instead of Br-; "bromonium ion" label crossed by the arrow; no arrows for bromonium formation; ambiguous stereo | redrawn in pure TikZ (now \tikzfig): edge-on alkene with wedges, curly arrows π -> Br and Br-Br -> Br, Br- lone pair -> C and C-Br+ -> Br+, anti product with consistent wedges | fixed |
| 5 | fig:hydro-markovnikov-profile (new) | Markovnikov argued without an energy picture | profiles for 1° vs 2° cation; labels moved off the curves after render | fixed |
| 6 | fig:hydro-saytzeff-elimination-2 | minor product on a separate floating line; not cited | one scheme line with names under each structure (\chemname, \chemnameinit) ; α-H counts moved to caption; cited | fixed |
| 7 | HBr mechbox | checked: arrows from π bond and H-Br bond, carbocation and Br- correct | kept | fixed |
| 8 | peroxide-effect mechbox | equations only | fish-hook drawing (three fish-hooks for Br• addition) added | fixed |
| 9 | fig:hydro-ozonolysis-cuts-c | names hand-spaced under structures; not cited | \chemname; cut bond in crimson; cited | fixed |
| 10 | fig:hydro-hydration-propyne-water | "333 K" condition overlapped the enol's H3C; names hand-spaced | longer arrow, conditions split above/below, \chemname; cited | fixed |
| 11 | fig:hydro-system-benzene-sideways | left panel mixed a top view of the ring with in-plane p lobes (wrong perspective; lobes overlapped ring bonds) | ring drawn in perspective with vertical p lobes (back lobes behind the ring); now \tikzfig; cited | fixed |
| 12 | EAS mechbox drawing | no curly arrows; + sign touched the bracket | arrows added; deprotonation step drawn; arenium ions checked: no double bond to the sp3 carbon in any structure | fixed |
| 13 | fig:hydro-eas-profile (new) | no energy profile for EAS | profile with the (not followed) addition branch | fixed |
| 14 | fig:hydro-oh-directs-ortho | only two *para* structures shown with "..."; *ortho* claimed in caption but not drawn or mentioned; O+ charge overlapped the column title | redrawn: all four *para* structures and three *meta* structures, key structures annotated; caption says *ortho* is analogous; checked every ring bond count and sp3 carbon | fixed |
| 15 | fig:hydro-nitro-directs-meta (new) | caption of the phenol figure argued -NO2 with no drawing | new figure: *para* (three structures, the adjacent-charge one in crimson) and *meta* (three) arenium ions of nitrobenzene, N+(=O)O- drawn | fixed |
| 16 | all figures | none of the 8 original figures was cited in the text | every figure cited with Figure~\ref | fixed |

## Notation

| # | where | problem | fix | status |
|---|---|---|---|---|
| 1 | Kharasch mechbox | `\Delta` inside `\mathrm` printed as a black box | moved outside \mathrm (`\xrightarrow{\Delta}`); whole file grepped: no Greek inside \mathrm | fixed |
| 2 | halogenation equations | `h\nu` inside \mathrm printed as "h°" | `\xrightarrow{h\nu}` outside \mathrm | fixed |
| 3 | throughout | 33 stylecheck issues (em dashes) | all removed; stylecheck 0 | fixed |
| 4 | benzene structure | hard-coded "Chapter 3" | \chref{ch:electronic} | fixed |
| 5 | combustion | ΔcH without ° | Δ_c H° | fixed |
| 6 | acetylide | "sodium acetylide" alongside IUPAC prose | "sodium ethynide (acetylide)" | fixed |
| 7 | tables | three untitled raw `center` tables | labelled, cited tableboxes (tab:hydro-relative-reactivity, -eas-electrophiles, -directing-effects) plus the new energetics table | fixed |

## Coherence

| # | where | problem | fix | status |
|---|---|---|---|---|
| 1 | opening | no "What this chapter does" motivbox | added, with links to ch:orgfound, ch:isomerism, ch:electronic, Vol I ch:thermo and ch:bonding, and forward links | fixed |
| 2 | section openings/closings | sections began and ended abruptly | bridging sentences at each part (alkanes -> alkenes -> alkynes -> aromatics) | fixed |
| 3 | boxes | 6 boxes with empty titles; "Worked example" text not in exboxes | all titled; 11 exboxes | fixed |
| 4 | alkene structure/preparation | one subsection mixed structure and preparation | split into sec:hydro-alkene-structure and sec:hydro-structure-preparation (label kept: cited from ch07) | fixed |
| 5 | labels cited from other chapters | sec:hydro-structure-sources-preparation, -structure-preparation, -free-radical-halogenation, -electrophilic-addition-master, -electrophilic-aromatic-substitution, -directive-influence-substituents | all kept unchanged | fixed |
| 6 | Summary | empty (TODO) | 11 bold-led items and "What to carry forward" with \chref links | fixed |
| 7 | beyondbox (carcinogens) | NCERT includes carcinogenicity of benzene/PAHs, so it is not "beyond the syllabus" | changed to remarkbox titled "Carcinogenic aromatic hydrocarbons" | fixed |

## Problems

| # | where | problem | fix | status |
|---|---|---|---|---|
| 1 | all 12 problem types | no \tell, no \trap | written for each | fixed |
| 2 | 4-2, 6-1, 7-1, 12-1 (NEET) | open questions without options, or answers without reasons | given four options; every solution states the letter and the reason | fixed |
| 3 | 2-2, 2-3 | °C; "tert-butyl chloride" only | 298 K / 400 K; IUPAC name added | fixed |
| 4 | Practice | 8 problems (gate needs 10); answer 3 had a malformed nested list | 16 problems (added Kolbe electrodes, bromination energetics, butane bromination 98%, Br2 stereo, Hückel, synthesis of 4-nitrobenzoic acid, chlorobenzene rate vs position, C5H8 identification); answers same count and order, all recomputed | fixed |
| 5 | numbers | verify every number | recomputed: 56/44%, 96.5%, 36%, 99.4%, r = 3.857 -> 3.9, 2-methylbutane distribution, 10 L, n = 4, C3H6 (60 + 30 = 90 mL check), K = 10^13 and 5×10^-10, 55.5/47.9 kJ/g, step enthalpies, 98.2% | fixed |

No `owner` items.

## Class-10-ready enrichment of the whole main text (2026-12-09)

Same brief as Vol I ch01. Two writers (alkanes and alkenes; alkynes and aromatics). All existing content, labels and
numbers kept; every new number recomputed in Python.

| # | where | change | status |
|---|---|---|---|
| H1 | alkanes | Conformations subsection with Newman reading method (Figure hydro-propane-newman, 14 kJ/mol barrier); why hydrogenation needs a metal; photon-energy toolkit and example; radical selectivity by counting, shares toolkit, 2-methylpropane example; combustion and soot by %C | fixed |
| H2 | alkenes | π cloud and electrophiles (Figure hydro-pi-cloud-electrophile); HBr mechanism arrow by arrow; Markovnikov from hyperconjugation with method box; peroxide effect by radical stability; find-the-alkene method and examples | fixed |
| H3 | alkynes | Linearity and bond energies; carbide example; acidity by s-character (Table hydro-ch-acidity); why additions are slower; keto–enol energy example | fixed |
| H4 | aromatics | Resonance energy derivation; Hückel conditions explained; add-or-substitute estimate (Figure hydro-add-or-substitute); how each electrophile is made; directing effects from arenium ions (Figure hydro-methyl-directs-ortho), method box, rate ranking | fixed |
| H5 | correctness | HBr mechanism and Figure hydro-addition-bromine-through: arrows now start at a drawn lone pair, not at a Br⁻ label; Figure hydro-markovnikov-profile label overlaps fixed; benzo[a]pyrene history; δ moved outside \mathrm | fixed |
| H6 | every section | Check-your-understanding box | fixed |
