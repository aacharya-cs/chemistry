# Review log: Volume II, Chapter 8, Aldehydes and Ketones

Full review and upgrade pass, 2026-12-06. File: `chapters/vol2/ch08-carbonyls.tex`; figures
`figures/vol2/carbonyl_*.tex`; source `sources/Organic_Chemistry_source/src/08a.md`, `08b.md`.

Census before: defbox 0, keybox 1, ideabox 1, reactionbox 2, mechbox 3, tablebox 0, exbox 0, archetype 8,
misconception 1, motivbox 0, figure 4, words 3638.
After: defbox 1, keybox 1, ideabox 2, reactionbox 2, mechbox 7, tablebox 2, exbox 14, archetype 8,
misconception 5, motivbox 1, figure 9, words 12152.

No content was deleted. One block was moved: the haloform reaction went from the oxidation section to the
α-hydrogen section, because its mechanism goes through the enolate (see Coherence). Gate:
`python3 tools/qualitygate.py chapters/vol2/ch08-carbonyls.tex` prints PASS. The single-chapter build
`tools/chapter.sh vol2/ch08-carbonyls` gives 0 errors and 0 overfull boxes.

## Correctness

| # | where | problem | fix | status |
|---|---|---|---|---|
| 1 | Keybox (reactivity order) | Gave \(\mathrm{C_6H_5CHO \approx CH_3COCH_3}\). Hydration constants (about 10^-2 against 1.4×10^-3) put benzaldehyde about 10 times higher | Order is now HCHO > CH3CHO > C6H5CHO > CH3COCH3 > CH3COC2H5 > C6H5COCH3 > C6H5COC6H5, supported by the new hydration figure. The keybox also gets a title | fixed |
| 2 | Practice 2 and its answer | "Benzaldehyde ≈ propanone < ethanal": the question did not determine the answer (a tie in an ordering question) | Question now uses benzaldehyde, acetophenone, ethanal. Answer: acetophenone < benzaldehyde < ethanal, with the reason | fixed |
| 3 | Fig. carbonyl-group-resonance | δ+ and δ− were typed inside chemfig atoms, so they went into \mathrm and printed as the ligature "ffi", and the C=O of the hybrid was obscured | Redrawn with `\charge` labels outside \mathrm, lone pairs on O, and a curly arrow from π to O | fixed |
| 4 | Wolff–Kishner equation; aldol equation | Δ inside \mathrm in \xrightarrow printed as a black box. The Wolff–Kishner line was also 72 pt overfull | Δ moved outside \mathrm; Wolff–Kishner equation displayed | fixed |
| 5 | Practice answer 3 | The nested enumerate held (a), (b) and (c) in a single item, so (a) was labelled and (b), (c) ran on inline | Rewritten as one item with (a), (b), (c) inline, and formulae added | fixed |
| 6 | Example ex:carbonyl-choose-reduction (d), new | A first draft used HOCH2CH2COCH3 (a β-hydroxy ketone) for Wolff–Kishner. Hot KOH would eliminate the β-OH (E1cB) | Substrate is now 5-hydroxypentan-2-one (γ-OH), which gives pentan-1-ol. The text says why the OH survives and why Clemmensen fails (ZnCl2 from the zinc turns the alcohol into a chloride) | fixed |
| 7 | Fehling: aromatic aldehydes negative | The answer to practice 4 gave a confident causal explanation that is not settled chemistry | Kept the usual explanation, but said honestly that the full reason is not settled and the result should be learned as an experimental fact (text and answer 4) | fixed |
| 8 | Arch. 7, problem 7-3 | 2,2-Dimethylpropanal was labelled JEE Advanced but is recall-level | Relabelled JEE Main. New JEE Advanced problem 7-4 (C6H5CDO in NaOH gives C6H5CD2OH: evidence for direct hydride transfer) | fixed |
| 9 | Propene dipole (new comparison) | Checked: 0.37 D measured | Text says "about 0.4 D" | fixed |
| 10 | Recomputed in Python | HCN: Ka = 10^-9.3 = 5.0e-10; [CN-] in 0.10 M = 7.1e-6 M (0.007%); ratio at pH 9.3 = 7.06e3. Hydrate fractions 99.96%, 52%, 0.14%. 10^(50−19) = 10^31; K(enolate) = 10^-3.3 = 5e-4. Ag from 1.16 g propanal = 4.31 g. CHI3 from 0.58 g propanone = 3.93 g. C15H12O (chalcone) and C17H14O (dibenzalacetone) formulae. DoU of C8H8O = 5. Oxidation numbers −1, +1, +3, 0, +2. pH-rate curve maximum at pH 4.25 (normalising constant 3.053e-4). Tollens' and Fehling's ionic equations balanced in atoms and charge. Boiling-point data agree with NCERT (273, 281, 322, 329, 370 K) | none needed | fixed |
| 11 | Data consistency with other chapters | pKa of HCN: Vol I ch06 uses 9.3, so 9.3 is used here. Ethane pKa about 50 as in Vol II ch01. C=O 121 pm as in ch09 (acids) and ch03. Pauling electronegativities O 3.5, C 2.5, B 2.0, Al 1.5, H 2.1 (NCERT) | consistent | fixed |
| 12 | Problem solutions checked for uniqueness | 8-2: listed every C5H10O ketone (pentan-2-one, 3-methylbutan-2-one, pentan-3-one). 8-3: excluded phenylethanal and the methylbenzaldehydes. 8-1: excluded propanal. Practice 13: 2-methylpropanal is the only branched C4H8O aldehyde. Its aldol (3-hydroxy-2,2,4-trimethylpentanal) has no α-H on C2, so it cannot dehydrate | Solutions state the elimination | fixed |

