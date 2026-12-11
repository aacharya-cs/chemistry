# Review log: Volume I, Chapter 8, States of Matter: Gases and Liquids

File: `chapters/vol1/ch08-gases-liquids.tex`; figures `figures/vol1/gas_*.tex`. Review and upgrade pass 2026-12-06.

Census row (`tools/census.py`), before → after:

| | defbox | keybox | ideabox | tablebox | derivbox | exbox | archetype | beyondbox | misconception | remarkbox | motivbox | figures | words |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| before | 0 | 2 | 1 | 0 | 0 | 0 | 15 | 1 | 0 | 0 | 0 | 9 | 3931 |
| after | 4 | 11 | 1 | 5 | 10 | 19 | 15 | 1 | 9 | 2 | 1 | 12 | 15509 |

Problems: 74 (15 types, all with Tell/Method/Trap, levels in order); practice 8 → 15 with 15 answers.
Gate: `python3 tools/qualitygate.py chapters/vol1/ch08-gases-liquids.tex` PASS after a fresh build (0 errors, 0 overfull).
All numbers recomputed in Python (standard library); vdW curves, Maxwell construction and Z(p) computed numerically.

## Correctness

| # | where | problem | fix | status |
|---|---|---|---|---|
| C1 | prob 2-1, 2-3, 3-1, 3-3, 12-2; practice 3 | Used the 1 atm / 22.4 L convention for "STP" data (22.4 L → 1 mol; 2 mol → 44.8 L; 1.96 g/L → 44; 0.717 g/L → methane; Z for 22.4 L; 0.09 g/L → H2) | Recast at STP = 273.15 K, 1 bar, 22.7 L mol⁻¹: 22.7 L → 1.00 mol; 2 mol → 45.4 L (44.8 L at 1 atm noted); 1.94 g/L → 44.0; 0.706 g/L → 16.0; Z problem rewritten (20.0 L at STP → Z = 0.88); 0.0888 g/L → 2.02 | fixed |
| C2 | §Avogadro | No statement of the STP convention | Added STP = 273.15 K, 1 bar, 22.711 L mol⁻¹, SATP 24.8 L, one sentence that older books use 22.4 L at 1 atm; ex. 8.8 g CO2 → 4.54 L (4.48 L old) | fixed |
| C3 | §vdW (old text) | Pressure-correction argument wrong ("each of the ~n/V pairs contributes") | Rewritten: deficit ∝ (pull per striking molecule ∝ n/V) × (number striking ∝ n/V) | fixed |
| C4 | arch "Limiting forms" method | "At low pressure the attraction term dominates: Z ≈ 1 − a/VRT" is wrong: as p→0 every gas is ideal; the initial sign is set by T vs T_B | Derived Z ≈ 1 + (b − a/RT)p/RT; moderate-pressure (b neglected) and very-high-pressure (a neglected) limits stated correctly; trap added | fixed |
| C5 | prob 14-1 | Applied Z = 1 + pb/RT at 10 atm to an unnamed gas without justification (attraction not negligible at 300 K for most gases) | Reworded "a gas whose attraction term can be neglected"; answer 1.016 rechecked | fixed |
| C6 | arch "Mean free path" | Collision-frequency symbol Z₁ clashed with compressibility factor Z; n* notation undefined | z for collision frequency, N/V for number density; λ = k_BT/(√2πd²p) derived in text | fixed |
| C7 | prob 9-2 (old) | Asked only about collision frequency at constant V; students commonly also claim λ rises with T | Now asks both: λ unchanged at fixed V, z doubles; trap states it | fixed |
| C8 | old Maxwell figure | T₂ curve area 3% larger than T₁ (coefficients 7.07 and 1.85 not normalised), contradicting the caption's "area fixed" | Redrawn from the exact f(u) for N2 at 300 and 1000 K (equal areas) | fixed |
| C9 | old Graham figure | White ring drawn at 61.6% of the gap, text says 59% | Ring at the computed 59.4% (√(36.5/17)/(1+√(36.5/17))) | fixed |
| C10 | §critical constants | Text implied the vdW T_c agrees with experiment as a success of the model | Explained that a, b are usually fitted to T_c, p_c, so the honest test is V_c (CO2: 0.128 vs 0.094 L mol⁻¹) and Z_c (0.375 vs 0.27); table of real Z_c added | fixed |
| C11 | diver box | 0.79 × 4 atm; "4 atm at 30 m" unexplained | 1 atm per 10 m sea water (3.9 atm computed), x(N2) = 0.78, ≈ 3 atm; added solubility ∝ partial pressure | fixed |
| C12 | §Graham | Diffusion presented as exactly obeying Graham's law; pressure dependence missing | Effusion exact, diffusion approximate; r ∝ (p/√M) stated; ring position caveat | fixed |
| C13 | Graham problem 6-2 | M = 16.3 given with no comment | Noted as methane (16) within data precision | fixed |
| C14 | ex. O2 cylinder (new) | Ideal estimate at 150 bar | States that Z < 1 (vdW Z ≈ 0.90) so the true mass is several per cent higher | fixed |
| C15 | Opening / syllabus | "Retained in the JEE Advanced syllabus" only | Syllabus note: dropped from NCERT (2023) and JEE Main/NEET chemistry (2024), still in JEE Advanced; gas laws examined in physics; levels mark difficulty | fixed (owner may verify wording, see O2) |

