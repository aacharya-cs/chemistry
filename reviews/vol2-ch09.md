# Review log: Volume II, Chapter 9, Carboxylic Acids and Their Derivatives

File: `chapters/vol2/ch09-carboxylic-acids.tex`; figures `figures/vol2/acid_*.tex`. Reviewed and upgraded
2026-12-06 against CLAUDE.md ("Review and upgrade pass") and `tools/quality-rubric.md`. Every number was
recomputed in Python (standard library). p*K*a data agree with Vol II ch03 (`sec:elec-alcohols-phenols-carboxylic`)
and Vol I ch06 (ethanoic acid p*K*a 4.76, *K*a = 1.74e-5, which Vol I rounds to 1.8e-5: stated in the text).

Census row (`tools/census.py`), before -> after:
keybox 1 -> 1, ideabox 0 -> 1, reactionbox 2 -> 4, mechbox 1 -> 3, tablebox 0 -> 2, derivbox 0 -> 1,
exbox 0 -> 9, archetype 6 -> 6 (problems 18 -> 22), beyondbox 1 -> 2, misconception 0 -> 4, motivbox 0 -> 1,
figure floats 3 -> 5 (plus 3 captioned figures inside mechanism boxes: 8 figures in all), tikz 1 -> 2,
words 2717 -> 10518. Practice problems 8 -> 15.

## Correctness

| # | where | problem | fix | status |
|---|---|---|---|---|
| C1 | Fig. cyclic-hydrogen-bonded, caption | "the measured molar mass of ethanoic acid vapour near its boiling point is close to 120": overclaim. A dimerisation equilibrium estimate (ΔH° ≈ −63 kJ/mol, ΔS° ≈ −151 J/mol K) gives an apparent molar mass of about 96 at 391 K and 1 atm; the value close to 120 is the one measured in benzene solution. | Caption now says ~120 in benzene and "still largely dimerised" in the vapour; worked example on vapour density added. | fixed |
| C2 | Reaction box "acid -> derivatives", item 4 | `\xrightarrow{\Delta}` inside `\mathrm` printed a black missing-glyph box instead of Δ (Greek inside `\mathrm`). | Rewritten with `\xrightarrow{\ \text{heat}\ }` outside `\mathrm`, displayed. | fixed |
| C3 | Structure section | "methanoic acid's Tollens' reaction ... is the exception that proves the rule": misleading; it is not an exception to the reduced electrophilicity of the carboxyl carbon but a consequence of methanoic acid's aldehyde-like C–H. | Reworded with the reason. | fixed |
| C4 | Reduction | "NaBH4 does not reduce them" stated without reason; diborane given no selectivity. | Explained (carboxylate formed first is a poor electrophile; LiAlH4 strong enough, NaBH4 not); diborane's selectivity (NCERT) added. | fixed |
| C5 | Preparation, nitrile route | Stated as general; it fails for tertiary and aryl halides (S<sub>N</sub>2 step). | Restriction stated; Example "Choosing a route that adds one carbon"; new problem acid-1-4 (bromobenzene). | fixed |
| C6 | Prob acid-6-3 | Ethanamine + HNO2 -> ethanol given as clean; primary aliphatic amines give alcohol mixtures. | "(main product)" added; conversion displayed. | fixed |
| C7 | Reactivity section | Claim needed that acids "sit between anhydrides and esters" (draft) would be unsupported. | Replaced by a statement about acids needing activation and existing as unreactive carboxylate in base. | fixed |
| C8 | Prob acid-3-2, 4-1, 5-1 | Solutions gave the letter without a reason (CLAUDE.md requires letter and reason). | Reasons added. | fixed |
| C9 | All numbers | Recomputed: 2.303RT = 5.71 kJ/mol; 10^(15.9−4.76) = 1.4e11, 64 kJ/mol; 10^(10.0−4.76) = 1.7e5; K(HCO3− + AcOH) = 44, phenol 2.5e-4, 4-nitrophenol 0.18; TCA/AA 1.3e4; esterification K = 4: 0.667 (1:1), 0.845 (1:2), 0.903 (1:3); vapour density 45 -> α = 2/3; 0.1 M AcOH 1.3%, pH 2.9; proton transfer RCOOH + R'O− K ≈ 10^11; Hofmann equation atom balance checked; boiling points (391, 370, 322, 305, 273 K). | All values in text, examples, problems and answers agree. | fixed |

