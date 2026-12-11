# Review log: Volume II, Chapter 4, Purification and Analysis of Organic Compounds

File: `chapters/vol2/ch04-purification.tex`; figures `figures/vol2/purif_*.tex`. Reviewed and upgraded 2026-12-06.
Every number was recomputed in Python (standard library); vapour-pressure data from the Antoine equation
(water, aniline, nitrobenzene, bromobenzene, benzene, toluene), checked against the normal boiling points.

Census (tools/census.py), before -> after: defbox 0 -> 2, keybox 5 -> 7, ideabox 1 -> 1, methodbox 0 -> 1,
derivbox 0 -> 3, exbox 4 -> 11, archetypes 7 -> 7 (25 problems), beyondbox 0 -> 1, misconception 2 -> 8,
remarkbox 0 -> 1, trapbox 0 -> 1, motivbox 0 -> 1, figures 6 -> 15, tikz 5 -> 14, words 3775 -> 9868;
practice problems 8 -> 12. Build: 0 errors, no overfull box over 1 pt; qualitygate PASS.

## Correctness

| # | where | problem | fix | status |
|---|---|---|---|---|
| C1 | Dumas keybox, Example, prob:purif-5-2, Problem Types method | Used 22 400 mL and 760 mm Hg (old 1 atm STP), against the owner's decision (STP 273.15 K, 1 bar, 22.7 L) | Rewritten with 750 mm Hg (1 bar) and 22 700 mL; Example recomputed (V_STP 42.5 mL, %N 17.46%, also checked via pV = nRT); prob 5-2 40 mL at STP: 20% -> 19.7%; remarkbox explains that the old 760/22 400 pair gives the same % if used consistently and warns against mixing them | fixed |
| C2 | prob:purif-3-1, 3-2 | Liquid "steam-distils at 98 °C, p_water 707 mm" then identified as nitrobenzene with mass ratio 0.51: real nitrobenzene steam-distils at 99.2 °C with p = 21 mm Hg (mass ratio 0.19), so the identification was false | Rewritten with real data for bromobenzene (95.3 °C, water 641 mm Hg, p = 119 mm Hg, M 157, mass ratio 1.62); nitrobenzene with its real data moved to practice problem 11 (0.194 g per g water) | fixed |
| C3 | prob:purif-3-2 | Hard-coded cross-reference "the liquid in 4.3.1" | `Problem~\ref{prob:purif-3-1}` | fixed |
| C4 | prob:purif-1-4 | Correct answer (c) acetone (56 °C)/methanol (65 °C): this pair forms a minimum-boiling azeotrope (about 55.5 °C), so it cannot be separated into pure components by fractional distillation | Option (c) replaced by cyclohexane (81 °C)/heptane (98 °C), a nearly ideal pair; question reworded "into its pure components"; reasons given for every distractor | fixed |
| C5 | Lassaigne equations | `\xrightarrow{\Delta}` inside `\mathrm` printed a missing-glyph box instead of the Δ (visible on the old rendered page) | Δ moved outside `\mathrm` everywhere (C/H test, sodium fusion, Kjeldahl, pyrophosphate) | fixed |
| C6 | Steam distillation text | "Aniline steam-distils at about 98.5 °C": computed 98.4 °C (water 718 + aniline 42 = 760 mm Hg) | 98.4 °C with the two partial pressures; Example ex:purif-steam-aniline added (mass ratio 0.30) | fixed |
| C7 | Sublimation | "Solids that pass directly from solid to vapour without melting": camphor/naphthalene do melt at 1 atm; the real criterion is a high vapour pressure below the melting point | Explained from the vapour pressure of solids; misconception box on triple point (CO2 vs naphthalene) | fixed |
| C8 | Distribution coefficient | Stated as universally constant | Limits added: dilute solutions, same molecular species in both solvents (benzoic acid dimerises in benzene) | fixed |
| C9 | Kjeldahl misconception | Limits (nitro, azo, ring N) stated without reason; nitroso missing | Reasons added: only N at -3 (or easily reduced) becomes NH4+; nitro N is +3; azo lost partly as N2; aromatic ring survives digestion; nitroso added | fixed |
| C10 | Kjeldahl keybox | Formula used normality symbol N (clashes with N = number of particles) and M later | Rewritten as %N = 1.4 x meq / m, meq = c x b x V (concentration c, basicity b), derived in a derivbox from the back-titration | fixed |
| C11 | Lassaigne N test, figure | "add FeCl3/acidify" ambiguous; Fe(III) source unexplained | NCERT sequence: boil with FeSO4, acidify with conc. H2SO4; partial oxidation to Fe(III) explained; Prussian blue written with xH2O | fixed |
| C12 | Halogen test | No equations for decomposition of CN-/S2- or for AgX; NH3 solubility not explained | Equations added; AgCl/AgBr/AgI solubility in NH3 explained from falling Ksp (link ch:equilibrium) | fixed |
| C13 | N + S, excess sodium | Stated without equation | NaSCN + 2Na -> NaCN + Na2S | fixed |
| C14 | Phosphorus test | No equation | Both equations given and balanced (checked atom by atom) | fixed |
| C15 | Oxygen estimation | Direct method half-described, no formula | Coke -> CO, I2O5 + 5CO -> I2 + 5CO2, %O = (32/88)(m_CO2/m)(100) with the reason for 32/88 | fixed |
| C16 | Lassaigne worked example (new) | First draft attributed the result to "sulphanilamide-type drugs", unsupported | Removed | fixed |
| C17 | All other numbers | Liebig 21.95/4.58%; extraction 0.20/0.11; prob answers 0.40, 60%, 56%, 28%, urea, 34.0%, 42.1%, 28.4%, 0.686 g, C4H8, C4H8O2, CH2O, 4.6%, practice 0.30, 10%, 8.75%, 21.3%, C6H6 | Recomputed: all correct; kept | fixed |