## Explanation and foundations

| # | where | problem | fix | status |
|---|---|---|---|---|
| E1 | whole chapter | No intermolecular forces anywhere in Vol I (ch04 covers only H-bonding), yet real gases and liquids rest on them | New section "Why Matter Has States": dispersion, dipole–dipole, dipole–induced dipole, H-bond (link to ch:bonding), distance dependence, repulsion; thermal energy vs attraction (RT ≈ 2.5 kJ mol⁻¹) | fixed |
| E2 | §gas laws | Four laws as a bare list; no pressure units, barometer, isotherm/isobar/isochore | Subsection on p, V, T with pressure-unit table; each law with motivation, keybox, molecular picture, worked example (Boyle, Charles, Gay-Lussac, Avogadro) | fixed |
| E3 | combined gas law / ideal gas equation | Stated, not derived; R values unexplained | derivbox chaining the laws via a two-step path; R computed from the STP molar volume; table of R in five unit systems | fixed |
| E4 | Dalton | One sentence | Keybox, derivation from pV = nRT, aqueous tension, two worked examples, misconception (mass vs mole fraction) | fixed |
| E5 | kinetic theory | Postulates in one sentence; pV = ⅓mNū² asserted, not derived | Postulates enumerated with justifications; full 7-step derivbox (consistent with physics vol2 ch05, u for v) | fixed |
| E6 | KE and T | ½M₁u₁² = ½M₂u₂² used before justified | derivbox E_k = 3/2 k_BT from comparing kinetic and ideal equations; ideabox; U = 3/2 nRT link to ch:thermo | fixed |
| E7 | gas laws from KMT | Missing (owner asked for it) | derivbox: Boyle, Charles, Gay-Lussac, Avogadro (heavy hits harder, less often), Dalton, ideal gas law from kinetic theory | fixed |
| E8 | speeds | u_avg and u_mp "by averaging in different ways"; Maxwell formula absent | Maxwell–Boltzmann keybox with physical reading of u² and Boltzmann factors; derivbox: u_mp by differentiation, u_avg stated (integral), ratio √2:√(8/π):√3 = 1:1.128:1.225; why the order | fixed |
| E9 | Graham | Derived only from equal KE, placed before kinetic theory with a forward reference | Moved after kinetic theory; derivbox from rate ∝ (N/V)u; diffusion vs effusion defined; keybox; time ∝ √M | fixed |
| E10 | mean free path | Used in problems but never taught | New subsection with collision-cylinder argument, formulae, worked example (N2: λ = 6.8×10⁻⁸ m, z = 7.0×10⁹ s⁻¹) | fixed |
| E11 | real gases | Z and vdW in one paragraph | Z as V_real/V_ideal; derivbox for both vdW corrections incl. excluded volume b = 4N_A·(4/3)πr³; table of a, b; units; worked example (CO2 at 0.5 L: 49.9 vs 40.0 bar, Z = 0.80) | fixed |
| E12 | Boyle temperature | T_B = a/Rb asserted | derivbox Z ≈ 1 + (b − a/RT)p/RT; three temperature regimes; new figure; worked example (N2 426 K vdW vs 327 K measured; H2 112 K) | fixed |
| E13 | critical constants | T_c, p_c, V_c stated without derivation | derivbox via the triple root of the vdW cubic; Z_c = 3/8; T_B/T_c = 27/8; measured-constants table; worked example; gas/vapour/supercritical language; liquefaction remark (Joule–Thomson, Linde) | fixed |
| E14 | liquids | One paragraph for vapour pressure, surface tension, viscosity | Three subsections: vapour pressure as dynamic equilibrium (why independent of amount), boiling vs evaporation, normal vs standard b.p.; surface tension (molecular picture, units, capillarity, meniscus); viscosity (laminar flow, F = ηA du/dz, units, T-dependence, gases opposite); table of four liquids; Clausius–Clapeyron as beyondbox | fixed |
| E15 | limits | Model limits not stated | Limits of ideal gas (low p, high T), KMT postulates 1 and 3, vdW (constants not constant, loop, Z_c), Graham for diffusion | fixed |
| E16 | misconceptions | 0 | 9: intra- vs intermolecular, Celsius in ratios, mass vs mole fraction, heavier ≠ more KE / not all same speed, three speeds not interchangeable, rate vs time, meaning of Z, above T_c, boiling point not fixed | fixed |

