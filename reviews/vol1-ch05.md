# Review log: Volume I, Chapter 5 (Thermodynamics)

File: `chapters/vol1/ch05-thermodynamics.tex`, figures `figures/vol1/thermo_*.tex`. Review and upgrade pass, 2026-12-06.
Source checked against `sources/Physical_Chemistry_source/physchem.md` ("# Thermodynamics"): the conversion was faithful;
every section, worked example and problem of the source is kept (duplicated or wrong problems were replaced, see Problems).

Census row before: defbox 0, keybox 15, ideabox 3, methodbox 0, tablebox 0, derivbox 0, exbox 0, archetype 26, beyondbox 1,
misconception 4, remarkbox 0, motivbox 0, figures 11 floats (13 captions), words 7204.
After: defbox 9, keybox 23, ideabox 3, methodbox 1, tablebox 5, derivbox 10, exbox 17, archetype 26, beyondbox 0,
misconception 12, remarkbox 2, motivbox 1, figures 14, words 16004.
Gate: `python3 tools/qualitygate.py chapters/vol1/ch05-thermodynamics.tex` PASS; single-chapter build 0 errors, 0 overfull
boxes (was one of 28 pt), no missing glyphs; stylecheck 0 issues. Every number recomputed in Python (standard library).
Every figure rendered at 150 dpi and inspected after each change.

## Correctness

| # | where | problem | fix | status |
|---|---|---|---|---|
| 1 | Problem 9.2 (neutralisation of HF) | Asked "why is HF neutralisation *less* exothermic than −57.1", then said in the solution that HF is an exception where it is *more* exothermic: false premise, self-contradicting solution. HF actually releases about −68 kJ mol⁻¹ | Replaced by ethanoic acid (ΔneutH −55.2 → ΔionH = +1.9 kJ mol⁻¹); HF exception and its reason (hydration of F⁻) moved to the Trap | fixed |
| 2 | Family of enthalpies, "Lattice enthalpy" | Defined as *forming* the solid from gaseous ions, but problem 11.1 uses +788 (separation) with ΔsolH = ΔlatticeH + ΔhydH: inconsistent sign | Defined as NCERT does (separation, positive, +788 for NaCl); the opposite direction used in ch04's Born–Haber cycle named explicitly | fixed |
| 3 | Gibbs derivation | "The left side [−TΔS_univ] is *defined* as ΔG": logically backwards (G = H − TS is the definition; ΔG = −TΔS_univ is the result) | Derivbox rewritten: define G, derive ΔG = ΔH − TΔS at constant T, then prove ΔG_sys = −TΔS_univ | fixed |
| 4 | Problem 3.1 | 9 L atm × 101.3 = −911.7 J (arithmetic) | −912 J | fixed |
| 5 | Problem 3.2 | −11 488 J | −11 486 J (2·8.314·300·ln 10) | fixed |
| 6 | Limestone example | "about 833 °C" for 1106 K | 1105.6 K = 832 °C | fixed |
| 7 | Problem 15.2 (CH₄ combustion from bond enthalpies) | O=O 499 (book table now 498, NCERT) and products written without states (bond enthalpies apply to gases) | H₂O(g) shown; O=O 498 → −798 kJ mol⁻¹ (measured −802) | fixed |
| 8 | Practice 7 | Question text spilled into the answer ("Use Hess's law:" with the data in the answer list) | Question rewritten (SO₂/SO₃ data, ΔfH(SO₃) = −396) | fixed |
| 9 | Practice 3 answer | "ΔH is *less* than ΔU" for Δn_g = −2 (ambiguous for negative numbers) | "more negative than ΔU" with reason | fixed |
| 10 | Beyond box (ATP, blast furnace) | "Industry does the same trick *in reverse*": not a reversal | Reworded as the same coupling idea (C → CO, large ΔS); box made a remarkbox | fixed |
| 11 | Misconception "negative ΔH" | "ice melting above 0 °C" mixed K and °C in one passage | 273 K | fixed |

## Explanation and foundations