## Explanation and foundations

| # | where | problem | fix | status |
|---|---|---|---|---|
| E1 | Opening | No motivbox; no links back to Volume I | motivbox "What this chapter does, and what it builds on", linking ch:basic, ch:gases, ch:equilibrium, ch:bonding, ch:electronic, ch:orgfound and forward to hydrocarbons, alcohols, amines, biomolecules | fixed |
| E2 | Choosing a method | One sentence ending in a colon; no criteria of purity | New defbox (criteria of purity), explanation of melting-point depression and the mixed melting point test | fixed |
| E3 | Crystallisation | Steps listed without reasons; no worked use | methodbox with the reason for each step; Example on recovery (8.1 g, 90%; 78% with excess solvent) and the impurity condition; misconception on excess solvent and fast cooling | fixed |
| E4 | Distillation | "Explain each from vapour pressure and Raoult/Dalton" was missing: Raoult's law never stated, fractional distillation asserted | New subsection on boiling and Raoult's law (keybox, stated without proof with reason); Example (equimolar benzene-toluene: y = 0.714); boiling point-composition diagram with three theoretical plates; azeotrope misconception | fixed |
| E5 | Vacuum distillation | Two sentences | Own subsection; water at 50 °C under 92 mm Hg; glycerol below 200 °C at about 20 mm Hg | fixed |
| E6 | Steam distillation | Rule stated, mass ratio only in a problem method | Physical reason (immiscible liquids each exert full vapour pressure), keybox, derivbox for n and mass ratio, vapour-pressure figure, apparatus figure, worked example, misconception | fixed |
| E7 | Extraction | Distribution law not connected to equilibrium; formula for repeated extraction quoted without derivation | Linked to physical equilibrium (ch:equilibrium); derivbox; Example retitled; acid-base extraction paragraph (link ch:electronic); trapbox on which layer is which | fixed |
| E8 | Chromatography | No reason why polar compounds are held; Rf not defined in a box; no worked use | Silica Si-OH hydrogen bonding explained; defbox for Rf with 0 <= Rf <= 1; Example reading the plate (0.74, 0.29; toluene vs benzyl alcohol); column chromatography figure; uses of TLC; misconception | fixed |
| E9 | Qualitative analysis | Why sodium, why the extract is alkaline, not said | Explained (molten Na reducing agent; excess Na + water -> NaOH); worked example interpreting a set of results | fixed |
| E10 | Quantitative analysis | Each formula stated separately | General formula %E = (k A_E/M_P)(m_P/m)(100) derived once; factors explained (62/222 has two P) | fixed |
| E11 | Formulae | Degree of unsaturation (promised by ch01 "What to carry forward") missing | Glucose example extended with degree of unsaturation; paragraph on analysis -> structure; rounding misconception; beyondbox on modern analysis (CHN analyser, MS, IR, NMR) | fixed |