## Figures (audited at 150 dpi)

| # | figure | problem | fix | status |
|---|---|---|---|---|
| F1 | gas-boyle-s-law | Capital P on axes; T₁/T₂/T₃ labels sat on the curves and overlapped (T₂ illegible); panel (b) lines unlabelled; "slope = nRT" ambiguous | Lower-case p, axis names; labels placed beside each curve; (b) lines labelled; "slope of each line = nRT"; panel titles (a)/(b) | fixed |
| F2 | gas-charles-s-law | Lines unlabelled though caption speaks of different pressures; "all lines meet" annotation crossed by dashed lines; solid lines clipped at top | Lines labelled p₁<p₂<p₃ (steepest = lowest p, explained), annotation moved clear, lines end inside the axes, axis names | fixed |
| F3 | gas-dalton-s-law | Capital P; equal V and T not shown | p_A, p_B, p_total; "same volume V, same temperature T"; x_A = 6/9 shown | fixed |
| F4 | gas-graham-s-law | Ring at 61.6% vs 59%; plugs not identified as cotton | Ring at 59.4%, plugs labelled, dotted guide | fixed |
| F5 | gas-kinetic-picture-pressure | Did not show the geometry the derivation needs (no l, u_x, round trip); "−mu" label overlapped a molecule arrow | Redrawn: (a) cube of edge l with u, u_x and the shaded wall l²; (b) elastic hit from above, momentum ±mu_x, 2mu_x per hit, time 2l/u_x; labels moved clear after first render showed overlaps; used "momentum" not p (pressure) | fixed |
| F6 | gas-maxwell-boltzmann-distribution | Unequal areas (C8); no axis units; only u_mp(T₁) marked though text gives three speeds; no comparison of gases | Redrawn from f(u): (a) N2 at 300 and 1000 K, axes in m s⁻¹ and 10⁻³ s m⁻¹, u_mp, u_avg, u_rms marked with leaders; (b) O2 vs He at 300 K | fixed |
| F7 | gas-compressibility-factor-versus | Hand-drawn; N2 and CO2 lumped as one curve (CO2 dips far deeper); no scale, no temperature | Computed from vdW at 320 K for H2, N2, CH4, CO2 (He ≈ H2 noted), labelled axes with ticks; N2 label moved off the CH4 curve after render; CO2 resampled at 1 bar near its near-critical minimum (the sharp minimum is real vdW behaviour 5% above T_c) | fixed |
| F8 | gas-boyle-temperature (new) | No figure for T_B | Computed vdW Z(p) for N2 at 200 K, T_B (426 K), 1000 K, zoomed to 0–150 bar so the flat start is visible; first build showed a placeholder-substitution error (coordinates printed as text), regenerated and re-rendered | fixed |
| F9 | gas-isotherms-real-gas | Closing the dome path drew a spurious horizontal dashed line at p_r = 0.38 that looked like a plateau and ran through "liquid + vapour"; "liquid" label misplaced; no "gas"/"vapour" labels; isotherm temperatures unknown (legend only); plateau joined the liquid branch at the wrong volume | Recomputed: vdW reduced isotherms 0.85–1.2 T_c with Maxwell equal-area plateaus (0.85: 0.504 from V 0.553–3.128, etc.), dome from 21 temperatures, dome outline drawn open (no closing line), dotted vdW loop at 0.90 T_c, every isotherm labelled at its end with fanned leaders, regions liquid / liquid + vapour / vapour / gas labelled | fixed |
| F10 | gas-vapour-pressure-versus | "water" label crossed by its curve and the 100 °C guide; ethanol label far from its curve; boiling points not marked; "external pressure" label touching ether curve | Labels beside their curves, dots at the 760 mmHg crossings, 34.6 and 78.3 as extra ticks, "1 atm (760 mmHg)" at the right end; data checked against vp.txt | fixed |
| F11 | gas-intermolecular-forces (new) | Text on intermolecular forces needs a picture | Three panels (dispersion, dipole–dipole, dipole–induced dipole) with δ± orientations checked; first render had nucleus dots overlapping δ+ and H–Cl labels colliding, redrawn | fixed |
| F12 | gas-surface-tension-viscosity (new) | Surface tension and viscosity had no picture | (a) bulk vs surface molecule forces; (b) laminar layers, plate area A, force F, dz and du/dz | fixed |
| F13 | all | 0 of 9 figures cited in text | All 12 cited with Figure~\ref | fixed |

