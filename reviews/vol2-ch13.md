# Review log: Volume II, Chapter 13, The Road Map: Conversions, Named Reactions and Practical Tests

Full review and upgrade pass, 2026-12-06. File: `chapters/vol2/ch13-road-map.tex`; figures
`figures/vol2/roadmap_*.tex`. Checked against chapters 4-11 of Volume II as they stood on 2026-12-06
(ch07 re-read after the scratch-file collision was repaired).

Census before: defbox 0, ideabox 1, reactionbox 1, tablebox 0, exbox 1, archetype 4, misconception 0,
motivbox 0, figure 2, words 2554.
After: defbox 1, ideabox 2, reactionbox 1, tablebox 13, exbox 7, archetype 4, misconception 5, motivbox 1,
figure 7, words 9898. `qualitygate.py` PASS; build 0 errors, 0 overfull boxes.

## Correctness

| # | where | problem | fix | status |
|---|---|---|---|---|
| 1 | Opening | "Nothing here is new": false, since the ceric ammonium nitrate, Schiff's, nitroprusside, Molisch, biuret, ninhydrin and xanthoproteic tests appear in no earlier chapter | Opening says which tests are new; a new subsubsection explains the chemistry of each | fixed |
| 2 | Chain-length table, haloform row | "RCOCH3 + I2/NaOH -> RCOOH + CHI3": the product in alkali is the carboxylate | Now RCOO^- + CHI3 (acid only after acidification); carbon fate column added | fixed |
| 3 | Chain-length table | "Wurtz, Kolbe doubles" and "aldol doubles" overclaimed: doubling only for two identical groups / a self-aldol; "RMgX + R'CHO: many" vague | Rows reworded ("two equal groups joined", "self-aldol doubles", "joins a whole second chain"); RMgX + R'CN and the ring reactions that add carbon (FC, Gattermann-Koch, Kolbe-Schmitt, Reimer-Tiemann, CuCN) added | fixed |
| 4 | Fig. aliphatic network | Alkene -> alcohol labelled "or B2H6" (incomplete: H2O2/OH- missing; regiochemistry not stated) | Label gives both routes with Markovnikov / anti-Markovnikov | fixed |
| 5 | Fig. aliphatic network | Ether formation from ROH by H2SO4 413 K shown for any R-O-R' | Label says R = R', 1 deg | fixed |
| 6 | Reagent table | "CHCl3/KOH" for both carbylamine and Reimer-Tiemann: the conditions differ (alcoholic KOH vs aqueous NaOH) | Separate rows with the right base | fixed |
| 7 | Reagent table | "AlCl3 ... isomerisation" listed without the HCl co-catalyst and outside the chapters' use | Dropped from the dictionary (FC catalyst kept) | fixed |
| 8 | Reagent table, hot KMnO4 | Side-chain oxidation stated without the benzylic-H condition | Condition added, with the products of C=C cleavage (=CH2 -> CO2, RCH= -> RCOOH, R2C= -> ketone) as in ch05 | fixed |
| 9 | Named reactions, Dow | Pressure (300 atm) and acidification missing | Added, as in ch06/ch07 | fixed |
| 10 | Prob 1-2 | Solution gave two answers (NaHCO3 "or" FeCl3) to a one-answer question | Rewritten as MCQ with one correct option and reasons (pKa 4.20 vs about 10) | fixed |
| 11 | Hinsberg rows | "1 deg dissolves; 2 deg insoluble" ambiguous (what dissolves, in what) | "sulphonamide soluble / insoluble in KOH; 3 deg no reaction", as ch10 | fixed |
| 12 | Practice answer 1 | Nested enumerate had one item holding (a)-(d) inline (structural bug) | Flattened to inline (a)-(d) | fixed |
| 13 | Recomputed (Python) | Oxidation numbers CH4 -4, CH3OH -2, HCHO 0, HCOOH +2, CO2 +4; acetanilide yield (93.13, 135.17 g/mol; 0.0537 mol; 7.26 g; 80%); iodoform from 2.32 g propanone (0.0399 mol, 15.7 g); DoU of C8H8O = 5; all carbon counts in figures and problems | as stated | fixed |
| 14 | All reactions, conditions, tests | Checked against ch05-ch11 as they stand: Ni 523-573 K, Lindlar/Na-NH3, Hg2+ 333 K, nitration 323-333 K, Dow 623 K/300 atm, H2SO4 443/413 K, Cu 573 K, Lucas times, Kolbe 400 K 4-7 atm, Reimer-Tiemann 340 K, Rosenmund, Stephen, DIBAL-H, R2Cd, Clemmensen, W-K, HVZ, Hofmann, Gabriel, Mendius, diazotisation 273-278 K, Sandmeyer/Gattermann/Balz-Schiemann, coupling pH | All agree | fixed |

## Explanation and foundations

