# Review log: Volume II, Chapter 2, Isomerism and Stereochemistry

File `chapters/vol2/ch02-isomerism.tex`; figures `figures/vol2/isomer_*.tex`. Reviewed 2026-12-06.
Every number was recomputed in Python (standard library); every R/S label in a drawing or problem was
checked by computing the signed volume of the four priority vectors from the drawn 2D angles plus
wedge/hash depth, and every figure was rendered at 150 dpi and looked at.

Census (`tools/census.py`, row vol2/ch02-isomerism), before: keybox 3, ideabox 2, exbox 3, archetypes 12,
misconception 3, beyondbox 1, figures 12, methodbox 0, tablebox 0, derivbox 0, words 5691.
After: see the end of this file.

## Correctness

| # | where | problem | fix | status |
|---|---|---|---|---|
| C1 | Prob. 9.4 (2-bromobutane R/S) | Ambiguous: with CH3 left and C2H5 right in the plane, the answer is R if the Br wedge is drawn up and S if drawn down; the question did not say, the solution assumed "Br at the top". | Question now fixes the geometry (in-plane CH3 down-left, C2H5 down-right, Br wedge and H hash both up); R verified by vector calculation. | fixed |
| C2 | Prob. 8.3 | "Which is the smallest chiral alkane" among options of different sizes is ill-posed (3-methylhexane is one of two smallest chiral alkanes, and the question did not ask for it). | Reworded to "Which of the following alkanes is chiral?"; solution says why each other option is achiral and notes C7 is the smallest. | fixed |
| C3 | Prob. 4.4 | Intramolecular H-bond in ethane-1,2-diol said to be "worth more than 10 kJ/mol": overstated (the gauche preference is a few kJ/mol). | "worth a few kJ mol-1". | fixed |
| C4 | Opening | "A century later" thalidomide (1874 to 1957-61 is about 85 years). | "Less than a century later"; connection box "late 1950s". | fixed |
| C5 | Misconception after ee | Hard-coded "Section 11" (wrong number and against the rules). | `Section~\ref{sec:isomer-naming-configurations-r}`. | fixed |
| C6 | Maleic/fumaric bullet | Maleic acid's lower m.p. was explained only as "internal hydrogen bond reduces intermolecular bonding"; fumaric's two-sided intermolecular H-bonding not mentioned. | Explained both sides. | fixed |
| C7 | Checked, correct | E/Z of BrClC=CHF, 2-bromobut-2-ene (Z with methyls trans), Prob. 6.3, 6.4, practice 7 (Z); R/S of D-glyceraldehyde (R), L-glyceraldehyde (S), L-lactic acid (S), L-alanine (S), tartaric (2R,3R)/(2S,3S)/meso (2R,3S), butan-2-ol figure (R left, S right), new practice 10 (S); isomer counts C4H9Cl 4, C4H10O 7, C5H11Cl 8 (3 chiral, 11 total), C6H14 5, C4H8 5/6, C7H8O 5, C8H10 aromatic 4, esters C4H8O2 4, butan-2-one enols 3; geometrical counts 4, 3, 6; stereoisomer counts 2, 3, 4, 4, 16; [alpha] 32.5, -30; ee 50% (75:25), 2.4 deg; butane 70% anti; ethane barrier 5RT. | No change needed. | fixed |
| C8 | Keybox, meso formulae | Formulae correct but unexplained, and the condition "two identical halves" vague. | Condition stated (chain reads the same from either end); proof added (Derivation, Fischer-string counting), which also proves the geometrical-isomer table. Both checked by brute-force enumeration logic for n = 2, 3, 4. | fixed |
| C9 | Enol content | Figure claimed ">99.99% keto"; true but understated by four orders of magnitude, and "C=O much stronger than C=C" given without numbers. | Bond-enthalpy estimate (keto 1507 vs enol 1435 kJ/mol, 72 kJ/mol) and measured Delta G about 47 kJ/mol (pK_E 8.3) giving enol fraction about 5e-9; figure now says "more than 99.9999%" / "a few molecules in 10^9". | fixed |
| C10 | pi bond rotation | "about 260 kJ/mol" with no source. | 614 - 348 = 266, "about 265 kJ/mol", using the ch01 values (C=C 614, C-C 348) for consistency. | fixed |