## Notation

| # | where | problem | fix | status |
|---|---|---|---|---|
| N1 | throughout (62 stylecheck hits) | Capital P for pressure (PV, P_total, P_i, P_c) | Lower-case p, p_A, p_total, p_c everywhere incl. figures | fixed |
| N2 | KE box, problems | k for Boltzmann; KE abbreviation | k_B; E_k for kinetic energy | fixed |
| N3 | speeds | u_{mp}, u_{\text{rms}} mixed | u_\mathrm{mp}, u_\mathrm{avg}, u_\mathrm{rms} | fixed |
| N4 | real gases | V vs molar volume undistinguished | V_m defined and used in Z and vdW per mole | fixed |
| N5 | mean free path | Z₁ (clash with Z), n* | z, N/V | fixed |
| N6 | R | Units per problem not stated | R table; each problem uses the matching R (bar 0.0831, atm 0.0821, J 8.314) | fixed |
| N7 | text | em dashes (---) throughout | removed | fixed |

## Coherence

| # | where | problem | fix | status |
|---|---|---|---|---|
| H1 | opening | No hook/motivbox; first section started without context | Hook paragraph and "What this chapter does, and what it builds on" motivbox (links to ch:basic, ch:bonding, ch:thermo, ch:equilibrium; forward to Vol II and Class 12) | fixed |
| H2 | section order | Graham before kinetic theory with a forward reference | Kinetic theory first, then speeds, Graham, mean free path; new Liquefaction section separates Andrews/critical constants from real-gas Z | fixed |
| H3 | section transitions | Sections started cold | Each section opens with why it comes next and ends leading into the next | fixed |
| H4 | boxes | 4 boxes with empty titles; beyondbox used for divers (examinable-adjacent application) | All titled; divers → remarkbox | fixed |
| H5 | Summary | Empty (TODO) | 11 bold-led items and "What to carry forward" with \chref links | fixed |
| H6 | data consistency | — | H-bond energy 10–40 kJ mol⁻¹ matches ch04; 22.7 L matches ch01 | fixed |

## Problems

| # | where | problem | fix | status |
|---|---|---|---|---|
| P1 | all 15 types | No \tell or \trap | Tell and Trap written for every type; methods expanded | fixed |
| P2 | levels | 22 bare "JEE"; levels out of order in types 9 and 11 | Each decided (most JEE Main; Z_c derivation, a/b from critical data, vdW b and radius, JEE Advanced); reordered and relabelled prob:gas-N-M sequentially (no external references) | fixed |
| P3 | new problems | Few demanding problems | Added: lake bubble (3.09×), C3H6 from density, reaction in a flask over water (0.285 bar), two bulbs at different T (1.33 bar), u_avg = u_mp(300 K) at 236 K, equimolar effusion 4:1, λ and z at constant V, b and molecular radius from Z (1.0×10⁻¹⁰ m), a and b from T_c, p_c, vapour pressure independent of volume | fixed |
| P4 | prob 6-4 (KE double) | "double its value at 300 K" | Reset at 27 °C with the Celsius trap (600 K = 327 °C, not 54 °C) | fixed |
| P5 | practice | 8 problems; answers as a run-on paragraph (count 0 to the gate) | 15 graded problems with an enumerate of 15 answers, all recomputed | fixed |

## Owner items

