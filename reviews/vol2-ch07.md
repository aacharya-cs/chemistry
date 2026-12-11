# Review log: Volume II, Chapter 7, Alcohols, Phenols and Ethers

Full review and upgrade pass, 2026-12-06. File: `chapters/vol2/ch07-alcohols.tex`; figures
`figures/vol2/alc_*.tex` (three new: `alc_hydrogen_bonding`, `alc_phenoxide_resonance`,
`alc_reimer_tiemann_mechanism`). Source: `sources/Organic_Chemistry_source/src/07a.md`, `07b.md`.
Census before: reactionbox 3, mechbox 3, methodbox 0, tablebox 0, exbox 1, archetype 9, beyondbox 1,
misconception 1, motivbox 0, figure 6, words 4129. After: reactionbox 3, mechbox 6, methodbox 1, tablebox 4,
exbox 12, archetype 10, beyondbox 2, misconception 8, motivbox 1, figure 9, words 13003.
Gate: `python3 tools/qualitygate.py chapters/vol2/ch07-alcohols.tex` PASS (0 errors, 0 overfull boxes,
stylecheck clean). All content kept: nothing was deleted; text was reordered or expanded, and archetypes
were renumbered.

## Correctness

| # | where | problem | fix | status |
|---|---|---|---|---|
| 1 | Opening | Said phenol is "a million times more acidic" than an alcohol | Recomputed 10^(15.9-10.0) = 7.9e5. Now "nearly a million"; the text in 7.2.2 gives 8e5 (vs ethanol) and 5e5 (vs water) | fixed |
| 2 | 7.1 acidity (was "Cleavage of O--H") | "Alcohols react with sodium ... but not with NaOH" stated as a bare fact, which reads as "no reaction at all" | Explained as an equilibrium: K = 10^(15.7-15.9) ≈ 0.6 for ROH + OH-, so the two bases are about equally strong and in water almost no alkoxide survives. Added that alkoxides are destroyed by water | fixed |
| 3 | Archetype alc-1, Problem 1.4 (JEE Adv) | Asked "why can't phenol be used to make the Grignard reagent?", but phenol has no halogen, so the question made no sense | Rewritten for 4-bromophenol (an acidic O--H destroys the reagent), with the protect-then-release fix | fixed |
| 4 | Archetype (old 9) Problem 9.3 | "Identify A" where A dissolves in NaOH: any of the three cresols fits, so the question did not decide the answer | The question now asks for the class of A and the structures of B and C; the solution says the data cannot tell which cresol A is | fixed |
| 5 | Archetype alc-4, Problem 4.3 | The solution said only that the secondary cation shifts H. In fact 3-methylbutan-2-ol gives 2-methylbut-2-ene directly by Saytzeff loss, and the 1,2-H shift gives the same alkene. Pentan-2-ol had not been ruled out | Solution rules out pentan-2-ol (it gives pent-2-ene) and gives both routes to the same alkene | fixed |
| 6 | Archetype alc-1, Problem 1.1 | "Solution. (b)" gave no reason, against the house rule | Reasons added to every bare-letter solution (1.1, 1.2, 3.1, 3.2, 4.1, 6.1, 6.2, 7.1, 8.1, 8.3, 9.1, 9.2, 10.1) | fixed |
| 7 | Grignard archetype method | Epoxide → 1° alcohol used in the Method, but the text never mentioned epoxides | Text and Table tab:alc-grignard-products now cover RMgX + oxirane → RCH2CH2OH | fixed |
| 8 | Fig. alc-boiling-points-three | In °C, while the rest of the chapter (and practice answer 3) uses K | Converted to K (309, 308, 391 K); caption now "over 80 K higher" (81.6 and 83.1 K recomputed) | fixed |
| 9 | p*K*a data | Phenol data checked against ch03 (10.0; p-NO2 7.15; o-NO2 7.23; m-NO2 8.3; picric 0.4; p-cresol 10.26) and kept consistent. Ethanol 15.9 (NCERT; ch03 says ≈16), water 15.7, methanol 15.5. New: o-/m-cresol 10.29/10.09, 2,4-dinitrophenol 4.09, propan-2-ol 16.5, 2-methylpropan-2-ol 18 | Table tab:alc-acidity, with a note that NCERT gives 0.71 for picric acid | fixed |
| 10 | Recomputed in Python | 4.61 g ethanol → 0.0500 mol H2 → 1.14 L at STP (22.7). 3.10 g ethane-1,2-diol → 1.13 L. Dichromate equation 3EtOH : 1 Cr2O7(2-), atoms and charge checked. Oxidation numbers of the carbinol C (−1, +1, +3; 0, +2; +1). K for phenol + HCO3- = 2.5e-4; for picric acid 1e6. Acetone/phenol mass ratio 0.617. Boiling points in K (butane 273, butan-2-ol 373, 2-methylpropan-2-ol 356, glycerol 563, ethanal 293). Benzenesulphonate fusion equation balanced | none needed | fixed |
| 11 | Reimer--Tiemann, 7.2.3 | Called dichlorocarbene "electron-deficient" with no reason; the acidity of CHCl3 was not explained | Explained: three −I chlorines make CHCl3 acidic, and the carbene carbon has six valence electrons | fixed |