| # | where | problem | fix | status |
|---|---|---|---|---|
| 1 | Opening | No hook or "What this chapter does" motivbox; chapter began with a terse definition | Opening hook (petrol, cold pack, rust) and motivbox linking ch04, ch06, ch07, ch08 and Vol II ch05 | fixed |
| 2 | State functions | "State" and state variables never defined; pV = nRT used without introduction (gases chapter comes later) | Paragraph defining state and state variables; pV = nRT and R introduced with a forward link to ch:gases | fixed |
| 3 | Reversible process | Defined abstractly | Sand-grain piston picture, defbox, and why reversible paths matter (only there are p, T defined; maximum work) | fixed |
| 4 | Internal energy of an ideal gas | "ΔU = 0 for isothermal ideal gas" used repeatedly without reason | Keybox with the molecular reason (no intermolecular forces) | fixed |
| 5 | w = −p_ext ΔV | Stated, not derived | Derivbox from force × distance with new piston figure; unit conversions keybox; exbox; misconception (external, not gas pressure) | fixed |
| 6 | Reversible isothermal work | Integral given with no picture | Derivbox: strips under the isotherm, integral, Boyle form, note for students without integration; to-scale exbox comparing reversible (−1.72 kJ) and one-step (−1.24 kJ) work | fixed |
| 7 | Sign convention | Stated as a list plus a misconception about older books; physics book difference not mentioned | One keybox "Sign convention used throughout this book (IUPAC)"; one remarkbox on the physics convention (Q = ΔU + W, W = −w); misconception about mixing them; first-law exbox | fixed |
| 8 | q_p = ΔH and ΔH = ΔU + Δn_gRT | Derivations run together in prose | Two derivboxes; estimate showing pΔV for liquids is ~2 J; exbox (CO and CH₄, ΔU = −885.3); misconception on counting gases only | fixed |
| 9 | Adiabatic relations | pV^γ = const and γ used in problem types 12, 20, 25 but never in the text | New subsection "Reversible adiabatic change" with derivbox (TV^{γ−1}, pV^γ, w = nC_VΔT), keybox, and the isotherm/adiabat figure moved out of the problem box into the text | fixed |
| 10 | Heat capacity | C_V, C_p values and γ for mono/diatomic gases missing from text | Keybox (stated without proof, from kinetic theory); ΔU = nC_VΔT, ΔH = nC_pΔT; exbox | fixed |
| 11 | Calorimetry | Worked example gave only q, not a molar ΔU or ΔH; no constant-pressure example | Bomb exbox (glucose: ΔcU = ΔcH = −2810 kJ mol⁻¹); coffee-cup neutralisation exbox (−56.8 kJ mol⁻¹); sign q_reaction = −CΔT stated | fixed |
| 12 | Thermochemical equations | Conventions (per mole of reaction, reversing, scaling, fractional coefficients) not stated | Listed with reasons | fixed |
| 13 | Formation enthalpies | No data table; why elements are zero only asserted | Tablebox of 16 ΔfH° values; "sea-level" baseline explanation; diamond ≠ 0 | fixed |
| 14 | Bond enthalpies | No table; no worked example; limits only half stated | Tablebox of mean bond enthalpies; exbox (ethene hydrogenation −128 vs measured −137); three limits stated | fixed |
| 15 | Family of enthalpies | Combustion and neutralisation (used by problem types 9, 10) not defined; atomisation ambiguous | Combustion, neutralisation (why constant 57.1), atomisation (per mole of what, NCERT), ΔsubH = ΔfusH + ΔvapH, NaCl dissolution numbers | fixed |
| 16 | Kirchhoff's equation | Used by problem type 13, absent from text | New subsection with the cycle argument, keybox, NH₃ example | fixed |
| 17 | Hess's law | Worked example as a bare subsection; no method | Methodbox; two exboxes (CO; ΔfH(CH₄) from combustion data); misconception on scaling | fixed |
| 18 | Spontaneity | Why a fall in energy is not the criterion not argued | Paragraph with mixing (ΔH = 0), melting, NH₄NO₃ | fixed |
| 19 | Entropy | S = k ln W only in a caption; ΔS = q_rev/T stated in one line with no reason | Defbox with Boltzmann's equation (k_B = R/N_A); new subsection explaining why q, why rev, why 1/T; derivbox for the three standard cases; exbox (fusion 22.0, vaporisation 109) | fixed |
| 20 | Third law | Used in problem type 19, never stated in text | New subsection, keybox, S° tablebox, ΔrS° keybox, exbox (NH₃ −198.7, CaCO₃ +160.6) | fixed |
| 21 | ΔS_surr = −ΔH/T | Asserted | Justified (surroundings as a large reservoir, heat effectively reversible); freezing exbox at 263 and 283 K; misconception that system entropy must rise | fixed |
| 22 | Gibbs energy | No worked example of ΔG; "free" energy and maximum useful work (needed for problem 22.3, fuel cell) absent | Exbox NH₃ ΔG° = −33.0 kJ; paragraph on −ΔG as maximum non-expansion work (stated without proof) linking to −nFE° | fixed |
| 23 | ΔfG° | Used in problems 16.3 and 22.3, never defined | New subsection | fixed |
| 24 | ΔG° = −RT ln K | Stated as a bridge with no derivation; Q undefined | Q and K introduced (forward link ch:equilibrium); derivbox from dG = V dp − S dT to G = G° + RT ln p, ΔG = ΔG° + RT ln Q, ΔG° = −RT ln K; tablebox ΔG° vs K; exbox K(NH₃) = 6.1 × 10⁵; misconception ΔG° vs ΔG | fixed |
| 25 | Limits | Limits of thermodynamics (no rates, mechanisms) not stated | Closing paragraph; kinetic barrier named in the enthalpy-diagram caption; T_c assumes ΔH, ΔS constant | fixed |
| 26 | "Entropy is disorder" misconception | Example (salt dissolving) supported rather than corrected the slogan | Example of ion hydration with negative ΔS | fixed |