## Explanation and foundations

| # | where | problem | fix | status |
|---|---|---|---|---|
| E1 | Opening | No "What this chapter does" motivbox; no links back to ch01 / Vol I bonding, equilibrium. | Added motivbox with \chref links back (orgfound, bonding, equilibrium) and forward (hydrocarbons, halo, carbonyl, biomolecules). | fixed |
| E2 | What isomers are | Defined isomers without the question that motivates them; "configurational" vs conformational distinction missing. | Opened with ethanol/methoxymethane; explained conformational vs configurational by whether a bond must break. | fixed |
| E3 | Chain isomerism | Boiling-point trend asserted ("reducing the surface area") without the London-force reasoning. | Explained contact area and dispersion forces, linked to Vol I bonding. | fixed |
| E4 | Functional isomers table | List with no reason why these pairs go together. | Explained via degree of unsaturation (link to ch01 section); DoU column added. | fixed |
| E5 | Metamerism | Not said that IUPAC treats it as position isomerism. | One sentence added; pentan-2-one/pentan-3-one example. | fixed |
| E6 | Tautomerism | Role of acid/base catalyst not stated; why keto wins not quantified. | Catalyst sentence; bond-enthalpy and Delta G argument (C9). | fixed |
| E7 | Conformations | Dihedral angle never defined; staggered/eclipsed not defined; torsional strain only asserted; RT comparison not computed. | Defined dihedral angle, staggered, eclipsed; VSEPR-style explanation; RT = 2.48 kJ/mol computed. | fixed |
| E8 | Butane | Energies stated without origin; 70% anti stated without working. | Eclipsing-increment table (H/H 4, H/Me 6, Me/Me 11, gauche 3.8) reproducing 12, 16, 19; worked example of the anti population from Delta G = -RT ln K with the two gauche forms. | fixed |
| E9 | Geometrical isomerism | pi-bond picture only in words. | New figure isomer_pi_bond_rotation; link to ch01 sigma/pi section. | fixed |
| E10 | Properties of cis/trans | Stability (trans more stable) missing; but-2-ene dipole not given. | Stability bullet (hydrogenation, about 4 kJ/mol); cis-but-2-ene 0.25 D. | fixed |
| E11 | CIP rules | Why atomic number (a convention) not said; "first point of difference" not contrasted with summing; next-sphere exploration only in the figure. | Added; methodbox "Assigning E or Z". | fixed |
| E12 | Optical activity | Why chiral molecules rotate light not addressed; why racemates form not addressed. | "Stated without proof, because ..." (circular birefringence); racemates from achiral reactions; units trap (g/100 mL). | fixed |
| E13 | ee | Formula stated without derivation; no worked example. | Derivation box; worked example (+20 of +80: 25% ee, 62.5:37.5). | fixed |
| E14 | R/S | No worked use on a 3D drawing; no reason for "reverse when H is towards you"; no explanation of the Fischer 90 deg rule. | Methodbox with step 4 (clock seen from behind); worked example on Fig. enantiomers; Fischer rules explained from the meaning of the lines; misconception box on forgetting to reverse. | fixed |
| E15 | Diastereomers/meso | Why diastereomers differ physically not explained; meso vs racemate not distinguished. | Added; worked example 2,3-dibromopentane (4) vs pentane-2,3,4-triol (4, 2 meso). | fixed |
| E16 | Limits | No limits of the "four different groups" rule. | Beyond box: allenes, hindered biphenyls, amine inversion; symmetry is the real test. | fixed |
| E17 | Stereocentres | No worked example of finding stereocentres. | Example (2-chlorobutane, 3-chloropentane, 2-methylbutan-1-ol, alanine). | fixed |
| E18 | Chair beyond box | Ring strain of a planar ring not explained; ring flip not mentioned; 95% equatorial not quantified. | Added planar 120 deg argument, ring flip, K = 19 (95%) for methylcyclohexane, tert-butyl > 99.98%. | fixed |