## Explanation and foundations

| # | where | problem | fix | status |
|---|---|---|---|---|
| 1 | Chapter start | No motivbox, no links back, and the opening did not set up the chapter's few ideas | Added the motivbox "What this chapter does, and what it builds on", linking ch:bonding, ch:electronic, ch:equilibrium, ch:halo, ch:hydrocarbons, ch:redox, and forward to ch:carbonyl, ch:acids, ch:amines. The opening now names the three ideas (electronegative O, two lone pairs, O--H donor) | fixed |
| 2 | 7.1.1 | Structure stated without reasons: no polarity, no naming, no worked use | VSEPR reason for 108.9°, bond polarity with electronegativities, carbinol carbon defined, enols excluded, IUPAC and common names. New Example ex:alc-name-classify | fixed |
| 3 | 7.1.2 | The preparation list had no reasoning; Fig. two-ways-add was never discussed | New paragraph: Markovnikov via the carbocation, versus hydroboration (B δ+, syn addition, no cation, O takes the place of B). New paragraph on NaBH4 against LiAlH4 (selectivity, solvent) | fixed |
| 4 | 7.1.3 Grignard | Product table untitled; the example had no method; no Grignard trap | The table became tablebox tab:alc-grignard-products with a "groups already on C=O" column. Example titled with a method and carbon-count check. New misconception (no acidic H, dry conditions) | fixed |
| 5 | 7.1.4 Physical properties | Hydrogen bonding asserted, not explained; no link to ch:bonding; no picture; branching and boiling point not covered | Explained the H-bond (δ+ H to lone pair, ~20 kJ/mol, within ch04's 10--40), why the ether cannot donate, chain length and branching (391/373/356 K), solubility by donating and accepting. New figure alc-hydrogen-bonding and new Example ex:alc-bp-order | fixed |
| 6 | Acidity of alcohols | One line ("+I destabilise the alkoxide and hinder its solvation") with no conjugate-base reasoning, no comparison with water, no basicity | New subsection sec:alc-acidity-alcohols: conjugate-base stability (link ch03), +I plus solvation, why water is more acidic than ethanol, Table tab:alc-acidity, the NaOH equilibrium, basicity and oxonium ions (pKa of ROH2+ ≈ −2) as the key to C--O cleavage. Example (H2 volume), misconception (the O--H bond strength argument), beyondbox (gas-phase reversal) | fixed |
| 7 | C--O cleavage | Leaving-group argument terse; HX and Lucas had no mechanism; the reason for the ZnCl2 role and the HI > HBr > HCl order missing | Leaving group explained as the conjugate base of a strong acid. Drawn S_N1 mechbox (protonation, ionisation, capture), with the S_N2 alternative for 1°. Reason for the HX order. Lucas test became a methodbox (reagent, observation, why, limit). New Example ex:alc-lucas and a misconception (allyl and benzyl alcohols react fast) | fixed |
| 8 | Dehydration | Mechbox was text only. No conditions table, no Saytzeff example, no rearrangement example; the ether-vs-alkene temperature choice was unexplained | Drawn E1 mechbox (with the E2-like path for 1°). Tablebox tab:alc-dehydration (NCERT conditions 443/440/358 K). Saytzeff with butan-2-ol (trans > cis). Example ex:alc-dehydration-rearrangement (3,3-dimethylbutan-2-ol → 2,3-dimethylbut-2-ene, methyl shift drawn). Misconception (check for a shift). Entropy argument for 443 vs 413 K, linked to ch06 | fixed |
| 9 | Oxidation | PCC vs dichromate stated only in the caption; no link to redox; why primary alcohols over-oxidise in water was not explained | Oxidation numbers of the carbinol carbon (link ch:redox). The aldehyde hydrate explains over-oxidation in water; distillation (ethanal 293 K) and PCC (no water) explain how to stop at the aldehyde. Colour changes. New Example (balancing the dichromate equation) and a misconception (PCC vs dichromate) | fixed |
| 10 | Iodoform | The reason methanol and propan-1-ol fail was not given | Neither can be oxidised to CH3CO-- | fixed |
| 11 | Methanol and ethanol | Fermentation had no detail | Invertase then zymase; anaerobic conditions, and why | fixed |
| 12 | 7.2 opening and preparation | Phenol part had no introduction. Why the Dow and sulphonate routes need harsh conditions, why the product is phenoxide, and why the cumene process is used: none explained | Section opener (+R ring activation; the C--O bond of phenol is 136 pm against 142 pm, so it is not cleaved). Paragraph on the harsh routes and phenoxide; cumene economics and phenyl migration | fixed |
| 13 | Phenol acidity | Three sentences listed values; the reason was only a link to ch03; no water comparison; o/p vs m nitro and the cresols unexplained | New figure alc-phenoxide-resonance, and why phenoxide gains more from resonance than phenol does (charge separation). The NaOH and NaHCO3 reactions from pKa. Three bullet points explain o/p-nitro (−R plus −I), m-nitro (−I only), o-nitro slightly weaker than p (intramolecular H-bond), cresols with m least affected, and polynitro phenols. Examples ex:alc-phenol-rank and ex:alc-bicarbonate (K values). Misconception (the sp2 carbon; meta nitro "no effect") | fixed |
| 14 | Phenol EAS | +R activation and the stable arenium ion not explained; why picric acid needs sulphonation first not given | Explained (O+ structure with full octets; phenoxide more activating). Sulphonation-first reason: concentrated HNO3 oxidises phenol | fixed |
| 15 | Kolbe | No mechanism | Drawn mechbox: ring π attacks CO2, dienone intermediate, H shift, salicylate; why ortho (Na+ chelation) | fixed |
| 16 | Reimer--Tiemann | No mechanism figure | New figure alc-reimer-tiemann-mechanism: carbene formation, ortho attack with curly arrows, aromatisation, hydrolysis of CHCl2 | fixed |
| 17 | Phenol other reactions and tests | Zn-dust equation missing; why phenol esterifies poorly with acids not explained; no worked test | Equation added. Reason given (O lone pair is delocalised, so phenol is a weak nucleophile). New Example ex:alc-distinguish (benzyl alcohol vs o-cresol) | fixed |
| 18 | Ethers | Names, solvent role and why the C--O--C angle widens were thin | Alkoxy names and symmetrical/unsymmetrical ethers; angle explained; lone pairs coordinate Mg (Grignard solvent) | fixed |
| 19 | Williamson | No mechanism; limits only in the misconception; no worked choice; dehydration's limits unexplained | Limits of dehydration (only symmetrical ethers, only from 1° alcohols). Drawn S_N2 mechbox. Misconception extended to the aryl case. Example ex:alc-williamson-plan (tert-butyl ethyl ether, ethoxybenzene; why the other cut fails) | fixed |
| 20 | HI cleavage | Text-only mechbox; "which side, why" only in the table; why the HI > HBr ≫ HCl order not explained | Drawn mechbox (protonation, then S_N2 by I- at the methyl). Paragraph on which side breaks (steric / electronic / aryl never). Table became tablebox tab:alc-hi-cleavage. Example ex:alc-hi-cleavage. Misconception (anisole does not give PhI). Reason for the acid order | fixed |
| 21 | Anisole EAS | Why the OR group activates "more gently" was not given | No anion forms; Friedel--Crafts reagents and the para preference added | fixed |

## Figures

| # | where | problem | fix | status |
|---|---|---|---|---|
| 1 | All 6 original figures | None was cited in the text (qualitygate failure) | Each cited where it is meant to be looked at; the 3 new figures are cited too | fixed |
| 2 | Fig. alc-two-ways-add | Names in a separate line beneath, misaligned: "propene" under empty space, "propan-2-ol (top) propan-1-ol (bottom)" crammed under the lower product | Each structure named directly beneath it with \chemname; the arrow label now says "via 2° carbocation"; caption adds "no carbocation forms" | fixed |
| 3 | Grignard mechbox | The alkoxide C--O bond rendered as a dot ("C·O⁻ ⁺MgX") because the atom string held the counter-ion | O⁻ drawn alone, ⁺MgX set as text; + Mg(OH)X by-product added | fixed |
| 4 | Fig. alc-boiling-points-three | °C (inconsistent with the chapter); labels at \scriptsize | Redrawn in K, labels "309 K" etc., \footnotesize ticks | fixed |
| 5 | Fig. alc-oxidation-alcohols-acidified | The dashed "Cu, 573 K: dehydration" arrow pointed at empty space (alkene missing); no reagent on the 3° arrow; the dichromate colours and the distillation route from the caption were not drawn; the reagent label overlapped the box borders | Redrawn: alkene box added with an orthogonal Cu/573 K arrow; Cr2O7(2-)/H+ on the 3° arrow; "aldehyde distilled off" route on the 1° arrow; "ketone resists further oxidation"; oxidation number of the carbinol C in each box; boxes spread out so no label overlaps a box | fixed |
| 6 | Fig. alc-cumene-process-makes | Names in a hand-spaced line, misaligned (e.g. "propanone" off-centre). Bonds C--CH3 and O--OH rendered as dots at atom sep 1.6em | \chemname under each structure with \chemnameinit; atom sep 2em so every bond is visible; "dilute" on the acid arrow; caption gives the 58.1/94.1 ratio | fixed |
| 7 | Fig. alc-two-nitrophenols-ortho | The intramolecular H-bond named in the caption was not drawn. N=O and N--O⁻ bonds rendered as dots (shortened by the N⁺ superscript) | H-bond drawn as a crimson dotted line from H to the nitro O⁻; charges placed with \charge/\chemabove so the bonds keep full length; the + sits clear of every bond; atom sep 2.1em; caption explains the six-membered ring | fixed |
| 8 | Fig. alc-two-ortho-substitutions | Starting phenoxide unnamed and without its Na⁺; the row-1 names collided with the row-2 OH | "sodium phenoxide", "phenol" and product names via \chemname; rows spaced apart; NaOH(aq) shown; caption notes that both reactions add one carbon | fixed |
| 9 | New: alc-hydrogen-bonding | The text described H-bonding in alcohols and in alcohol--water with no picture | Two rows: an ethanol chain, and ethanol accepting from and donating to water. H-bonds crimson dotted. A first draft with vertical chains had C2H5 crowding the O--H bonds; redrawn as zigzags | fixed |
| 10 | New: alc-phenoxide-resonance | Phenoxide delocalisation (the heart of phenol acidity) was not drawn in this chapter | Four Kekulé structures, charge on O, o, p, o', each labelled. The first render had the para ⊖ overlapping its label and arrows at O height; fixed with a strut and lowered arrows | fixed |
| 11 | New: alc-reimer-tiemann-mechanism | Missing mechanism (JEE Advanced) | Three steps with curly arrows (O⁻ → C1--O bond; ring π → carbene C), dienone intermediate, aromatisation, hydrolysis. Arrows lowered to ring height | fixed |
| 12 | New drawn mechanisms (in mechbox/exbox) | S_N1 with HCl, E1 dehydration, methyl-shift rearrangement, Kolbe, Williamson S_N2, HI cleavage | Each rendered at 150 dpi and checked: arrows start at lone pairs or bonds (never at + or an H atom), C and H counts right. Fixed on render: C--O bond arrows rerouted below so they no longer cross CH3 labels; "CH3H" label collisions removed (β-carbon written CH2--H; C2 written CH⁺) | fixed |

## Notation

| # | where | problem | fix | status |
|---|---|---|---|---|
| 1 | Whole chapter | 8 em dashes (---) | Replaced by colons, semicolons or new sentences | fixed |
| 2 | Section 7.3, ethers | Hard-coded "(Figure 7.2)" | Figure~\ref{fig:alc-boiling-points-three} | fixed |
| 3 | Boxes | Two exbox and one beyondbox with empty titles | Titled | fixed |
| 4 | Lucas test | In a connection box ("Why it matters") although it is a procedure | methodbox | fixed |
| 5 | Tables | Two untitled center tables | tablebox with labels (tab:alc-grignard-products, tab:alc-hi-cleavage), plus two new (tab:alc-acidity, tab:alc-dehydration) | fixed |
| 6 | Temperatures | °C in Fig. boiling points and caption | K throughout | fixed |
| 7 | Electrons | Written as \mathrm{e}^- to match the current ch:redox | as is | fixed |
| 8 | Label | tab:alc-pka tripped stylecheck's "bare pKa" rule | Renamed tab:alc-acidity | fixed |
| 9 | Overfull boxes | 3 in the original (methanol synthesis equation 180 pt; bromination; Reimer--Tiemann), more after expansion | Equations displayed, sentences reworded: 0 overfull | fixed |
| 10 | Light-rule boxes | Blank first line inside misconception/connection made the text start on a new line | Blank lines removed | fixed |

## Coherence

| # | where | problem | fix | status |
|---|---|---|---|---|
| 1 | Section openings and closings | Sections began without saying why they come next | Each part and most subsections open with why (for example acidity before reactions "because it decides which bond breaks"). The alcohol part ends leading into phenols, phenols into ethers | fixed |
| 2 | Summary | Empty (TODO) | Eight bold-led items plus "What to carry forward" with \chref to ch:carbonyl, ch:acids, ch:amines, ch:polymers, ch:roadmap | fixed |
| 3 | Cross-chapter data | Checked against ch03 (pKa), ch04 (H-bond 10--40 kJ/mol, Pauling F = 4.0), ch05 (dehydration 443 K, 3,3-dimethylbutan-2-ol example), ch06 (Dow 623 K/300 atm), ch07 redox (breathalyser equation and oxidation numbers) | Consistent | fixed |
| 4 | Labels referenced elsewhere | sec:alc-grignard-reagents-building is cited from ch08 | Kept. No other chapter cites arch:alc or prob:alc labels, so renumbering is safe | fixed |
| 5 | Section label | sec:alc-preparation-properties now heads "Structure and physical properties" of ethers; ether preparation moved to the new sec:alc-preparation-ethers | Label kept so that nothing breaks | fixed |

## Problems

| # | where | problem | fix | status |
|---|---|---|---|---|
| 1 | All 9 archetypes | No \tell and no \trap | Added to all | fixed |
| 2 | Coverage | No problem type on acidity (substituted phenols, NaHCO3), a core JEE/NEET topic | New archetype alc-5 (NEET, JEE Main, JEE Advanced). Old 5--9 renumbered to 6--10, and prob: labels relabelled | fixed |
| 3 | Archetype alc-6 (phenol named reactions) | Only NEET and JEE Main | Added a JEE Advanced problem (Reimer--Tiemann of p-cresol → 2-hydroxy-5-methylbenzaldehyde) | fixed |
| 4 | Levels | All in NEET → JEE Main → JEE Advanced order; levels judged honest | unchanged | fixed |
| 5 | Practice problems | 8 (gate needs 10); no numerical, oxidation or Lucas items | 14 now: added PCC vs reflux dichromate, H2 from the diol (1.13 L), Lucas with benzyl alcohol, dichromate stoichiometry (0.10 mol), why phenol brominates without FeBr3, butan-2-ol dehydration (trans major). Answers match one to one | fixed |

## Owner decisions

| # | where | problem | fix | status |
|---|---|---|---|---|
| 1 | Picric acid pKa (this chapter, and ch03) | The book uses 0.4 (ch03, so here too, for consistency). NCERT gives 0.71. The book's policy is the NCERT value in exam-facing text with the measured value in a note | Table tab:alc-acidity has a note giving NCERT's 0.71 and the 0.3--0.7 range. Recommendation: change ch03 and this chapter together to 0.71 in the text, keeping 0.4 as the measured value in a note; the conclusions (stronger than carbonic acid, liberates CO2) do not change Resolved 2026-12-11: ch03, ch07 and ch09 all use NCERT 0.71 in text, tables and problems; ch07 note gives the measured ~0.4. No other volume quotes picric acid. | fixed (already resolved) |

## Class-10-ready enrichment of the whole main text (2026-12-09)

Same brief as Vol I ch01. Two writers (alcohols; phenols and ethers). All existing content, labels and numbers kept;
every new number recomputed.

| # | where | change | status |
|---|---|---|---|
| O1 | alcohols | Class 10 ethanol subsection with question table; hydration and hydride-reduction mechanisms; hydrogen-bonding method and examples; pKa comparison toolkit; O–H versus C–O cleavage as the organising idea (Figure alc-bond-cleavage-map, 18O example); Lucas test by carbocation profiles (Figure alc-carbocation-profiles); dehydration and Saytzeff; oxidation-level table | fixed |
| O2 | phenols | Cumene process and mass balance; phenoxide stabilisation in four steps, resonance method, substituent table and acidity ladder (Figure alc-phenol-acidity-ladder); why –OH activates; bromination conditions; Kolbe and Reimer–Tiemann electrophiles (comparison table) | fixed |
| O3 | ethers | C4H10O boiling-point puzzle; Williamson halide choice (Figure alc-williamson-sn2-e2) and planning method; HI cleavage prediction method | fixed |
| O4 | every section | Check-your-understanding box | fixed |