| # | where | problem | fix | status |
|---|---|---|---|---|
| 15 | Whole chapter | A bare list: maps, tables and tests with no organising idea and no explanation of any arrow | New subsection "Four questions to ask of any reaction" (nucleophile/electrophile, oxidation level, carbon count, regio/stereo), with a Key idea | fixed |
| 16 | New | No concept tied oxidation/reduction reagents together | defbox "Oxidation level of a carbon atom", linked to oxidation number (ch:redox) with exbox ex:roadmap-oxidation-level and a misconception (hydration is not oxidation) | fixed |
| 17 | 13.1.2 aliphatic hub | Map shown without a word on why each arrow works | Bullet list explaining each leg with \chref + \ref back to the explaining section; exbox ex:roadmap-move-group (2-bromopropane -> 1-bromopropane via the alkene switch) | fixed |
| 18 | New 13.1.3 oxidation ladder | Carbonyl/acid chemistry was crammed into the one map | New subsection and figure; selectivities explained (PCC vs dichromate, Tollens' vs Fehling's, NaBH4 vs LiAlH4, Clemmensen vs W-K, Rosenmund/Stephen/DIBAL-H); misconception on NaBH4 vs LiAlH4 | fixed |
| 19 | 13.1.4 aromatic network | Two sentences only | Explains the two hubs, directing effects, protection by acetylation, removal of NH2; exbox ex:roadmap-order-steps (4- and 3-nitroaniline); misconception on order of steps (nitrobenzoic acids) | fixed |
| 20 | 13.1.5 chain length | Table without saying where carbon comes from or goes | Paragraphs explaining each, two worked figures, table with "where the carbon goes" column (tab:roadmap-chain-length), misconception Hofmann vs LiAlH4, exboxes for ascent (propene -> butan-2-one, with check) and descent (ethanoic acid -> methanamine / methane) | fixed |
| 21 | Tests | Tests listed without the chemistry for those new to the book | "The chemistry of the tests met for the first time here": CAN, Schiff's, nitroprusside, Molisch, biuret, ninhydrin, xanthoproteic, acrolein (fats test added) | fixed |
| 22 | Tests | No link to element detection | Paragraph on Lassaigne's test (ch:purification) as the first practical step | fixed |
| 23 | Connection box on test order | Order asserted, not justified | New subsubsection explains why acids/phenols/amines are removed first (Na and bromine water are not specific); new figure; misconception on bromine water and sodium; exbox ex:roadmap-four-bottles | fixed |
| 24 | Lab preparations | Conditions given without reasons; o-isomer removal and ethanol oxidation step in iodoform missing | Reasons added (low T, recrystallisation, mild acid for coupling, hypoiodite oxidises ethanol first); exbox ex:roadmap-yield | fixed |
| 25 | Syllabus statement | Undated | Dated (2024) and scoped (JEE Main/NEET unit; CBSE adds carbohydrate, fat, protein tests) | fixed |

## Figures