## Figures

| # | where | problem | fix | status |
|---|---|---|---|---|
| 1 | fig:thermo-three-kinds-system | Crossed arrows unlabelled (an asterisk-like cross over the closed lid, a bare red X for the isolated vessel); needed \figinput for a `#` macro | Redrawn: "no matter", "no heat" labels, insulating wall labelled; now cached with \tikzfig | fixed |
| 2 | fig:thermo-state-versus-path | Capital P axis; only path 1's area shaded though the caption compares both areas; path 2 arrowhead hidden under B; labels in \scriptsize (below 6.5 pt floor) | Redrawn: p axis, both areas (dark = path 1, dark + light = path 2), states labelled (p,V), mid-path arrows, leg labels for constant V/constant p | fixed |
| 3 | fig:thermo-pressure-volume-work | Capital P; "reversible (max work)" label overlapping the curve; schematic only | Redrawn to scale for 1.00 mol, 298 K, 10 → 20 L with tick values, p_ext = p₂ line, both work areas labelled with their values (1.24, 1.72 kJ) matching the new exbox | fixed |
| 4 | fig:thermo-piston-work (new) | Text derived nothing from a picture of the piston | New figure: cylinder, piston area A, p_ext arrows, Δx, ΔV = AΔx, w = −p_extΔV | fixed |
| 5 | fig:thermo-enthalpy-profiles-exothermic | "reactants"/"products" labels overlapping the curves; double-headed ΔH arrows (no direction); hump implied to be thermodynamic | Redrawn as level diagrams with dashed barrier, single arrow from reactants to products, labels clear, an example reaction under each panel; caption says the barrier governs rate, not ΔH | fixed |
| 6 | fig:thermo-bomb-calorimeter-sample | Labels floated with no leader lines ("stirrer" and "ignition wires" pointed at nothing; "sample + O₂" beside the jacket); no lid on bomb; \scriptsize text | Redrawn with leaders to every part: stirrer, ignition wires, thermometer, water, steel bomb, insulated jacket, sample cup, ignition coil, excess oxygen | fixed |
| 7 | fig:thermo-reaction-enthalpy-routed | Axis "H / kJ" without mol⁻¹ and no tick values; \scriptsize labels; "+74.8" crowded the level line; orange arrow started on the CH₄ label | Ticks 0, −500, −1000; units kJ mol⁻¹; labels \small and moved; Δ_rH° subscript upright | fixed |
| 8 | fig:thermo-hess-s-law | Arrows drawn through the "CO(g) + ½O₂(g)" label and the "ΔH₁ = −393.5" label; not to scale | Redrawn to scale, labels left of the levels and right of the arrows, ΔH₂ labelled | fixed |
| 9 | fig:thermo-spontaneous-processes-have | "Gases mix" panel showed the gases still separated by a partition (the opposite of the label); em dash in the figure text | Before → after panels; em dash removed; ball shown as the book's particle | fixed |
| 10 | fig:thermo-matter-spreads-out | Wrong: the box labelled "all left" had all four dots on the right, and "all right" on the left; top dot outside its box; bar value "6" overlapping "even split" | Redrawn: each box labelled "n left, 4−n right" with dots in the correct half, bars labelled W, total 16 stated | fixed |
| 11 | fig:thermo-molar-entropy-water | Data checked (41 → 63 → 86.5 → 195.5 J K⁻¹ mol⁻¹; jumps 22 and 109, ratio 4.95); only \scriptsize labels and ΔS_fus written with \text subscript | Labels \small, Δ_fusS / Δ_vapS notation, axis S_m | fixed |
| 12 | fig:thermo-four-spontaneity-regimes | Audited: correct and legible | none needed; caption em dash removed | fixed |
| 13 | fig:thermo-gibbs-energy-versus | Both mixed-case lines crossed zero at the same point labelled one T_c (misleading: each reaction has its own); spontaneous region not marked; legend \scriptsize | Redrawn: separate crossovers T_c and T_c′, ΔG < 0 region shaded and labelled, legend \small; moved from a problem box into the text section on crossover | fixed |
| 14 | fig:thermo-reversible-expansion-between | Capital P; caption spoke of areas but none drawn; shared start point unmarked | Areas shaded (dark adiabatic, light isothermal only), start (V₁,p₁) marked, curves labelled with their equations; moved into the text | fixed |