| # | where | problem | recommendation | status |
|---|---|---|---|---|
| O1 | `chapters/vol1/ch01-basic-concepts.tex` ~line 325 (not my file) | Says that if a problem says only "STP" with no value, "22.4 L remains the exam default", contradicting the owner's 22.7 L decision that this chapter now follows; ch01 problems at lines ~611 and ~913 also use 22.4 | Align ch01 with the decision (22.7 L at 273.15 K, 1 bar, with the one-sentence note on 22.4 L at 1 atm), or confirm that ch01's exam-default sentence is intended | fixed (already resolved: ch01 uses 22.7 L throughout with the 22.4 L / 1 atm note; no "exam default" sentence remains) |
| O2 | syllabus note in this chapter | States that NCERT dropped the unit (2023) and JEE Main/NEET chemistry followed (2024), JEE Advanced keeps it; the Vol I opening says only "no longer in the rationalised CBSE syllabus" | Confirm against the current official syllabi and make the opening (`chapters/vol1/opening.tex`) consistent | fixed (already resolved: Vol I opening now dated December 2026 and consistent with the ch08 scopebox: NCERT 2022-23, JEE Main 2024, not in NEET 2026, still in JEE Advanced 2026) |

## Class-10-ready enrichment of the whole main text (2026-12-08)

Owner's request: enrich this chapter in the manner of the ch06 rewrite (why-first openings from Class 9/10,
`\inwords` glosses, small-step derivations, "Maths toolkit" and "Physics toolkit" boxes, plan/table/check worked
examples, a check-your-understanding box per section), keeping the quality goals. Four writers, one per range, to
one brief; integrated and built together. All existing content, labels and numbers kept; every new number
recomputed in Python.

| # | where | change | status |
|---|---|---|---|
| G1 | 8.1 | Class 9 opening; origin of intermolecular forces (1/r^6), Figure gas-pair-energy; four kinds of attraction expanded; Table gas-imf-boiling-points, ranking key idea and method, Example gas-bp-ranking; Example gas-rt-at-boiling (why boiling happens near ΔvapH ≈ 10 RT) | fixed |
| G2 | 8.2 | Pressure from force/area, p = hdg, barometer and manometer (Figure gas-barometer-manometer), unit toolkit, gauge-pressure misconception; proportion and straight-line toolkits; Charles's law derived to V ∝ T, Example gas-absolute-zero-line; ideal gas equation by combining proportionalities, why R values differ, method box, d = pM/RT, Examples gas-co2-density, gas-everest-oxygen; Table gas-aqueous-tension | fixed |
| G3 | 8.2 correctness | ex:gas-cylinder n = 60.6 mol (was 60.5; answer 1.94 kg unchanged); ex:gas-over-water n = 9.58e-3 mol (was 9.57e-3) | fixed |
| G4 | 8.3 | Physics toolkit on momentum and impulse; pV = ⅓Nmū² derived in 8 steps; mean of squares toolkit; three speeds with five molecules (Figure gas-five-speeds); Maxwell curve explained without calculus; Graham's law derived from equal kinetic energies, Examples gas-graham-h2-o2, gas-graham-identify; mean free path cylinder argument (Figure gas-mean-free-path-picture) | fixed |
| G5 | 8.3 correctness | "moves at the speed of sound" corrected to "faster than sound" (476 vs 343 m/s); distance renamed x in ex:gas-graham-tube (d is density); λ growing with T qualified (constant pressure) | fixed |
| G6 | 8.4-8.5 | Z derived and read from graphs (method box, Examples gas-z-methane, gas-z-from-graph); van der Waals corrections pictured (Figure gas-vdw-corrections), unit toolkit, Example gas-radius-from-b; Boyle temperature with 1/(1-x) toolkit, Example gas-z-approx-n2; Andrews' isotherm walked point by point (Figure gas-andrews-walkthrough), Examples gas-andrews-co2, gas-liquefy-room-temp; critical constants via triple root (algebra only), Example gas-vdw-from-critical | fixed |
| G7 | 8.5 correctness | "O2, N2, H2, He resisted every attempt in the nineteenth century" was false (O2, N2 1877; H2 1898; He 1908); CO2 Tc "31.1 °C" made consistent with the table's 304.1 K (31.0 °C). CO2 coexistence densities and pressures, propane/butane Tc and Andrews' temperature range checked against standard reference values | fixed |
| G8 | 8.6 | Class 9 evaporation and cooling (Example gas-matka); vapour pressure linked to ch06 physical equilibrium, Example gas-sealed-flask; Boltzmann factor toolkit; Clausius–Clapeyron promoted from a beyond box to the main line, derived from van 't Hoff with Kp = p (Figure gas-ln-vapour-pressure, Example gas-clausius-clapeyron); surface tension energy picture, capillary rise derived (Figure gas-capillary-rise, Examples gas-spray-energy, gas-capillary); viscosity gradients toolkit, Example gas-viscosity-plate | fixed |
| G9 | every section | "Check your understanding" box with 4 questions and answers | fixed |
