# Review log: Volume I, Chapter 4, Chemical Bonding and Molecular Structure

File: `chapters/vol1/ch04-bonding.tex`. Figures: `figures/vol1/bond_*.tex`. Review and upgrade pass, 2026-12-06.

Census row (`tools/census.py`), before → after:

| | defbox | keybox | ideabox | methodbox | tablebox | derivbox | exbox | archetype | beyondbox | misconception | challenge | motivbox | figures | words |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| before | 0 | 9 | 1 | 0 | 0 | 0 | 0 | 23 | 2 | 11 | 0 | 0 | 20 | 13 509 |
| after | 4 | 8 | 2 | 3 | 11 | 3 | 19 | 23 | 3 | 14 | 4 | 1 | 26 | 25 234 |

Gate: `qualitygate.py` FAIL (about 90 reasons) → PASS. Stylecheck: 210 issues → 0. Build: 2 overfull boxes → 0, 0 errors.

## Correctness

| # | Where | Problem | Fix | Status |
|---|---|---|---|---|
| C1 | Bond polarity, display after "polar" (old line 919) | `\mathrm{H^{\delta+}{-}Cl^{\delta-}}` printed the Greek letters as ligatures ("Hffi+ –Clffi−") | Rewritten as `\overset{\delta+}{\mathrm{H}}{-}\overset{\delta-}{\mathrm{Cl}}` (δ outside `\mathrm`); grep of chapter and figures finds no other Greek in `\mathrm` | fixed |
| C2 | Lattice enthalpy, Born–Haber table | Lattice enthalpy defined with both signs and given as −788 in the table, against NCERT and ch05 (which use +788) | NCERT definition (+788, separation into gaseous ions) in a `defbox`; the cycle's lattice-forming step is labelled −Δ_lattice H; the other convention mentioned once | fixed |
| C3 | Problem type VSEPR (old arch 11), method | "lone pairs always take equatorial sites in the 5- and 6-domain cases": wrong for six domains (XeF4's lone pairs are trans) | Method rewritten (equatorial for five domains, opposite each other for six); explanation added to the text | fixed |
| C4 | Fig. electron-domain-geometries (figbox in old arch 11) | Tetrahedron drawn as a planar cross labelled 109.5°; SN 5/6/7 drawings were not a trigonal bipyramid, an octahedron or a pentagonal bipyramid; it duplicated fig. five-vsepr-electron | Figbox removed and file deleted (duplicate and wrong); fig. five-vsepr-electron redrawn correctly | fixed |
| C5 | Fig. two-kinds-hydrogen (b) | The benzene ring of o-nitrophenol had no double bonds (drawn as cyclohexane); nitro group had no charges | Redrawn in chemfig: Kekulé ring, N⁺(=O)O⁻, O–H⋯O hydrogen bond closing a six-membered ring | fixed |
| C6 | Fig. lone-pairs-squeeze | NH3 drawn T-shaped (90°/180° angles) while labelled 107°; CH4 projection with an H on top of C | Redrawn in 3D with wedges and dashes, pyramidal NH3, angle arcs 109.5°/107°/104.5° | fixed |
| C7 | Old arch 7, prob 7-2 | Solution hedged ("NF3 vs PH3 is close and context-dependent"), not final | Final order NH3 107° > NF3 102° > PH3 93.6° with the reasons | fixed |
| C8 | Old arch 14, prob 14-5 | Broken markup (`\textbf{\emph{, and when ...}}`) made the fill-in question unreadable | Rewritten as a proper fill-in question with blanks | fixed |
| C9 | Old arch 13, prob 13-3 | A dipole-moment question filed under "Hybridisation change and MO wavefunctions"; options listed without letters (c), (d) | Moved to the dipole problem type (now prob 9-4) with four lettered options | fixed |
| C10 | Old arch 23, prob 23-3 | Assertion–Reason answers written as prose with no option scheme | Standard options (a)–(d) defined in `\tell`; answers give the letter and reason; added a (b)-type item (O2 paramagnetism vs double bond) | fixed |
| C11 | Prob KCl % ionic (now 6-3) | Used e = 1.6×10⁻¹⁹ (80.2%) | Recomputed with 1.602×10⁻¹⁹: μ_ionic = 4.17×10⁻²⁹ C m, 80% | fixed |
| C12 | Bond enthalpy, "Two refinements worth knowing" | Heading promised two refinements, list had one, and a `connection` box split the list | Rewritten: two trends (bond order; atom size), then a separate mean-bond-enthalpy subsection with the NCERT water example (502, 427, mean 464.5) | fixed |
| C13 | Opening: physics of the H2 curve | "nucleus–nucleus repulsion scales like 1/r and there is nothing to screen it" implied attraction and repulsion scale differently | Rewritten: attractions win while the nuclei are screened; once the clouds overlap the screening fails and repulsion grows faster | fixed |
| C14 | Fajans misconception | "Covalent character does not make a bond weaker ... makes it more directional": confused and unsupported | Replaced: a low melting point of AlCl3 reflects weak forces between Al2Cl6 molecules, not weak Al–Cl bonds | fixed |
| C15 | Born–Haber figure | Level labels wrong/incomplete ("Na⁺+e⁻" missing ½Cl2), "+121" over a label, −788 label on the dashed line, not to scale | Redrawn to scale with every state fully labelled, −788 = −Δ_lattice H, Δ_fH° = −412 | fixed |
| C16 | Data cross-check | Values checked against ch03 (Δ_iH Na +496, IE2 Na 4560, Mg 738/1451, Δ_egH Cl −349, Pauling χ F 4.0), ch05 (H–H 436, Cl–Cl 242, H–Cl 431, N≡N 946, NaCl lattice +788), Vol II ch01 (C–C 154/134/120 pm, 348/614 kJ mol⁻¹, C–H 109/108/106 pm), ch03 VII (benzene 139 pm, resonance energy ≈150), ch06 halo (C–Cl 178 pm), ch09 (C=O 121 pm) | All agree; NCERT χ table added (one decimal) | fixed |
| C17 | Every number | Recomputed in Python: Born–Haber −412; KCl lattice 717; MgO/NaCl Coulomb ratio 5.3 vs measured 4.8; H2 7.24×10⁻¹⁹ J per bond, 216 kJ per g; HCl 6.10 D ionic, 17%; HBr 6.77 D, 11.7%; water μ_OH 1.51 D; s-character of water's O–H hybrids 20%; Coulson angles 109.47/120/180°; ortho/meta dipole ratio √3; covalent-radius C–Cl 176.5 pm; all MO bond orders and unpaired counts (Li2 to Ne2, ions, CO, NO, CN⁻, C2²⁻, N2²⁻) | — | fixed |

## Explanation and foundations

| # | Where | Problem | Fix | Status |
|---|---|---|---|---|
| E1 | Opening | No hook linking to observations; no "what this chapter does" | New hook (why atoms join; bent water, magnetic O2, floating ice) and `motivbox` linking back to ch02/ch03 and forward to ch05–08 and Vol II ch01, ch03, ch06 | fixed |
| E2 | Foundations | No worked use of the energy curve | `exbox` energy released per H–H bond and per gram of H2 | fixed |
| E3 | Lewis symbols, octet | Kössel–Lewis origin missing; why "eight" unexplained; group rule given as "units digit" | History; 8 = one s + three p orbitals × 2 (Pauli); group rule explained (minus ten for groups 13–18 because the d subshell fills) in a `tablebox` | fixed |
| E4 | Octet limitations | No diborane in text though a problem type and a figure relied on it; no Al2Cl6; NCERT's "other shortcomings" (noble-gas compounds, no shape, no energy) missing | Diborane 3c–2e bonding explained with the figure in the text; Al2Cl6 dimer; shortcomings paragraph; `exbox` classifying violations; `beyondbox` titled and corrected | fixed |
| E5 | Ionic bonding | Why NaCl and not NaCl2, why MgO is Mg²⁺O²⁻ not explained; how lattice enthalpies are found not stated | Paragraph using IE2 (4560 vs 1451) and lattice enthalpy; lattice enthalpies found by closing the cycle; Madelung constant "stated without derivation, because"; `exbox` charge/size estimate | fixed |
| E6 | Fajans' rules | Rules listed without polarising power / polarisability; no worked use | Both terms defined, each rule reasoned, Cu⁺ explained, `exbox` NaCl < MgCl2 < AlCl3 with melting data | fixed |
| E7 | Lewis structures | Procedure as a plain list; worked examples as subsections | `methodbox`; CO2 and NH4⁺ as `exbox`es with a new step-by-step figure | fixed |
| E8 | Formal charge | Formula stated, "derivation" thin; no comparison of competing structures | `derivbox`; `exbox` O=C=O vs O≡C–O; contrast with oxidation number (ch07) | fixed |
| E9 | Resonance (relied on by Vol II ch03) | No rules for valid canonical forms, no ranking of contributors, no link to delocalisation and parallel p orbitals, ozone data missing | Ozone data (128 vs 148/121 pm) and figure with curly arrows; delocalisation; `methodbox` of four rules; contribution criteria; resonance energy (benzene ≈150); nitrate `exbox`; tautomer misconception; forward links to `\chref{ch:electronic}` | fixed |
| E10 | Back-bonding | Problem type 19 used pπ–pπ back-bonding never explained | New subsubsection on BF3 back-bonding and the BF3 < BCl3 < BBr3 order | fixed |
| E11 | Bond length | Covalent and van der Waals radii missing; no data table | Both radii defined; `tablebox` of lengths and enthalpies; `exbox` covalent-radius estimate of C–Cl | fixed |
| E12 | Bond enthalpy | No worked use | `exbox` Δ_rH of H2 + Cl2 from bond enthalpies (−184, as ch05) | fixed |
| E13 | Bond polarity / dipole | No electronegativity data; no vector derivation; percentage ionic character only in a problem | NCERT χ `tablebox`; `derivbox` μ = 2μ_b cos(θ/2); `exbox`es on HCl % ionic and on water / dichlorobenzenes; NH3/NF3 figure | fixed |
| E14 | VSEPR | Why pairs repel, multiple-bond effect, octahedral lone pairs and the limits of VSEPR missing | Added Pauli/charge reason, methanal 116°, trans lone pairs in octahedra, "Where VSEPR fails" (PH3, H2S, transition metals); `methodbox`; `exbox` ClF3, I3⁻, XeF4 | fixed |
| E15 | VB theory | Positive/negative/zero overlap and conditions for bonding missing; no σ/π counting example; no statement of VB's failure for angles | Overlap subsection with new figure; conditions; `exbox` σ/π count in propenenitrile; paragraph on 90° predictions motivating hybridisation | fixed |
| E16 | Hybridisation (relied on by Vol II) | Promotion step absent; features and conditions (NCERT) absent; d-orbital hybridisation (PCl5 axial 240 / equatorial 202 pm, SF6) absent; s-character effects only asserted | `defbox` with features and conditions; promotion and mixing; types with examples; Coulson `beyondbox`; ethane/ethene/ethyne with new orbital figure and `tablebox`; lone pairs in resonance make N/O sp²; `exbox` atom-by-atom assignment; sp³d/sp³d² section with new figure | fixed |
| E17 | Drago's and Bent's rules | Problem type 21 relied on rules never stated | New subsection "Limits of hybridisation: Drago's rule and Bent's rule" | fixed |
| E18 | MO theory | Conditions for combining AOs, types of MO, why bonding density builds up, why s–p mixing grows lighter, B2/C2 evidence, heteronuclear rule, period-2 table, spin-only formula (used in a problem) missing | All added: `derivbox` (ψ_A+ψ_B)²; conditions; types; s–p mixing explained from the 2s–2p gap (links ch03); H2/He2⁺/He2 `exbox`; `tablebox` Li2–Ne2; heteronuclear rule; spin-only formula; O2 species `tablebox` with lengths; `exbox` ranking O2 ions; VB vs MO comparison | fixed |
| E19 | Hydrogen bonding | Strength order and directionality missing; water vs HF puzzle unexplained | Added; `exbox` why water boils higher than HF; DNA link | fixed |
| E20 | Intermolecular forces (coordinator / polymers reviewer request) | Volume I never defined van der Waals or London (dispersion) forces, which Vol II ch01, ch02, ch07 rely on | New subsection `sec:bond-van-der-waals` with dipole–dipole, dipole–induced dipole and London forces (`defbox`), trends (halogens, noble gases, branching: pentane 36 °C vs 2,2-dimethylpropane 9.5 °C) and a misconception; section retitled "Forces between Molecules: van der Waals Forces and Hydrogen Bonding" (label unchanged) | fixed |

## Figures (all rendered at 150 dpi and checked against caption and text)

| # | Figure | Problem | Fix | Status |
|---|---|---|---|---|
| F1 | potential-energy-curve | Labels "repulsion dominates" and "bond dissociation enthalpy" crossed by the curve; bond-length arrow on the curve; right branch did not approach zero; no axes values | Computed Morse curve for H2: r0 = 74 pm, depth 436 kJ mol⁻¹, ticks, labelled zero line, leader-line labels | fixed |
| F2 | lewis-symbols-across | Be dot touching the letters | Spacing fixed; "usual bonds 1 2 3 4 3 2 1 0" row added to match the caption | fixed |
| F3 | born-haber-cycle | See C15 | Redrawn to scale | fixed |
| F4 | lattice-enthalpy-falls | Three of six bars unlabelled (NaCl, NaBr, NaI); thousands commas; headings floating; value 787 vs 788 in text | Two labelled panels (LiF 1037, NaF 923, KF 821; NaF 923, NaCl 788, NaBr 747, NaI 704), positive NCERT axis; caption corrected | fixed |
| F5 | polarisation-fajans-rules | "shared density" label over the drawing; charges and examples missing | Leader-line label; 3+ cation; Na⁺/Cl⁻ and Al³⁺ examples | fixed |
| F6 | resonance-carbonate-ion | No lone pairs; offset double-bond strokes; no curly arrows; tiny −2/3 labels | chemfig redraw with all lone pairs, formal charges, curly arrows, hybrid with −2/3 and bond order 4/3 | fixed |
| F7 | bond-order-length | Bond orders not shown | "order 1/2/3" under the bars | fixed |
| F8 | bond-dipoles-add | CO2 drawn with one double-headed arrow (not two opposing dipoles); no δ labels, lone pairs or angle; stray `\label{fig:dipole}` in the file | Two crossed-arrow dipoles in CO2; H2O with lone pairs, δ±, 104.5°, net dipole along the bisector; stray label removed | fixed |
| F9 | lone-pairs-squeeze | See C6 | Redrawn | fixed |
| F10 | five-vsepr-electron | No atoms or angles; tetrahedron hard to read | Central A, terminal atoms, wedge/dash, axial/equatorial marked, angles under each | fixed |
| F11 | head-overlap-gives | No nuclei; only s–s σ and p–p π | Four panels (s–s, s–p, p–p σ; p–p π) with nuclei and phases | fixed |
| F12 | hybridisation-orbital-redistribution | No electrons; "2p" label on a level; promotion step missing | Ground, promoted and sp³ stages with electron arrows, sp³ level between 2s and 2p | fixed |
| F13 | geometry-hybrid-orbitals | Arrows instead of orbitals; sp³ an odd 2D star | Hybrid lobes (large/small), sp, sp² with perpendicular p, sp³ in perspective, angle arcs | fixed |
| F14 | lcao-idea-adding | "subtract (out of phase)" label over an orbital; phases not shown | Phases by colour and sign, nodal plane, energy sketch | fixed |
| F15 | two-valence-mo | Column heading "N2 (B2, C2, N2)" misleading; no bond orders or magnetism | Headings "Li2 to N2 (s–p mixing)" / "O2 and F2"; bond orders and magnetism under each column | fixed |
| F16 | molecular-orbital-diagram | AO levels without electrons, 2p drawn stacked; σ*2p above the column headings; correlation lines missing to antibonding MOs | Full valence diagram with AO electrons, all correlation lines, callout and bond-order line | fixed |
| F17 | two-kinds-hydrogen | See C5; atom labels over circles in (a) | Redrawn (a) with δ± and (b) in chemfig | fixed |
| F18 | boiling-points-main | Only four points labelled | Labels at both ends; data verified (°C) | fixed |
| F19 | electron-domain-geometries | See C4 | Deleted | fixed |
| F20 | bonding-diborane-four | Bridging H labels overdrawn by the arcs; floating label; no geometry | Redrawn: terminal plane, bridging H above/below, banana bonds, 119/133 pm | fixed |
| F21 | new: lewis-co2-steps | CO2 procedure and NH4⁺ described but not drawn | New (chemfig) | fixed |
| F22 | new: ozone-resonance | Ozone used as the resonance example with no drawing | New, with curly arrows and hybrid | fixed |
| F23 | new: nh3-nf3-dipoles | Text's main dipole example undrawn | New | fixed |
| F24 | new: vsepr-shapes-lone-pairs | No drawing of any shape with lone pairs (seesaw, T, square planar ...) | New catalogue (AX2E to AX4E2) | fixed |
| F25 | new: overlap-types, ethene-ethyne-orbitals, pcl5-sf6-hybrid | Positive/negative/zero overlap, the σ/π framework of ethene and ethyne, and PCl5/SF6 described without figures | Three new figures | fixed |
| F26 | All figures | 18 of 20 figures were never cited in the text | Every figure cited where it is meant to be looked at | fixed |

## Notation

| # | Where | Problem | Fix | Status |
|---|---|---|---|---|
| N1 | Throughout | 173 em dashes; 18 "i.e./e.g."; 12 "toward" | Removed / rewritten (stylecheck 0) | fixed |
| N2 | Hybridisation | Italic `\(sp^3\)` against CLAUDE.md's upright sp\(^3\) | sp, sp\(^2\), sp\(^3\), sp\(^3\)d, sp\(^3\)d\(^2\) throughout | fixed |
| N3 | Dipole moment | μ = q × r; Vol II ch06 cites this chapter for μ = q × d | μ = q × d; 1 D = 3.336×10⁻³⁰ C m (as Vol II) | fixed |
| N4 | Thermochemistry | Δ_f H with italic f; ionisation and electron-gain enthalpy unsymbolised | Δ_fH°, Δ_iH, Δ_egH, Δ_bondH, Δ_latticeH (ch03/ch05 notation); χ for electronegativity | fixed |
| N5 | MO | N_b/N_a italic subscripts | N_\mathrm{b}, N_\mathrm{a} | fixed |
| N6 | Names | "ortho-nitrophenol", "salicylaldehyde" only | 2-nitrophenol / 4-nitrophenol and 2-hydroxybenzaldehyde first, common names alongside | fixed |
| N7 | Hard-coded references | "Chapter 3", "Section 12", "Section 24" (twice), "Section 1", "Section 4.1", "the chapter on molecular shape" | `\chref`/`\ref` throughout (ch03 sections cited by label) | fixed |
| N8 | Connection boxes | `\(-\)` used as a dash (Haber\(-\)Bosch) | Haber--Bosch; dashes removed | fixed |

## Coherence

| # | Where | Problem | Fix | Status |
|---|---|---|---|---|
| H1 | Every section | Sections began without saying why they come next | Each part opens with its motivation and the link to the previous one | fixed |
| H2 | Boxes | 12 boxes with empty titles; keyboxes used for principles | All titled; principles as `ideabox`, results as `keybox`, definitions as `defbox` | fixed |
| H3 | Tables | 9 untitled, unlabelled `center` tables | 11 labelled, cited `tablebox`es | fixed |
| H4 | "Misconceptions to retire" | Sat inside the Hydrogen Bonding section | Moved to the Synthesis section, extended (lattice enthalpy, electron geometry vs shape) | fixed |
| H5 | Summary | Empty (TODO) | 11 bold-led items and "What to carry forward" with `\chref` links | fixed |
| H6 | Ending | "Companion volumes on Thermodynamics and Equilibrium follow ..." leftover from the source book | Deleted (stale) | fixed |
| H7 | Duplication | O2-ion ladder asked twice (old 14-1/17-1) and N2⁺ twice (old 14-2/17-3) | Problem types 14 and 17 separated (homonuclear molecules vs ion ladders); duplicates replaced by B2/C2 and O2/N2 comparisons | fixed |

## Problems

| # | Where | Problem | Fix | Status |
|---|---|---|---|---|
| P1 | All 23 problem types | No `\tell` or `\trap`; 17 used bare "JEE"; 6 out of difficulty order | Tell, Method and Trap written for each; levels decided (NEET / JEE Main / JEE Advanced), reordered, `prob:` labels renumbered | fixed |
| P2 | New problems | Lattice type had no calculation; formal charge type's "JEE Advanced" was a count; VSEPR's "JEE Advanced" (OF2) was routine; diborane type had no hard item | Added KCl Born–Haber (717), N2O major contributor, XeO3/XeOF4 shapes, B2H6 hybridisation and coplanar atoms, CuCl vs NaCl, Al2Cl6 coordinate bonds and hybridisation, B2 paramagnetism, PCl3F2 polarity | fixed |
| P3 | Practice problems | Ten fragments ("Shapes (VSEPR).", "Carbon hybridisation.") | 14 full graded questions with full answers in the same order (two numerical: HBr % ionic 11.7%, bond orders) | fixed |
| P4 | Challenge problems | Bold run-in paragraphs, not boxes; one duplicated a practice answer | Four `challengebox`es with `\challengeans` (BeCl2/H2O with μ_OH; Be2 and C2; HF vs HCl vs water; MgO Born–Haber argument) | fixed |

## Items for the owner

| # | Where | Issue | Recommendation | Status |
|---|---|---|---|---|
| O1 | ch05 thermodynamics, problem using O=O 499 and O–H 463 kJ mol⁻¹ | This chapter uses NCERT's O=O 498 and mean O–H 464.5 | Change ch05 to 498 and 464.5 (or keep, since the data are given in the problem) | fixed (already resolved: ch05 table and examples use O=O 498, O-H 464.5) |
| O2 | Vol II ch05, "C–H about 413" | This chapter and ch05 use 414 | Harmless ("about"); align to 414 when ch05 of Vol II is next edited | fixed (already resolved: Vol II ch05 uses mean C-H 414; the remaining "about 413" are the secondary C-H bond-dissociation enthalpy, deliberately distinct, consistent with Vol II ch03 423/413/400) |
| O3 | MO labels | Figures write σ2p_z on one line (NCERT style) to keep text ≥ 6.5 pt; the text uses σ_{2p_z} subscripts | Keep both; it is the same notation at two sizes | fixed (recommendation applied: kept both, same notation at two sizes; no change) |
| O4 | London forces | Now defined in `sec:bond-van-der-waals` | Added `\chref{ch:bonding}, Section~\ref{sec:bond-van-der-waals}` at the first London-force mention in Vol II ch01 (homologous series), ch02 (chain isomers) and ch07 (alcohol boiling points); Vol I ch08 and Vol IV ch05 already cite it | fixed |

## Class-10-ready enrichment of the whole main text (2026-12-09)

Same brief as ch01 (see reviews/vol1-ch01.md). Three writers (foundations and ionic; covalent and bond
parameters; VSEPR to intermolecular forces). All existing content, labels and numbers kept; every new number
recomputed in Python.

| # | where | change | status |
|---|---|---|---|
| D1 | foundations, ionic | Coulomb energy toolkit; Figure bond-h2-four-interactions; energy-curve walk-through; Lewis symbols and why core electrons stay out; gas-phase transfer always uphill; Born–Haber step by step with method box (MgO run backwards, why not NaCl2); +788 convention glossed; Madelung beyond box; Figure bond-nacl-layer-cleave; Fajans' rules from charge/radius | fixed |
| D2 | covalent, bond parameters | Lewis method with every step justified, gallery Figure bond-lewis-gallery; formal charge (N2O skeleton); resonance with three arguments against "flipping"; octet exceptions subsection (Figure bond-octet-exception-lewis); each bond parameter with a why and an example; component-vector toolkit for dipoles | fixed |
| D3 | VSEPR to forces | Why lone pairs push harder; 109.47° from a cube (Figure bond-tetrahedral-cube); overlap meaning (Figure bond-overlap-distance); why hybridisation was invented and its limits; MO reading and bond-order method boxes, s–p mixing in four steps, NO family; hydrogen-bond consequences; CO2 described by every model | fixed |
| D4 | correctness | VSEPR method box contradicted itself on terminal O and S; replaced by a rule tested on 28 species. MO diagram figure wrote italic N_b, N_a; now upright as in the text | fixed |
| D5 | every section | Check-your-understanding box | fixed |