## Notation

| # | where | problem | fix | status |
|---|---|---|---|---|
| 1 | Whole chapter, figures and problems | Capital P for pressure (P_ext, PV, PΔV, P–V diagram) | Lower-case p everywhere, p_\mathrm{ext} | fixed |
| 2 | Whole chapter | Δ_r H, Δ_f H, Δ_c H with italic subscripts; \text{} subscripts (ext, rev, sys, trans) | \Delta_\mathrm{r}H^\circ etc.; \mathrm subscripts; Δ_trs for transitions, Δ_a, Δ_fus, Δ_vap, Δ_sub, Δ_sol, Δ_hyd, Δ_lattice, Δ_neut, Δ_ion | fixed |
| 3 | Units | J K⁻¹ mol⁻¹ and J mol⁻¹ K⁻¹ both used | J K⁻¹ mol⁻¹ throughout the chapter | fixed |
| 4 | Entropy | Boltzmann constant written k | k_\mathrm{B} | fixed |
| 5 | Internal energy | "Some books write E" not said | Said once | fixed |
| 6 | q_v vs q_V | Mixed | q_V, C_V | fixed |
| 7 | Whole chapter | Em dashes (about 60), "e.g.", "toward" | Removed (stylecheck 0) | fixed |
| 8 | Sign convention | Stated in two places with slightly different words | One keybox, referred to thereafter | fixed |

## Coherence

| # | where | problem | fix | status |
|---|---|---|---|---|
| 1 | Section openings | Most sections began without saying why they come next | Each part opens with its reason and the previous part leads into it | fixed |
| 2 | Boxes | 19 keybox/ideabox/beyondbox with empty titles | All titled; definitions became defboxes, derivations derivboxes | fixed |
| 3 | "Worked example" paragraphs | Five bold "Worked example." paragraphs | All exboxes, labelled | fixed |
| 4 | Four-case table | Untitled, unlabelled tabular | Tablebox with examples for each row, cited | fixed |
| 5 | Problem type 7 | A `connection` box nested inside an archetype (boxes must not nest) and duplicating the summary | Removed; its content is in "What to carry forward" | fixed |
| 6 | Figures inside problem boxes | Two figures (isotherm/adiabat, ΔG vs T) appeared only inside archetypes though the text needed them | Moved into the text where the ideas are introduced; archetypes cite them | fixed |
| 7 | Summary | Empty (TODO) | 11 bold-led items and "What to carry forward" with \chref links (ch04, ch06, ch07, ch08, Vol II ch05, ch06) | fixed |
| 8 | Cross-chapter consistency | Checked lattice enthalpy (ch04: ±788), Born–Haber, bond enthalpy definition (ch04), ΔG° = −RT ln K and ΔG = ΔG° + RT ln Q (ch06), −nFE° (ch07) | Consistent; lattice sign convention reconciled (Correctness 2) | fixed |
| 9 | Cross-references | Only \chref used for other chapters (their section labels may change in parallel reviews) | none needed | fixed |

## Problems