## Figures

| # | where | problem | fix | status |
|---|---|---|---|---|
| F1 | isomer_cyclohexane_chair (was inline tikz in the beyond box) | Chair sketch cramped and wrong: not a chair shape, some equatorial bonds pointed into the ring, one axial bond crossed the ring, labels detached; not a numbered, captioned figure. | Redrawn from a projected 3D chair (axial red, equatorial blue, nearer bonds haloed), plus the methylcyclohexane ring flip with the 1,3-diaxial H atoms marked; figbox with caption, cited. | fixed |
| F2 | isomer_conformations_ethane_newman | Sawhorse was not a projection of ethane: both carbons' bonds splayed to one side ("claws"); eclipsed Newman H labels overlapped. Only staggered sawhorse shown. | Regenerated from 3D coordinates: staggered and eclipsed in both sawhorse and Newman (2x2 grid), labels separated; \tikzfig (no macro parameters). | fixed |
| F3 | NEW isomer_butane_newman | Text described anti/gauche/eclipsed/fully eclipsed butane but no drawing showed them. | Four Newman projections with CH3 in red, dihedral angles and energies. | fixed |
| F4 | isomer_potential_energy_butane | "fully eclipsed" label clipped at the y-axis; "anti" sat on the x-axis; "19 kJ/mol" label overlapped the curve; eclipsed (16) and gauche values unlabelled. | Labels moved and given values; 19 kJ/mol arrow moved outside the plot; ethane curve (dashed, 12.5 kJ/mol) added for comparison. | fixed |
| F5 | isomer_keto_enol_tautomerism | Enol drawn with the CH2 hydrogen directly below the O-H hydrogen, so it looked like a four-membered ring; enol H not red; equilibrium arrow thin and labels misaligned. | Redrawn with trigonal angles; red H on O; tabular layout with aligned names and populations. | fixed |
| F6 | isomer_geometrical_isomerism_needs | Substituents on sp2 carbons drawn at 90 deg (not 120 deg); 2-methylpropene labels "CH3 H" crowded. | Redrawn with 120 deg geometry; dipole moments added. | fixed |
| F7 | isomer_shape_decides_chemistry | Same 90 deg distortion; anhydride and fumaric names collided after redraw. | 120 deg geometry, tabular layout, m.p. values. | fixed |
| F8 | isomer_applying_cip_rules | Boxes not in priority order and two ranked groups (tert-butyl, ethyl) missing from the boxes; explanatory text at scriptsize grey. | Seven boxes in rank order with ">" between, footnotesize explanation of first-sphere and next-sphere comparison. | fixed |
| F9 | isomer_assigning_r_s | Centre panel claimed "vertical: away" but vertical bonds drawn plain (should be hashed); arc arrowhead overlapped the label "2 (CHO)". | Vertical bonds hashed; arcs resized clear of labels; text reworded. | fixed |
| F10 | isomer_enantiomers_butan_2 | In-plane bonds 90 deg apart (poor tetrahedral picture); no priorities. | Redrawn (in-plane 90/-30, wedge and hash below); priorities and direction under each; R/S re-verified. | fixed |
| F11 | isomer_three_stereoisomers_tartaric | meso structure drawn at a different scale (inside a nested tikzpicture); no mirror between the enantiomers. | All three drawn in one picture at one scale; mirror line between enantiomers; racemate m.p. 206 deg C added. | fixed |
| F12 | isomer_polarimeter_analyser_turned | Labels at three different heights, two touching; no arrows between rotated plane, analyser and observer; analyser not shown turned. | Labels in two staggered rows; arrows completed; analyser drawn turned. | fixed |
| F13 | NEW isomer_pi_bond_rotation | Needed (E9). | p orbitals parallel vs perpendicular. | fixed |
| F14 | NEW isomer_e_z_example | E/Z example described without a drawing. | Z and E isomers of BrClC=CHF with higher-priority groups in red. | fixed |
| F15 | isomer_chain_isomers_c5h12, isomer_family_tree_isomerism | Checked: carbon counts 5/5/5, labels legible. | Caption now explains bond-line convention. | fixed |