## Explanation and foundations

| # | where | problem | fix | status |
|---|---|---|---|---|
| 13 | 8.1.1 Structure | Three sentences: hybridisation and polarity stated, not explained. No link to the π bond of Vol I | Rewritten from the question "why does C=O behave oppositely to C=C?". Covers sp2 C and O, the σ framework, sideways p overlap (linked to ch:bonding sec:bond-pi-bond), lone pairs in the plane, trigonal planar, 121 vs 143 pm, Pauling values, why the π bond polarises most, major and minor resonance contributors, and 2.9 D against 0.4 D for propene. New ideabox "Two ends, two roles", a misconception (C=O does not add Br2 like C=C), and a defbox for aldehyde and ketone | fixed |
| 14 | Naming | No naming at all; the text only deferred to ch:orgfound | New subsection 8.1.2: IUPAC rules (-al, -carbaldehyde, -one, lowest locant), a tablebox of common and IUPAC names (tab:carbonyl-common-names), and a worked example | fixed |
| 15 | 8.1.3 Preparation | A bare list with no organising idea | Intro paragraph: oxidise up or reduce down, and the problem of stopping at the aldehyde. Reasons added for PCC versus dichromate (distilling off the aldehyde), Markovnikov hydration through the enol, the gem-diol in benzal chloride hydrolysis, and why Friedel–Crafts acylation stops at one group. New worked example: choosing a preparation | fixed |
| 16 | Physical properties | Dipole–dipole forces asserted. No uses (NCERT has a uses section) | Explains the δ+/δ− attraction, why C–H cannot hydrogen-bond, ketone vs aldehyde b.p., solubility via H-bond acceptance, formalin. New connection box on uses | fixed |
| 17 | 8.2.1 Mechanism | No reason why nucleophiles attack carbon from above or below, or at about 107° | New paragraph and figure: the π* lobe is largest on C, the filled π cloud on O repels, giving about 107° (Bürgi–Dunitz, name flagged as not examined). Consequences: sterics, and attack from either face (racemic cyanohydrins) | fixed |
| 18 | 8.2.1 | Reversibility not discussed. Acid and base catalysis given in one sentence | New paragraph: reversible for weak-base nucleophiles (CN-, HSO3-, H2O, ROH), irreversible for H- and R-. Acid catalysis explained (protonated C=O+H); strong anionic nucleophiles need none, neutral ones need acid | fixed |
| 19 | Reactivity of aldehydes vs ketones | Sterics and electronics given in one sentence each. Aromatic effect asserted | New subsection 8.2.2: steric (crowding in the approach and the 120° to 109.5° change) and electronic (+I, hyperconjugation; +R of aryl lost on going sp3). Quantified by hydration constants (new figure and worked example "How much hydrate?"). New misconception (benzaldehyde is not more reactive than ethanal). Chloral hydrate explained | fixed |
| 20 | HCN | Base catalysis asserted | Mechbox with curly arrows (CN- attack; HCN protonates the alkoxide and regenerates CN-, so the base is a true catalyst). Worked example quantifying [CN-] with and without base (link to ch:equilibrium). Racemic product explained | fixed |
| 21 | Bisulphite | No mechanism or reason for the substrate scope | S is the nucleophile, then proton shift. The bulky group explains why only aldehydes, methyl ketones and small cyclic ketones react. Why the adduct separates and why acid or alkali reverses it | fixed |
| 22 | Grignard | One line | Points to the mechanism in ch:alcohols. New worked example: planning a Grignard synthesis backwards from the carbonyl side | fixed |
| 23 | Hydrates and acetals | Acid's role and reversibility not explained | Two jobs of the acid, the oxocarbenium cation stabilised by OR', removing water to drive acetal formation, why the cyclic ketal is favoured, why acetals protect | fixed |
| 24 | Ammonia derivatives | Mechanism and the pH optimum given in two sentences | Mechbox (two rows: addition to the carbinolamine; acid-assisted loss of water to the iminium and then C=N). pH explanation and a new pH-rate figure. Why 2,4-DNP does not react with acids or esters. New worked example on counting oximes. Table converted to a labelled, cited tablebox | fixed |
| 25 | Reduction | Hydride delivery stated; NaBH4 vs LiAlH4 asserted ("milder") | New exbox on oxidation levels (links ch:redox). Mechbox for NaBH4 (arrow from the B–H bond; four hydrides per BH4-). Electronegativity argument for Al–H vs B–H; full selectivity lists; why hydrides do not reduce C=C. Clemmensen ("mechanism not needed", stated) and Wolff–Kishner (N2 driving force, enthalpy and entropy). Worked example on choosing the reagent. New misconception ("LiAlH4 is always better") | fixed |
| 26 | Oxidation and tests | Why aldehydes oxidise easily not explained; reagents not described | C–H on the carbonyl carbon, oxidation number +1 → +3, the hydrate route, air oxidation of benzaldehyde. Popoff's rule with a worked case (butanone gives 2 CH3COOH). How Tollens' and Fehling's reagents are made and why the ligand is needed. Schiff's reagent noted. Worked example telling four compounds apart | fixed |
| 27 | α-H acidity | pKa stated; no mechanism arrows; misconception about which H is α missing | Defines α, β. Explains via the p orbital overlapping the π system and charge on O. Worked example (10^31; K = 5e-4 with OH-, so only a trace of enolate) links ch:equilibrium. New misconception: the aldehydic H is not an α-H | fixed |
| 28 | Haloform | No mechanism | Mechbox (two rows): enolate attacks I2, done three times faster each time (−I); OH- adds and CI3- leaves; proton transfer. Ideabox titled and extended (why ethanoic acid and esters are negative). Worked example: mass of iodoform | fixed |
| 29 | Aldol | Mechanism in words only | Mechbox with curly arrows (enolate formation; attack on the second ethanal; protonation). Dehydration explained (conjugation, E1cB in words). Reversibility for ketones. Worked examples on propanal (branch as the tell-tale) and Claisen–Schmidt 1:1 vs 2:1 | fixed |
| 30 | Cannizzaro | Mechanism in words only | Mechbox with curly arrows, including the hydride shift from the C–H bond. Oxidation numbers +1 → +3 / −1. Evidence (second order in aldehyde; D2O experiment). Worked crossed-Cannizzaro example | fixed |
| 31 | Electrophilic substitution | One sentence | −R resonance explained (positive charge at o/p), examples (3-nitrobenzaldehyde, 3-bromoacetophenone), link back to Friedel–Crafts acylation | fixed |