## Figures

| # | where | problem | fix | status |
|---|---|---|---|---|
| F1 | fig:purif-decision-tree-choosing | Chromatography and extraction boxes floated unconnected; no fractional distillation branch; "b.p. differs" did not separate simple from fractional; hyphenated words in boxes | Redrawn: root question, four state branches, every leaf connected by a spine, simple and fractional distillation separate; no hyphenation | fixed |
| F2 | fig:purif-simple-distillation-thermometer | No still head (thermometer stuck in the flask neck), no inner tube in the condenser, "condenser" label overlapping the drawing, condenser not connected to the receiver, no adapter, no boiling chips | Redrawn: flask, boiling chips, still head with stopper, bulb just below the side arm, Liebig condenser with inner tube and jacket, water in at lower end / out at upper end, adapter into receiver; all parts labelled with leaders, no overlaps | fixed |
| F3 | fig:purif-separating-funnel-denser | Caption contrasted ether and dichloromethane but only the ether case was drawn; no densities | Two funnels: ether over water and water over dichloromethane, densities on labels, stopper, stopcock, stem labelled | fixed |
| F4 | fig:purif-developed-tlc-plate | Mixture spot on the baseline in a different lane from the developed spots; no developing jar although the text describes it; text "less polar" collided with the plate edge | Two panels: (a) closed jar, baseline above solvent; (b) three lanes (A, mixture, B) with pencil baseline marks, d_A, d_B, d_solvent dimension lines; Rf values moved to a worked example | fixed |
| F5 | fig:purif-tests-lassaigne-s | No arrows from tests to results; N test wording ambiguous; subscripts below 6.5 pt (scriptsize) | Arrows added; NCERT wording; font raised to small | fixed |
| F6 | fig:purif-liebig-s-combustion | Furnace flames overlapped the "sample" and "CuO" labels; no boat; U-tube labels at scriptsize | Relaid: labels above the tube, boat drawn, furnace below, "both U-tubes weighed" note; caption explains what goes wrong if KOH comes first | fixed |
| F7 | Sublimation (new fig:purif-sublimation-apparatus) | Apparatus described, no figure | China dish, sand bath, perforated paper, inverted funnel with cotton plug, crystals, vapour | fixed |
| F8 | Fractional distillation (new fig:purif-fractional-column, fig:purif-boiling-point-composition) | No figure for the column or for why it works | Packed column with opposite vapour/liquid flows; T-x diagram for benzene-toluene computed from Raoult + Antoine with three plates | fixed |
| F9 | Steam distillation (new fig:purif-steam-vapour-pressure, fig:purif-steam-distillation-apparatus) | No figure | Vapour-pressure curves of water, aniline and their sum meeting 760 mm Hg at 98.4 °C; apparatus with steam generator, safety tube, steam tube to the flask bottom, condenser (water in low, out high), two-layer receiver | fixed |
| F10 | Column chromatography, Dumas, Kjeldahl, Carius (new fig:purif-column-chromatography, fig:purif-dumas-apparatus, fig:purif-kjeldahl-apparatus, fig:purif-carius-tube) | Apparatus described without figures | Drawn: column with sand, bands in polarity order, plug, tap, fractions; Dumas train with CuO, Cu gauze, nitrometer over KOH; Kjeldahl digestion and NH3 distillation into standard acid (liquid levels horizontal); sealed Carius tube with level acid in an iron-jacketed furnace | fixed |
| F11 | All figures | Not cited in the text | Every figure cited where it is to be looked at; every figure rendered at 150 dpi and checked for overlaps, clipping, label placement, flow directions | fixed |