## Explanation and foundations

| # | where | problem | fix | status |
|---|---|---|---|---|
| E1 | Opening | No "What this chapter does, and what it builds on" box; no links back (ch:electronic, ch:equilibrium, ch:halo, ch:carbonyl, ch:bonding) or forward. | motivbox added with links to both volumes. | fixed |
| E2 | Section 1 | Nomenclature of acids missing entirely (NCERT topic). | Names paragraph, Table "Names of common carboxylic acids", Example "Naming carboxylic acids". | fixed |
| E3 | Acidity | Three sentences: "stronger than phenols and alcohols because of two equivalent resonance structures"; no Ka/pKa definition, no comparison of conjugate bases, no evidence. | Rewritten from the foundations: question, Ka/pKa with Vol I link, comparison of ethoxide/phenoxide/carboxylate, gain of resonance on ionisation, inductive pull of C=O, X-ray evidence (equal 127 pm C–O bonds), key-idea box, limits (solvation, gas phase). | fixed |
| E4 | Acidity | Size of the effect never quantified. | derivbox "What a difference in pKa means in energy" (ΔG° = 2.303RT pKa, 5.7 kJ/mol per unit, 64 kJ/mol ethanol vs ethanoic acid). | fixed |
| E5 | Acidity | NaHCO3 test asserted, not explained. | Example "Why hydrogencarbonate separates acids from phenols" (K = 10^ΔpKa, pKa < 6.4 rule). | fixed |
| E6 | Substituent effects | One sentence pointing to ch03 tables; no data in this chapter. | Three rules (number, electronegativity, distance) with data, +I alkyl, benzoic acid (sp2 carbon), substituted benzoic acids, ortho effect link; new figure; Example "Ranking acids". | fixed |
| E7 | Physical properties | Dimerisation stated; no comparison table; solubility and smell only briefly. | Table "Boiling points of compounds of similar molar mass" (alkane, ester isomer, aldehyde, alcohol, acid) with the reason for each; H-bond energy; Example on vapour density. | fixed |
| E8 | Derivatives formation | Why –OH must be converted before it leaves not explained; PCl5, PCl3 equations missing; anhydride from RCOCl + RCOONa missing. | Leaving-group argument (OH− strong base) added; equations added. | fixed |
| E9 | Esterification | No mechanism (only a beyond-box on 18O). | mechbox with five-step Fischer mechanism figure; isotope box tied to it; Example "How far does esterification go?" (K = 4, Le Chatelier). | fixed |
| E10 | Decarboxylation, Kolbe | One sentence each; no equations, no carbon count, no reason for high temperature. | Soda-lime equation and carbanion reason; beyond-box on malonic and β-keto acids; Kolbe reaction box with anode/cathode steps, 2(n−1) carbon rule, mixed-salt caveat; Example "Keeping count of carbons". | fixed |
| E11 | HVZ | Mechanism compressed into one sentence; why P is needed not explained; α-H requirement not stated. | Enol argument and four-step catalytic cycle; α-H requirement, polyhalogenation, no reaction for benzoic and 2,2-dimethylpropanoic acids. | fixed |
| E12 | Nucleophilic acyl substitution | Mechanism drawn without the elimination arrows; difference from S<sub>N</sub>2 and from aldehyde addition not explained; no energy profile. | New mechanism figure with both steps; why H−/R− cannot leave (pKa 35/50); contrast with S<sub>N</sub>2; energy-profile figure. | fixed |
| E13 | Reactivity order | Two factors named in one sentence. | Own subsection: resonance donation explained atom by atom (3p–2p overlap for Cl, shared O in anhydride, N donation with 133 pm C–N evidence) and leaving-group basicity with pKa of HL; "expels the weaker base" rule explains the one-way ladder; EWG and steric effects. | fixed |
| E14 | Ester hydrolysis | Irreversibility of saponification asserted with a weak reason. | mechbox with figure; proton-transfer K ≈ 10^11; base consumed, not catalytic. | fixed |
| E15 | Amides, Hofmann | Hofmann mentioned in passing; carbon count −1 not worked. | Reaction box with balanced equation and outline (isocyanate); Example "Same amide, two reagents" (LiAlH4 vs Br2/NaOH; choosing the amide for propan-2-amine). | fixed |
| E16 | Misconceptions | None in the chapter. | Four: side-chain oxidation length; counting resonance structures (phenoxide vs ethanoate); climbing the reactivity ladder; LiAlH4 vs Hofmann carbon count. | fixed |
| E17 | Derivative names | Acyl chloride, anhydride, ester, amide names not taught. | Names paragraph and Example "Naming esters and amides". | fixed |
| E18 | Uses | Benzoate preservative "most effective in acidic foods" without the reason. | Linked to pKa 4.2 (un-ionised acid crosses membranes). | fixed |