| # | where | problem | fix | status |
|---|---|---|---|---|
| 1 | All 26 problem types | No Tell or Trap anywhere | Tell and Trap written for each | fixed |
| 2 | Levels | 17 bare "JEE" levels; levels out of order in types 4, 6, 7, 9, 10, 13, 15 | Each decided honestly (JEE Main or Advanced), problems reordered NEET → JEE Main → JEE Advanced, prob: labels renumbered (no references to them existed) | fixed |
| 3 | Duplicates | Free expansion asked three times (3.3, 4.3, 20.3); ΔS of 2 mol gas 10 → 100 dm³ twice (17.1, 21.1); ΔfusS of ice twice (17.2, 21.3); A − BT identification twice (23.3, 26.1); Hess 16.1 identical to the text example | Replaced by new problems: 3.3 (rev vs constant-p vs vacuum, with the 0.499 bar limit), 20.3 (final T of reversible vs irreversible adiabatic expansion: 119 K vs 192 K), 21.3 (ice 273 K → water 373 K, 45.5 J K⁻¹), 21.2 (vaporisation of 2 mol, 218 J K⁻¹), 23.3 (N₂O₄ K at 298 and 400 K: 0.14, 52), 16.1 (graphite → diamond from combustion, +1.9) | fixed |
| 4 | Problem 5.3, 19.3 | Qualitative restatements ("which delivers more work"; "why can 0 K not be reached", beyond syllabus) | 5.3 quantitative reversible vs one-step compression (+1.73 vs +2.49 kJ); 19.3 ΔrS° from S° table (−326.7) | fixed |
| 5 | New problems | Types 2 and 9 lacked a harder problem; 16.2 (graphite/diamond ΔG) lacked a reason for high pressure | 2.3 (find q), 9.2 (H₂SO₄: per mole of water), 16.2 ethanol ΔfH (−277.4), 16.3 extended with dG = V dp argument | fixed |
| 6 | Practice problems | 10, one broken (No. 7), mostly qualitative | 14, graded, with four new numerical ones (reversible compression, bomb calorimeter for graphite, CaCO₃ T_c = 1110 K from tables, K from ΔG°); all answers recomputed | fixed |
| 7 | Problem 8.2 | Rounded ΔfH data (−400, −300, −1300) presented as real | Marked "rounded values" | fixed |
| 8 | Problem 26.2 (MgO + C) | 2480 K treated literally although Mg boils at 1363 K | Note that the estimate gives only the order of magnitude | fixed |

## Class-10-ready enrichment of the whole main text (2026-12-09)

Same brief as ch01 (see there). Two writers (foundations to calorimetry; thermochemistry to Gibbs energy). All
existing content, labels and numbers kept; every new number recomputed in Python.

| # | where | change | status |
|---|---|---|---|
| T1 | foundations, first law | State versus path analogies, Δ toolkit, examples on choosing and classifying systems; U pictured molecularly; sign-convention Figure thermo-sign-convention; two-routes, compression, two-stage expansion and pump examples; pV-is-energy and area/ln toolkits; Table thermo-special-processes | fixed |
| T2 | enthalpy, calorimetry | Why enthalpy is invented (zinc and acid), ΔH = ΔU + Δn_g RT in steps, ammonia example; heat-capacity examples (mixing, N2, adiabatic); coffee-cup Figure thermo-coffee-cup-calorimeter, calibration, calorimetry method, NH4NO3 dissolution example | fixed |
| T3 | thermochemistry, Hess | Seven enthalpy families as labelled topics; bond-enthalpy ladder Figure thermo-bond-ladder-hcl, HCl and methane examples (gases-only limit); Hess derivation and graphite-to-diamond example | fixed |
| T4 | entropy, Gibbs | Counting toolkit with 10 particles, energy-quanta example (why heat flows hot to cold), why S uses ln W, R ln 2 by counting and by q/T; fuel cell, four-case sorting, ammonia crossover (464 K), ΔfG°(NH3) examples | fixed |
| T5 | correctness | Table thermo-dg-k: K at ΔG° = -10 kJ/mol is 57 (56.6), not 56; now matches ch06 | fixed |
| T6 | integration | Two natural-log toolkits overlapped; the second trimmed to the products-into-sums rule with a pointer to the first | fixed |
| T7 | every section | Check-your-understanding box (4 items) | fixed |