## Notation

| # | where | problem | fix | status |
|---|---|---|---|---|
| N1 | Steam distillation | p_water, p_compound with \text, no ° for pure-liquid vapour pressure | p°_water, p°_compound in \mathrm subscripts; Raoult p_A = x_A p°_A, vapour mole fraction y_A | fixed |
| N2 | Extraction | K, V_w, V_o | K_D, V_aq, V_org | fixed |
| N3 | Kjeldahl | N_acid (normality) clashed with N; M used for molarity and molar mass | c (mol L^-1), basicity b, meq | fixed |
| N4 | Throughout | Em dashes (7), empty box titles (10), TODO(upgrade) | Removed / titled | fixed |

## Coherence

| # | where | problem | fix | status |
|---|---|---|---|---|
| H1 | Section openings | Sections began without saying why they come next | Linking sentences at the start of each part and between subsections (purify -> which elements -> how much -> formula) | fixed |
| H2 | Summary | Empty (TODO) | Nine bold-led items and a "What to carry forward" paragraph with chref links | fixed |
| H3 | Practice answers | Answer 1 was a broken nested enumerate | Single line (a)(b)(c) | fixed |
| H4 | Other chapters | Vol I ch01 text says "molar volume 22.7" but its own Section 1 says 22.4 remains the exam default when unstated, and an archetype there uses 22.4 for an STP volume (ch01 line ~913) | Not my file; this chapter uses 22.7 throughout and explains the 22.4 convention in a remark Resolved 2026-12-11: Vol I ch01 now uses 22.7 L at STP (273.15 K, 1 bar) throughout; 22.4 L appears only as the older-books convention and in traps (reviews/vol1-ch01.md rows 1-4). | fixed (already resolved) |

## Problems

| # | where | problem | fix | status |
|---|---|---|---|---|
| P1 | All 7 problem types | No \tell or \trap | Tell, Method, Trap written for each | fixed |
| P2 | Practice | 8 problems (< 10), no Dumas, extraction or steam-distillation calculation | Four added (Dumas with aqueous tension 18.0%; extraction one vs two portions 1.29 g vs 1.45 g; nitrobenzene steam distillate 19 g per 100 g water; combustion -> C2H4O2), all recomputed | fixed |
| P3 | Solutions | Several gave the letter without the reason (1-1, 1-2, 1-3, 4-2) | Reasons added | fixed |

## Class-10-ready enrichment of the whole main text (2026-12-09)

Same brief as Vol I ch01 (see reviews/vol1-ch01.md). One writer. All existing content, labels and numbers kept;
every new number recomputed in Python.

| # | where | change | status |
|---|---|---|---|
| U1 | purification | Physical principle of each method linked to Vol I (solubility, vapour pressure, partial pressures); mixed melting point, plate-by-plate fractional distillation and steam-distillation examples; extraction algebra in small steps; toolkits on proportion, mole fractions and repeated fractions | fixed |
| U2 | detection | Lassaigne extract method box; redox reading of the fusion; reason for every reagent (FeSO4 then H2SO4, acetic acid for lead, HNO3 for halides, the Ksp competition in the ammonia test); N-and-I example | fixed |
| U3 | estimation | Combustion to C4H8O2, Kjeldahl in moles, Carius for Br and S, a 1:1.33 ratio to C9H12; misconceptions on aqueous tension and oxygen by difference | fixed |
| U4 | data | Dumas example keeps NCERT's aqueous tension (15 mmHg at 300 K); notepanel gives the measured 27 mmHg (41.8 mL, 17.2%) | fixed |
| U5 | every section | Check-your-understanding box | fixed |
| U6 | figure | Liebig combustion figure: U-tubes redrawn as tubes with the gas entering one arm and leaving the other; tubes spaced apart and labels set as two clear lines each (2026-12-09) | fixed |