## Figures

| # | where | problem | fix | status |
|---|---|---|---|---|
| F1 | Fig. resonance-carboxylic-acid | Lone pair at 0° on the OH oxygen sat between O and H (printed "O̤H"); lone pairs drawn on some O and not others; no curly arrows; bond lengths only in the caption; the label line wrapped ("full / delocalisation") under the wrong structure; the "+" on O in the dipolar structure was misplaced. | Redrawn: only the moving lone pairs, curly arrows in both rows, bond lengths beside the structures, resonance hybrid of the carboxylate with partial bonds and "half the charge", labels in a tabular. Rendered and checked at 150–220 dpi. | fixed |
| F2 | Fig. cyclic-hydrogen-bonded | TikZ-node drawing with gapped, uneven bonds; only one of the two hydrogen bonds labelled. | Redrawn in chemfig as a proper eight-membered ring; both O–H···O bonds dashed and labelled; vertical space reserved so labels do not hit the caption. | fixed |
| F3 | Mechanism box (nucleophilic acyl substitution) | The Nu− curly arrow crossed the R–C bond and overlapped the R label; the elimination step had no arrows (missing component); no lone pair on Nu. | Replaced by new figure `acid_acyl_substitution_mechanism` (both steps, all four arrows, hybridisation labels), cited in the text. | fixed |
| F4 | Fig. reactivity-ladder-acid | "(pKa ≈ 5)" etc. did not say whose pKa (it is HL's); the resonance-donation factor named in the arrow was not shown; "converts into" direction not drawn. | Redrawn: leaving group, pKa(HL) and donation strength in each box; conversion arrows between boxes; two-line axis label. | fixed |
| F5 | New | Substituent effects on acidity described with no picture. | New `acid_substituent_effects` bar chart, three panels (number of Cl, which halogen, distance). Earlier draft labels overlapped; fixed by two-line labels. File not named `..._pka_...` because the label tripped the bare-"pKa" style check. | fixed |
| F6 | New | No mechanism for esterification. | New `acid_fischer_esterification` (five steps, arrows for steps 2 and 4); row spacing increased after the first render showed the rows touching; water-loss arrow rerouted off the H2. | fixed |
| F7 | New | No energy profile for addition–elimination. | New `acid_addition_elimination_profile`; first version's smooth curve dipped below the reactant level and labels overlapped the curve; redrawn with explicit Béziers. | fixed |
| F8 | New | No mechanism for alkaline hydrolysis. | New `acid_saponification_mechanism` (addition, elimination, one-way proton transfer); charges moved off bonds after first render. | fixed |

## Notation

| # | where | problem | fix | status |
|---|---|---|---|---|
| N1 | Throughout | Em dashes (`---`) in the opening, structure, acidity, beyond-box, keybox, esters, uses. | Removed. | fixed |
| N2 | Answers, prob acid-6-3 | `\xrightarrow{SOCl_2}` outside `\mathrm` printed italic reagents. | Conversions rewritten inside `\mathrm` and displayed. | fixed |
| N3 | Kolbe | R–R' written in text (R' must be in math). | `\(\mathrm{R{-}R'}\)`. | fixed |
| N4 | Boxes | keybox and beyondbox with empty titles. | Titled. | fixed |
| N5 | Prob acid-5-2 | "N-Methylethanamide" with upright N. | *N* italic. | fixed |