## Notation

| # | where | problem | fix | status |
|---|---|---|---|---|
| N1 | whole chapter | 18 em dashes. | Rewritten with commas, colons, parentheses. | fixed |
| N2 | boxes | Every box had an empty title. | Titles added; labels ex:isomer-..., der:isomer-..., tab:isomer-.... | fixed |
| N3 | [alpha]_D | Subscript D italic. | Upright \mathrm{D}. | fixed |
| N4 | names | N-ethylethanamine N not italic; "1-bromo-1-chloropropene" lacked locant; cresols/benzyl alcohol/anisole without systematic names. | *N*-; 1-bromo-1-chloroprop-1-ene; methylphenols, phenylmethanol, methoxybenzene. | fixed |
| N5 | tables | Untitled tabulars. | Four labelled, cited tableboxes. | fixed |

## Coherence

| # | where | problem | fix | status |
|---|---|---|---|---|
| H1 | section openings/ends | Sections began abruptly. | Each part opens with why it comes next and ends with a bridge sentence. | fixed |
| H2 | Summary | Missing (TODO). | Ten bold-led items and "What to carry forward" with \chref links. | fixed |
| H3 | cross-chapter data | Checked ethane barrier 12.5 kJ/mol (ch05), C=C 614 / C-C 348 (ch01), fructose (-) (ch11): consistent. | none | fixed |

## Problems

| # | where | problem | fix | status |
|---|---|---|---|---|
| P1 | all 12 problem types | No \tell or \trap. | Added a Tell and a specific Trap to each. | fixed |
| P2 | Practice | Only 8 problems. | 14, graded, covering structural, conformational, geometrical, optical, rotation and ee; answers same count and order, all recomputed. | fixed |
| P3 | Solutions | Several solutions gave the letter without the reason for the other options (5.1, 5.2, 8.1, 1.4). | Reasons added. | fixed |

## Census after

After the final build: keybox 3, ideabox 2, methodbox 3, tablebox 4, derivbox 2, exbox 9, archetypes 12,
misconception 4, beyondbox 2, figures 16 (15 floats + 1 figbox; 4 new), words 10677.
`tools/qualitygate.py`: PASS. No open entries; no `owner` items.

## Class-10-ready enrichment of the whole main text (2026-12-09)

Same brief as Vol I ch01. One writer. All existing content, labels and numbers kept; every new number and isomer
count recomputed (counts by brute-force enumeration).

| # | where | change | status |
|---|---|---|---|
| S1 | classification | Decision flow chart (Figure isomer-decision-flowchart) with method box; classification examples | fixed |
| S2 | structural | Counting toolkit and skeleton-generation method; worked counts C7H16 (9), C4H8Cl2 (9; 13 with stereo), C5H10O carbonyls (4+3), C5H10 (5+5), C3H9N (4), aromatic C7H7Cl (4) | fixed |
| S3 | geometrical | Restricted rotation from π overlap and Boltzmann factors; CIP ranking method and examples; product-rule toolkit and geometric-isomer counts; limits | fixed |
| S4 | optical | Mirror test; derivation of exactly two arrangements; hands analogy and where it breaks; polarisation picture; R/S three ways (Figure isomer-r-s-three-drawings); Fischer swaps; meso test | fixed |
| S5 | correctness | Enol fraction of propanone 5.8e-9; π estimate 266 kJ/mol; racemate needs no chiral influence; meso "halves cancel" labelled an image. All stereo labels in figures verified by signed volume | fixed |
| S6 | every section | Check-your-understanding box | fixed |