## Figures

| # | where | problem | fix | status |
|---|---|---|---|---|
| 32 | Fig. carbonyl-group-resonance | Ligature garbage for δ (item 3); no lone pairs; no arrow; labels misaligned under the structures | Redrawn as a tabular with aligned labels, lone pairs, curly arrow, δ via \charge | fixed |
| 33 | Fig. carbonyl-boiling-points-compounds | Tick labels "methoxyethane (60)" and "propanal (58)" overlapped; the "−0.5" label sat on the axis line | Two-line tick labels with struts, a zero grid line, explicit point labels, a note on molar mass. Values checked against NCERT | fixed |
| 34 | Fig. carbonyl-enolate-ion-because | No curly arrows (only a reaction arrow); labels under the scheme not aligned with the structures; caption had an em dash | Redrawn: OH- lone pair to α-H, C–H bond pair to carbon, enolate resonance arrows, α-H in crimson, aligned labels. Caption rewritten (charge on O is the larger contributor; enolate reacts at C) | fixed |
| 35 | Fig. carbonyl-two-classic-tests | Checked: equations balance; the oxidation-state change was not shown | Added oxidation-number lines (C +1→+3; Ag +1→0; Cu +2→+1). Caption tells the reader to check the balance | fixed |
| 36 | Mechbox nucleophilic addition | The Nu- arrow crossed the R bond (carbonyl drawn horizontally with R at 150°/210°); no lone pair on Nu | Carbonyl redrawn with O up and R, R' below; lone pair on Nu; arrows clear | fixed |
| 37 | Mechanism drawings (HCN, imine, NaBH4, haloform, aldol, Cannizzaro) | Missing (words only) | Drawn in chemfig with curly arrows. Each rendered at 150–220 dpi and checked: arrows start at lone pairs or bonds (hydride from C–H and B–H bonds), C/H counts, charges. A first render had the HO- arrow starting at H, because chemfig names only the first sub-atom of "HO". Fixed with `@{oh}{HO^{-}}` | fixed |
| 38 | New figures | Orbital picture, nucleophile approach (107°), hydration constants, pH-rate profile and reaction map did not exist | Added carbonyl_orbital_picture, carbonyl_nucleophile_approach, carbonyl_hydration_constants, carbonyl_ph_rate_profile, carbonyl_reaction_map. Each rendered and re-rendered after fixing overlaps (approach figure: plane label, π* label and arrow overlapped at first; reaction map: boxes touched; pH plot: legend covered the curve) | fixed |
| 39 | All figures | None was cited in the text | Every figure is cited where it should be looked at; captions say what to notice | fixed |

