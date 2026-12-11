# Review log: Volume II, Chapter 6, Haloalkanes and Haloarenes

Full review and upgrade pass, 2026-12-06 (second pass, after the pilot upgrade). File:
`chapters/vol2/ch06-haloalkanes.tex`; figures `figures/vol2/halo_*.tex`.
Census before this pass: exbox 8, mechbox 3, tablebox 3, derivbox 0, methodbox 0, figure 4, words 9268.
After: exbox 9, ideabox 3, mechbox 4, tablebox 4, derivbox 1, methodbox 1, figure 6, words 11636.

## Correctness

| # | where | problem | fix | status |
|---|---|---|---|---|
| 1 | 6.3.1 reason 1 | Compared NCERT's 169 pm (chlorobenzene) with "about 177 pm in a haloalkane", which disagrees with the 178 pm for CH3Cl in Table tab:halo-cx-bonds | Compared with 178 pm in CH3Cl (citing the table); a new `notepanel` gives the measured values (about 174 pm chlorobenzene, 178 pm chloromethane), as the NCERT-versus-measured policy requires | fixed |
| 2 | 6.3.1 opening | Dow process "6--8% NaOH": no source | Now "aqueous NaOH at typically about 623 K and 300 atm" (NCERT's temperature and pressure) | fixed |
| 3 | Fig. halo-sn2-relative-rates caption | "Each step from methyl to tertiary costs one or two powers of ten" contradicts the data (methyl to ethyl 30x, ethyl to isopropyl 40x, isopropyl to tertiary more than 10^4) | Caption states the factors of 30 to 40, then the collapse at tertiary | fixed |
| 4 | 6.1.1 polarity | Implied every C--X bond is polar by electronegativity, but Pauling's C and I are both 2.5 | Gives the Pauling values and adds a limits sentence: CH3I still has 1.64 D (lone pairs, polarisability); practice answer 12 reworded to match | fixed |
| 5 | Keybox and Key idea "four factors" | CN- listed with I- and RS- as a "weak base" | CN- now called moderately basic, kept apart from I-, Br-, RS- | fixed |
| 6 | Table tab:halo-mechanism-map, 2° with OH- | A first draft said "E2" only; NCERT's 2-bromopropane + aqueous KOH gives the alcohol | Cell reads: both, S_N2 if aqueous and cool, E2 if alcoholic and hot | fixed |
| 7 | Recomputed | Partial charges (0.28, 0.22, 0.20, 0.16), methane volumes (680 mL; 2 H), yield (10.9 g), C3H8O (4.99e-3 vs 4.98e-3 mol), boiling points in K, rotation after 10% exchange (0.80): all rechecked in Python | none needed | fixed |
| 8 | E2 mechbox (new) | Checked that the drawn anti-periplanar conformer of 2-bromobutane gives (E)-but-2-ene: front groups H(C3) and CH3(C2) end up cis, so the two CH3 groups are trans | as drawn | fixed |

## Explanation and foundations

| # | where | problem | fix | status |
|---|---|---|---|---|
| 9 | 6.2 (new 6.2.5) | The choice among S_N1, S_N2, E1 and E2 was given as rules of thumb (one keybox), not derived | New subsection "Choosing among the four mechanisms": a Key idea deriving the outcome from substrate (sterics against cation stability), reagent (nucleophilicity against basicity), solvent and temperature (entropy, ΔG = ΔH − TΔS); a decision table (tab:halo-mechanism-map); a method box; a worked example with four cases; a "where the scheme stops" paragraph | fixed |
| 10 | 6.2.1 | Steric hindrance asserted, not explained | Explained through the five-coordinate transition state: groups at about 90° to the partial bonds collide | fixed |
| 11 | 6.2.1 | Nucleophilicity, basicity and solvent were one sentence; protic versus aprotic was not defined | New subsubsection "The nucleophile and the solvent": charge, period trend, group trend (solvation, polarisability), protic and aprotic defined, why bare anions react faster; links to ch:electronic | fixed |
| 12 | 6.2.1 and 6.2.2 | Rate laws stated as experimental facts only | New derivbox "Rate laws from the two mechanisms" (elementary step plus rate-determining step, linked to the law of mass action in Vol I ch06) | fixed |
| 13 | 6.2.2 | Carbocation order and solvent effect stated, not reasoned | Recalls the empty p orbital, +I effect, hyperconjugation and resonance, and the Hammond postulate; explains why polar protic solvents stabilise the ionisation transition state | fixed |
| 14 | 6.2.1, 6.2.2 | No limits stated for either mechanism | "Where the S_N2 picture stops" and "Where the S_N1 picture stops" paragraphs (tertiary/neopentyl; methyl/1° unless allylic or benzylic; vinyl/aryl; 2° borderline) | fixed |
| 15 | 6.2.1 | Allylic and benzylic S_N2 acceleration claimed but not explained | One sentence: p-orbital overlap with the π system in the transition state | fixed |
| 16 | 6.2.4 | E2 anti-periplanar requirement stated without reason; E1 a single clause; Saytzeff and Hofmann unexplained | Orbital reason for anti-periplanar (parallel p orbitals; attack on the back lobe of σ*); E1 paragraph tied to S_N1; Saytzeff from alkene stability (hyperconjugation, transition state partly alkene); Hofmann from sterics | fixed |
| 17 | 6.1.1 | Leaving-group ability asserted ("least basic anion") | Explained: X leaves with the pair; weak base = stable anion; HI, HBr, HCl strong and HF weak, so I- is the best leaving group | fixed |
| 18 | 6.2.6 Grignard | Polarity reversal not quantified | Electronegativities C 2.5, Mg 1.2 added | fixed |

## Figures

| # | where | problem | fix | status |
|---|---|---|---|---|
| 19 | Mechbox S_N2 | The curly arrow started over the minus sign of "HO-" (no lone pair drawn); the hashed H at 310° sat under the C--Br arrow; the H atoms were not drawn as an umbrella opening away from Br (reactant) and away from OH (product) | O drawn with three lone pairs and the charge; the arrow starts at a lone pair and ends at C; H atoms at 110/220/255° (reactant) and their mirror 70/320/285° (product) | fixed |
| 20 | Mechbox S_N1 | The curly arrow from the C--Br bond ran up through the upper CH3 label | Arrow drawn below the bond to Br | fixed |
| 21 | Mechbox S_NAr (pilot fix kept) | Reaction arrows sat at substituent level, not ring level | Arrows lowered to the ring centre | fixed |
| 22 | Fig. halo-sn1-racemisation (new) | The text described attack on the two faces of a planar cation with no picture | New TikZ figure: edge-on planar cation, empty p lobes, attack from both sides, the two mirror-image alcohols. At 150 dpi: water labels first showed a diaeresis lone pair (looked like "Ö"), so plain H2O; the "empty p orbital" label was moved off the R1 bond | fixed |
| 23 | Fig. halo-chlorobenzene-resonance (new) | The +R effect and partial double bond (6.3.1) and o/p direction (misconception box) were described with no structures | New chemfig figure: 5 structures, curly arrows on the first, Cl lone pairs, Cl+ charges, ⊖ on C2, C4, C6. 150 dpi fixes: the para ⊖ fell below the bounding box onto the caption (moved to -145° plus extra space); the + touched a lone pair; the second curly arrow ended in empty space (re-routed into C2). Every ring checked for bond positions | fixed |
| 24 | E2 mechbox (new) | first render at atom sep 2.0em: the hashed CH3 and the H labels overlapped and the arrows were cramped | atom sep 2.8em, substituents at ±45°/±135°; re-rendered | fixed |
| 25 | All six figures and four mechboxes | Audited at 150 dpi against captions: rates (bars, tick labels on two lines, log axis), energy profiles (species labels clear of axes and curve), comparison panel, Meisenheimer (ring bonds and charges per structure), racemisation, chlorobenzene resonance | nothing further found | fixed |
| 26 | Mechbox headers | A mechbox title was orphaned at the bottom of a page | `\needspace{10\baselineskip}` before each mechbox | fixed |
| 27 | Figs. Meisenheimer and chlorobenzene resonance | Ring charges drawn as ⊖ (\ominus). CLAUDE.md reserves `^\ominus` against use as the standard-state sign, but here it is a charge, the usual organic convention, and a plain "−" at a ring vertex was too small to see | Kept ⊖; both captions say it is a negative charge Resolved 2026-12-11: CLAUDE.md notation now explicitly allows ⊖/⊕ for charges drawn on structures; ^\circ stays the standard-state mark. | fixed (already resolved) |

## Notation

| # | where | problem | fix | status |
|---|---|---|---|---|
| 28 | 6.1.1 ideabox, 6.2.1 mechbox | Unicode δ and σ in prose (δ+ carbon, σ*) | `\(\delta+\)`, `\(\sigma^*\)` | fixed |
| 29 | 6.2 opening | Nu and X used without definition in this chapter | Defined at first use | fixed |
| 30 | 6.2.4 | α- and β-carbon not defined here | Defined (β-H on the carbon next to the C--X α-carbon) | fixed |
| 31 | Whole chapter | Checked against the book-wide notation: STP 22.7 L (examples, practice 13), K for temperatures, no Greek inside \mathrm, `\ddagger` for the transition state, E_a as in ch:electronic | none needed | fixed |

## Coherence

| # | where | problem | fix | status |
|---|---|---|---|---|
| 32 | motivbox | Did not mention E1/E2 or choosing the mechanism | Updated | fixed |
| 33 | 6.1.3 end | Part 1 ended abruptly | A closing sentence leads into Part 2 | fixed |
| 34 | 6.2 opening | Did not say that elimination and the four-factor choice were coming | Signposts Section 6.2.4 and the new 6.2.5 | fixed |
| 35 | 6.1.1 | The bond paragraph started without saying why polarity and strength matter | An opening question and the "where / how fast" framing | fixed |
| 36 | Cross-chapter | Vol II ch03 (prob:elec-3-4) gives chloromethane C--Cl as 177 pm; this chapter and NCERT's table give 178 pm | Not editable here; recommend ch03 change 177 to 178 Resolved 2026-12-11: prob:elec-3-4 now reads chloromethane 178 pm (NCERT), matching this chapter and Vol I ch04. | fixed (already resolved) |
| 37 | Cross-chapter | ch03 already has a generic one-step/two-step energy-profile figure | This chapter's profile figure is specific (actual species) and the text cites ch03's section; no duplication of text | fixed |

## Problems

| # | where | problem | fix | status |
|---|---|---|---|---|
| 38 | Problem type 6 (substitution vs elimination) | Method was a list | Method now classifies substrate and reagent and reads Table tab:halo-mechanism-map | fixed |
| 39 | Summary | No item for elimination mechanisms or for choosing the mechanism | Two items added (11 in total) | fixed |
| 40 | All problem types | Checked: Tell/Method/Trap present, at least two problems each, levels in order, every solution final; practice answers recomputed | none needed | fixed |

## Class-10-ready enrichment of the whole main text (2026-12-09)

Same brief as Vol I ch01. One writer. All existing content, labels and numbers kept; every new number recomputed.

| # | where | change | status |
|---|---|---|---|
| X1 | C–X bond, preparation | Polarity and length pictures; leaving-group reasoning; why each preparation order holds; SOCl2 yield example | fixed |
| X2 | SN2 and SN1 | Rate-order toolkit and rate-data example (data labelled illustrative); arrows justified; SN1 in three steps; inversion and racemisation (rotation example); log-scale toolkit; nucleophile ranking | fixed |
| X3 | elimination, decision | E1 mechanism box; Saytzeff from TS energy and alkene stability (Figure halo-saytzeff-profile); decision flowchart (Figure halo-mechanism-flowchart) with fifth step and worked secondary-halide case | fixed |
| X4 | Grignard, haloarenes, polyhalogens | Polarity reversal; four reasons haloarenes resist; SNAr with arrows; EAS on chlorobenzene; benzyne and freon-number beyond boxes | fixed |
| X5 | figures | E2 arrow now starts on ethoxide oxygen lone pair (was mid-label); SN1 capture step and SNAr steps given curly arrows | fixed |
| X6 | every section | Check-your-understanding box | fixed |