## Coherence

| # | where | problem | fix | status |
|---|---|---|---|---|
| H1 | Sections | Sections began without saying why they come next; part 2 began abruptly. | Opening sentences added to each section and part. | fixed |
| H2 | Summary | Missing (`TODO(upgrade)`). | Eight bold-led items and "What to carry forward" with links to ch:amines, ch:biomolecules, ch:polymers, ch:roadmap. | fixed |
| H3 | Data | Cross-checked p*K*a values with Vol II ch03 table and figure (ethanol 15.9, phenol 10.0, ethanoic 4.76, etc.), ch07 (phenol 10.0), Vol I ch06 (*K*a 1.8e-5). Bond lengths 121/134/127 pm agree with ch03. | Consistent; Vol I's rounding stated. | fixed |
| H4 | Section titles | "The family and its reactivity order" covered names, mechanism and order together. | Split into "The family, their names, and nucleophilic acyl substitution" (label kept) and "The reactivity order and its explanation". | fixed |

## Problems

| # | where | problem | fix | status |
|---|---|---|---|---|
| P1 | All six problem types | No `\tell` or `\trap`. | Added to each. | fixed |
| P2 | acid-1, acid-2, acid-4 | Fewer problems at the top level. | New acid-1-4 (bromobenzene route), acid-2-4 (pKa factor and ΔG°), acid-4-4 (hydrolysis rates of chloro esters), all JEE Advanced. | fixed |
| P3 | Practice | Only 8 problems; no naming, no calculation, no Kolbe, no Hofmann. | 15 problems with answers in the same order (naming, routes, dimers, acidity order, bond lengths, NaHCO3 calculation, HVZ, soda lime/Kolbe, hydrolysis, ladder, saponification, irreversibility, tests, esterification K, Hofmann). | fixed |
| P4 | Levels | Checked NEET / JEE Main / JEE Advanced order in every type. | In order. | fixed |

## Owner items

None. (Observed during the pass, outside this chapter: `\xrightarrow{CaO,\ \Delta}`, `\xrightarrow{\Delta}` and
`\xrightarrow{KOH,\ \Delta}` inside `\mathrm` in ch05 lines 47, 208, 296 and ch08 line 243 print a missing-glyph box,
as C2 did here; stylecheck's Greek-in-`\mathrm` rule does not catch `\Delta`. Left to those chapters' agents.)

## Class-10-ready enrichment of the whole main text (2026-12-09)

Same brief as Vol I ch01. One writer. All existing content, labels and numbers kept; every new number recomputed.

| # | where | change | status |
|---|---|---|---|
| C1 | acidity | Class 10 opening; pKa-difference toolkit; percent ionised (chloroethanoic acid needs the quadratic); hydrogencarbonate test derived from Vol I ch06 equilibria; acidity ladder (Figure acid-acidity-ladder) | fixed |
| C2 | preparation, derivatives | Oxidation levels (Figure acid-oxidation-levels); arrow-by-arrow acyl substitution and Fischer esterification; reactivity order as one property of the leaving group; HVZ step by step; decarboxylation | fixed |
| C3 | data | Vinegar "5-8%" (NCERT Class 10) | fixed |
| C4 | every section | Check-your-understanding box | fixed |