## Notation

| # | where | problem | fix | status |
|---|---|---|---|---|
| 40 | Whole chapter | stylecheck found 14 issues, nearly all em dashes (---) in text and captions | Replaced by commas, colons or new sentences | fixed |
| 41 | Rosenmund, Stephen headings | "From acyl chlorides --- Rosenmund" | "From acyl chlorides: Rosenmund reduction" | fixed |
| 42 | Prose | "e.g." in the Friedel–Crafts item | "for example" | fixed |
| 43 | Symbols | δ+/δ− now in math outside \mathrm; p\(K_a\) everywhere; Δ outside \mathrm; °C used only for physical data (boiling points), K for reaction conditions (573 K, 470 K) | consistent | fixed |
| 44 | Names | IUPAC names with common names given alongside (acetone (propanone), crotonaldehyde, mesityl oxide, diacetone alcohol, chalcone, dibenzalacetone) | consistent | fixed |

## Coherence

| # | where | problem | fix | status |
|---|---|---|---|---|
| 45 | Opening | No "What this chapter does" motivbox | Added, with links back (ch:bonding, ch:orgfound, ch:alcohols, ch:hydrocarbons, ch:electronic, ch:equilibrium, ch:redox, ch:isomerism) and forward (ch:acids, ch:amines, ch:biomolecules) | fixed |
| 46 | Section structure | The haloform reaction sat under oxidation, but its mechanism needs the enolate, which was introduced later | Moved to a new subsection after α-H acidity (sec:carbonyl-haloform). The third part is now "Reduction and Oxidation" and a fourth part "The α-Hydrogen, and Aldehydes Without One" (sec:carbonyl-part-alpha-hydrogen) holds acidity, haloform, aldol, Cannizzaro and ring substitution. All old labels are kept (ch11 cites sec:carbonyl-addition-hcn-bisulphite) | fixed |
| 47 | Section openings and endings | Sections began without saying why they came next | Each part and new subsection opens with its question; the chapter closes with the reaction map grouping every reaction under three ideas | fixed |
| 48 | Summary | Empty (TODO) | Nine bold-led items and a "What to carry forward" paragraph with \chref links | fixed |
| 49 | Boxes | Two boxes had empty titles (keybox, ideabox); the ammonia-derivative table was an unlabelled `center` | Titled; tablebox with label, cited | fixed |