| # | where | problem | fix | status |
|---|---|---|---|---|
| 26 | Fig. aliphatic network (old) | Labels \tiny (about 5.3 pt), below 6.5 pt | Redrawn at \scriptsize (about 7.4 pt) | fixed |
| 27 | Fig. aliphatic network (old) | PCC label missing: the ROH -> RCHO and RCHO -> ROH arrows overlapped and only "NaBH4" showed | Carbonyl chemistry moved to the new oxidation-ladder figure with separated paired arrows, each labelled | fixed |
| 28 | Fig. aliphatic network (old) | Alkyne -> ketone arrow ran straight through the R-O-R' box; O3/Zn arrow crossed the K2Cr2O7 arrow; Williamson curve and LiAlH4 curve crossed four arrows | Map split into three: hub (roadmap_aliphatic_conversion_network), oxidation ladder (roadmap_oxidation_ladder), carbon ascent/descent; no crossings | fixed |
| 29 | Fig. aliphatic network (old) | Caption promised Grignard additions that were not drawn; ozonolysis drawn to ketone only; no route to alkynes; Lindlar only (no Na/NH3) | Grignard reactions drawn in roadmap_carbon_ascent; ozonolysis labelled "RCHO and/or RCOR'"; vic-dibromide route to alkyne and Na/liq. NH3 (trans) added | fixed |
| 30 | Fig. aromatic network (old) | scale=0.86 with \tiny labels (about 4.5 pt); "CuX, KI, HBF4, CuCN, H3PO2" lumped on one arrow so reagent and product could not be matched; soda-lime and Zn-dust curves crossed other arrows | Split into roadmap_aromatic_conversion_network (benzene hub) and roadmap_diazonium_phenol (one arrow per replacement, each labelled); no scaling; no crossings | fixed |
| 31 | Fig. aromatic network (old) | Missing: dinitration (meta), Gattermann-Koch, Dow conditions on the arrow, tribromophenol, Kolbe/Reimer-Tiemann conditions | All drawn with conditions | fixed |
| 32 | New figures | Chain length, testing scheme had no pictures | roadmap_carbon_ascent, roadmap_carbon_descent (concrete compounds with carbon counts in bold), roadmap_test_scheme (decision flow) | fixed |
| 33 | All 7 figures | Audited at 150 dpi after every change: every node and arrow present, labels on the right arrows, no overlaps or clipping, text >= 6.5 pt; all converted from \figinput to cached \tikzfig (no # parameters); every figure cited in the text | as stated | fixed |
| 34 | Hub and ladder | Paired vertical arrows with labels on one side were ambiguous | Down/up arrows in the labels, explained in text and caption; ladder caption notes RCH2R' (level 0) is in the third column only for space | fixed |

## Notation

| # | where | problem | fix | status |
|---|---|---|---|---|
| 35 | Throughout | Hard-coded chapter numbers ("Chapters 5 to 12", table columns "5, 6", "(7)") | \ref{ch:...} / \chref and "Where" columns with \ref{sec:...} | fixed |
| 36 | Throughout | 4 em dashes | Removed | fixed |
| 37 | Line 48, Ex. move-group | Greek inside \mathrm (\delta+, \Delta) | Moved outside \mathrm | fixed |
| 38 | Tables | Unicode arrows in text tables; "2,4-dinitrophenyl-hydrazine" hyphenation; N-prefixes upright | \(\to\); "2,4-dinitrophenylhydrazine (2,4-DNP, Brady's reagent)"; \emph{N}- | fixed |
| 39 | Boxes | ideabox and exbox with empty titles | Titled | fixed |

## Coherence

| # | where | problem | fix | status |
|---|---|---|---|---|
| 40 | Opening | No motivbox; no links back (ch01-04, Vol I redox/equilibrium) or forward | motivbox "What this chapter does, and what it builds on" | fixed |
| 41 | Sections | Sections began without saying why they come next | Each part and subsection opens with its reason; maps ordered hub -> ladder -> aromatic -> chain length | fixed |
| 42 | Reference tables | One 33-row reagent table and one 30-row named-reaction table, both unlabelled and unbreakable | Split into labelled, cited tableboxes by function (reducing, oxidising, constant-level, aromatic/nitrogen) and by chapter; conditions-decide-product pairs in a notepanel | fixed |
| 43 | Summary | Missing (TODO) | 8 bold-led items and "What to carry forward" with \chref links | fixed |
| 44 | Cross-chapter | CAN, Schiff's (as aldehyde test), nitroprusside, Molisch, biuret, ninhydrin, xanthoproteic and acrolein tests are explained only in ch13; ch11 mentions only the iodine and Schiff's (glucose) tests, ch07 has no CAN test, ch08 no Schiff's test | Explained in ch13 (13.3.1). Recommend: ch11 (sec:bio-amino-acids / sec:bio-peptides-levels-protein) add the biuret, ninhydrin and xanthoproteic tests and Molisch in carbohydrates, and ch08 add Schiff's test, pointing to ch13 for the summary Resolved 2026-12-11: ch11 now explains biuret, ninhydrin, xanthoproteic and Molisch tests; ch08 explains Schiff's test; ch07 mentions CAN. | fixed (already resolved) |
| 45 | Cross-chapter | NH4HS/Na2S selective reduction of one nitro group (used in Ex. order-steps and Prob 3-3, a standard JEE route) appears in no earlier chapter | Introduced explicitly in ch13 as "met only here"; recommend ch10 (sec:amine-preparation-amines) mention it Resolved 2026-12-11: ch10 (sec:amine-preparation-amines) introduces NH4HS/Na2S selective reduction; ch13 now refers back to it. | fixed (already resolved) |

## Problems

| # | where | problem | fix | status |
|---|---|---|---|---|
| 46 | All 4 problem types | No \tell, no \trap | Added for each | fixed |
| 47 | Solutions | Several gave only a letter (1-1, 2-1) | Reasons added | fixed |
| 48 | Problem type 1 | Only NEET/JEE Main | New JEE Advanced 1-4 (acetophenone from C8H8O, DoU recomputed) | fixed |
| 49 | Prob 4-4 | Did not rule out isomers of C7H9N | Solution rules out benzylamine (no stable diazonium) and N-methylaniline (no carbylamine) | fixed |
| 50 | Practice | 8 problems (< 10), no numerical or oxidation-level items | 14 problems (oxidation levels, carbon counts, order of steps, test order, iodoform mass, allyl alcohol structure), answers same count and order | fixed |

## Class-10-ready enrichment of the whole main text (2026-12-09)

Same brief as Vol I ch01, adapted for a map chapter. One writer.

| # | where | change | status |
|---|---|---|---|
| M1 | map | "Why each arrow works" tables (aliphatic, ladder, aromatic) with a mechanism and a section reference per arrow | fixed |
| M2 | planning | New subsection with a planning method box, overall-yield toolkit, retrosynthesis Figure roadmap-retrosynthesis, six traps and nine fully reasoned conversions (carbon count checked) | fixed |
| M3 | correctness | Toluene route: 4-nitrotoluene must be separated from the 2-isomer before oxidation; Δ inside \mathrm printed as a box, fixed; haloform rows now point to sec:carbonyl-haloform | fixed |
| M4 | every section | Check-your-understanding box (conversion problems) | fixed |