## Problems

| # | where | problem | fix | status |
|---|---|---|---|---|
| 50 | All 8 problem types | No \tell and no \trap | Written for each, with a specific trap (stopping at the right level; ring is +R; end-to-end aldol; aldehydic H is not α; listing all isomers) | fixed |
| 51 | MCQ solutions | Several gave the letter only (1-1, 1-2, 2-1, 3-1, 4-1, 5-1, 7-1) | Each now gives the reason | fixed |
| 52 | 4-2 | Open "which reagent" question had two defensible answers (NaBH4, LiAlH4) | Rewritten as an MCQ with one answer | fixed |
| 53 | Arch. 4 | No JEE Advanced problem | New 4-4: NaBH4 vs LiAlH4 on ethyl 4-oxopentanoate | fixed |
| 54 | Practice | Only 8 problems, not graded to demanding | 14 now: added a test to distinguish benzaldehyde from acetophenone, NaBH4 vs LiAlH4 solvent, mass of silver (4.31 g), ethanal to butan-1-ol, 2-methylpropanal aldol (no dehydration), Claisen–Schmidt 1:1 vs 2:1. Answers in the same order and number | fixed |

## Owner items

None. The chapter cites section labels in other chapters (sec:bond-pi-bond, sec:bond-bond-polarity,
sec:elec-makes-acid-strong, sec:alc-grignard-reagents-building, sec:hydro-directive-influence-substituents).
If those labels are renamed in their own passes, these references must follow.

## Class-10-ready enrichment of the whole main text (2026-12-09)

Same brief as Vol I ch01. Two writers. All existing content, labels and numbers kept; every new number recomputed.

| # | where | change | status |
|---|---|---|---|
| K1 | structure, preparation | Planarity and polarity from MOs (Figure carbonyl-pi-mo-levels), dipole estimate; naming reasons; oxidation ladder and why PCC stops | fixed |
| K2 | nucleophilic addition | Arrow reasons; acid-catalysed mechanism; nucleophile-family table and ideabox; aldehyde vs ketone with energy profile (Figure carbonyl-addition-energy-profile); bisulphite and acetal mechanisms; free-hydroxylamine toolkit and pH example | fixed |
| K3 | reduction, oxidation, α-H | Hydride strength; reducing-agent choice table; Tollens/Fehling half-equations; enolate acidity (Figure carbonyl-enolate-orbitals); haloform logic; crossed-aldol count (4 aldols, 12 stereoisomers); Cannizzaro hydride transfer | fixed |
| K4 | correctness | Hydration-constants caption "factors between about 7 and 2000" (was "ten to a thousand"), label overlap fixed; boiling-point caption ranges corrected; HCN excess-base reason made precise; aldol α-H "doubly activated" corrected; "an aldolase"; Cannizzaro explanation rewritten | fixed |
| K5 | every section | Check-your-understanding box | fixed |
