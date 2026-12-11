# Review log: Volume I, Chapter 6, Equilibrium

Reviewed and upgraded 2026-12-06 against CLAUDE.md ("Review and upgrade pass") and tools/quality-rubric.md.
All numbers were recomputed in Python (standard library). The scripts are not kept in the repository.

Census before: keybox 10, ideabox 2, methodbox 0, tablebox 0, derivbox 0, exbox 0, archetype 27,
beyondbox 6, misconception 4, motivbox 0, figures 12, words 7026; no Summary; gate FAIL.
Census after: keybox 12, ideabox 3, methodbox 1, tablebox 4, derivbox 6, exbox 21, archetype 27,
beyondbox 4, remarkbox 1, misconception 13, motivbox 1, figures 15, words 15 863; gate PASS.

Book-wide data choice: ethanoic (acetic) acid Ka = 1.74e-5 (pKa 4.76) and ammonia Kb = 1.77e-5
(pKb 4.75), matching Vol II ch03 and ch09 (4.76) and ch10 (4.75). Other pKa values in the new table
match Vol II: HCOOH 3.75, C6H5COOH 4.20, H2CO3 6.37 (Vol II "about 6.4"), phenol 10.0, CH3NH2 pKb 3.38,
aniline pKb 9.38.

## Correctness

| # | where | problem | fix | status |
|---|---|---|---|---|
| C1 | Beyond box, pH scale | "stomach acid (pH 1.5) is about a hundred million times more acidic than bleach (pH 12.5)": 11 pH units is 10^11, not 10^8 | Stated as 10^11 in the caption of the pH-scale figure; the beyond box was rewritten as the ocean-acidification box | fixed |
| C2 | Key idea, three theories | "every Brønsted acid is a Lewis acid" is wrong (HCl is not an electron-pair acceptor; the proton it supplies is) | Rewritten: every Brønsted *base* is a Lewis base; the proton is the Lewis acid; BF3, AlCl3, Ag+ are Lewis but not Brønsted acids. New misconception box | fixed |
| C3 | Ka of acetic acid | Text and problems used 1.8e-5 (pKa 4.74); Vol II uses 4.76 | Ka 1.74e-5, pKa 4.76 throughout; every dependent number recomputed (0.10 M pH 2.88, alpha 1.3 %, buffer pH 4.76, 0.10 M NaOAc pH 8.88, Kh 5.75e-10, h 7.58e-5, common-ion drop about 75-fold) | fixed |
| C4 | Kp problems 4-2, 4-3, 5-2, 6-x | Kp computed with R = 0.0821 L atm, pressures in atm, against the brief (bar) | Pressures in bar, R = 0.0831 L bar mol^-1 K^-1: 4-2 0.096 bar^-1 (was 0.097), 4-3 1.25 bar (was 1.23); units added to every Kp and Kc answer | fixed |
| C5 | Beyond box, magnitude of K | "rusting of iron has K of order 10^80": from Delta_f G°(Fe2O3) = -742 kJ/mol, K is about 10^260 | Corrected to 10^260; the cave paragraph now says the limestone is dissolved by CO2-acidified rain, not by pure water | fixed |
| C6 | Practice 27-1 | "PbCl2, Ksp 3.2e-8": the real Ksp of PbCl2 is 1.6e-5 | Recast as a hypothetical salt MX2 (M = 278), same numbers | fixed |
| C7 | Le Chatelier figure caption | Syringe caption claimed the gas becomes "lighter", implying a full return | Text and caption now say the final colour is lighter than just after the push but darker than at the start (calculated: p(NO2) 0.318 -> 0.475 bar when p goes 1 -> 2 bar, Kp 0.148) | fixed |
| C8 | Approach figure | t_eq marked where the two curves had not met; the curves met later | Redrawn from the exact kinetics (kf = 2kb); t_eq is where the rates differ by under 1 % | fixed |
| C9 | Salt hydrolysis list | "the pH depends on which is weaker" for weak-weak salts is ambiguous | Stated as Ka(parent acid) versus Kb(parent base), with pH = 7 + 1/2(pKa - pKb) and the ammonium-ethanoate example (7.00) | fixed |
| C10 | Haber box | "about 450 °C" mixed with K elsewhere; °C and K mixed | All temperatures in K (about 700 K); pressure 200 bar | fixed |
| C11 | Assertion-Reason 10-3 | Solution repeated "A true, R false" twice; R said "always" | Cleaned up; reasoning via Q_p and K_p | fixed |
| C12 | Problems 7-1 and 9-1 | Duplicate question (exothermic K vs T); 18-1 and 22-1 duplicate (equal acid and salt); 19-3 duplicated 23-3 | 9-1 is now the NO2/N2O4 colour on heating; 22-2 is now 0.10 M acid with 0.050 M salt (pH 4.46); 19-3 is now 0.10 M NH4Cl (pH 5.12) | fixed |
| C13 | Every number | Recomputed in Python. Checked and correct as they were: 2-1 0.050, 2-2 0.53, 3-2 1.4, 6-2 1.8, 6-3 0.27, 8-2 -5.74 kJ, 10^-8 M HCl 6.98, 12-3 1.30, 12-2 3.7e-4, 13-2 0.013 %, 15-3 0.10 M, 16-2 5.35, 20-1, 20-3 2.83e-3 g, 21-2 5.0e-15, 24-3, 25-2 6912 s^7, 25-3 9.3, 26-1 9.25, 27-2 2.5e-10 | Kept. New numbers (HI table, ICE example, Kc of N2O4 5.98e-3, K from Delta G 0.148, van 't Hoff 15.4 at 373 K, HF 0.010 M exact pH 2.77, NH3 pH 11.12, H2S pH 4.02, buffer 4.67/4.85, titration 2.88/4.76/8.73, Ksp table solubilities, practice 11-14) all calculated | fixed |
| C14 | Approximations | x << c used without any check | Every approximation is now stated and checked (5 % rule; HF example where it fails; practice 11 where it fails, 25 %) | fixed |

## Explanation and foundations

| # | where | problem | fix | status |
|---|---|---|---|---|
| E1 | Opening | Began with a sentence about Chapter 5 and an em-dash flourish; no motivbox | New hook (H2/I2 bulb from both sides) and a "What this chapter does, and what it builds on" motivbox linking ch01, ch04, ch05, ch07, ch08 and Vol II ch03, ch09, ch10 | fixed |
| E2 | Dynamic equilibrium | Stated that the rates become equal, without saying why the forward rate falls | Collision-based rate argument; D2/ammonia and radioactive-iodide evidence (NCERT); bridge analogy moved to a remark box | fixed |
| E3 | Physical equilibrium | Two sentences | Liquid-vapour (vapour pressure, why independent of amount, boiling), solid-liquid, sublimation, solid-solution, gas-solution with Henry's law, and the common features | fixed |
| E4 | Law of mass action | Stated with no evidence and a thermostat analogy | Table of three HI experiments showing that only [HI]^2/[H2][I2] is constant; derivation Kc = kf/kb for one-step reactions, with its limit and the thermodynamic reason stated without proof; worked example writing Kc | fixed |
| E5 | Units of K | Absent (NCERT covers it) | New subsubsection: units (mol L^-1)^Delta n, standard states, why K in Delta G° = -RT ln K is dimensionless; misconception that K depends on how the equation is written | fixed |
| E6 | Heterogeneous equilibria | "concentration essentially fixed" not explained | Concentration of a pure solid computed (calcite 27.1 mol/L) and shown to be amount-independent; solvent water 55.5 M; worked example; misconception that the solid is irrelevant | fixed |
| E7 | Calculating equilibrium concentrations | No method and no worked example in the text (only in problems) | ICE methodbox and worked example (HI, x = 7.87e-3 M) | fixed |
| E8 | Manipulating constants | Rules only | Keybox, reasons, Hess's-law link, worked example combining two NO equilibria | fixed |
| E9 | Kp | No definition of partial pressure; no worked conversion; R units not stated | Partial pressure and Dalton's law; derivbox; keybox with R in bar and atm; worked example; misconception about R = 8.314 | fixed |
| E10 | Degree of dissociation, vapour density | Formulas used in problem types but never derived in the text | New subsection with a derivbox for Kp = 4 alpha^2 p/(1 - alpha^2) and alpha = (D - d)/[(n - 1)d], and a worked example (alpha 0.189 at 1 bar, 0.135 at 2 bar) | fixed |
| E11 | Q | Only the rule | Why Q rises as the reaction proceeds; worked example; misconception confusing Q with K | fixed |
| E12 | K and thermodynamics | Delta G = Delta G° + RT ln Q quoted as if derived in ch05 (it is not) | Stated without proof with the reason; why the minimum is part-way (entropy of mixing); new Gibbs-energy figure; worked example K from Delta_f G°; misconception "Delta G° > 0 means no reaction" | fixed |
| E13 | Le Chatelier, concentration | One sentence | Worked example with numbers (H2 added to the HI equilibrium; only 1.52e-3 of 10.0e-3 M used up) and a calculated concentration-time figure | fixed |
| E14 | Inert gas | Constant-pressure case asserted | Explained through partial pressures, with the case where the slogan fails | fixed |
| E15 | Temperature | Van 't Hoff derivation inline, assumptions unstated | Derivbox with the assumption (Delta H°, Delta S° roughly constant); NO2/N2O4 colour; worked example K(373 K) = 15.4; misconception that concentration changes alter K | fixed |
| E16 | Catalysts | Asserted that the barrier falls equally | Reason (same summit both ways, kf/kb unchanged) and new energy-profile figure | fixed |
| E17 | Ionic equilibrium foundations | Strong/weak electrolytes missing (NCERT 6.8) | New subsection | fixed |
| E18 | Arrhenius, Brønsted, Lewis | Bullet list | Each definition with its reason and limits: hydronium ion, heat of neutralisation, NH3 in water, gas-phase HCl + NH3, Lewis adduct figure, classes of Lewis acids | fixed |
| E19 | Conjugate pairs | "grip-release" phrasing; why strong acid has weak conjugate base not argued | Competition of two bases for one proton; equilibrium lies to the weaker side; amphiprotic versus amphoteric; worked example | fixed |
| E20 | Kw | "water's concentration absorbed in" unexplained; temperature claim without data | 55.5 M argument, fraction ionised, definition of acidic/neutral/basic by [H+] vs [OH-], table of Kw from 273 to 373 K | fixed |
| E21 | pH | No worked example; limits not stated | Worked example including 10^-8 M HCl by charge balance; limits (negative pH, activity) | fixed |
| E22 | Ka, Kb | No data table; strong versus concentrated not separated | Tablebox of Ka/Kb consistent with Vol II; misconception strong vs concentrated | fixed |
| E23 | Ostwald / weak acids | Approximation not checked; no weak base | Keybox with validity, 5 % rule, worked examples (ethanoic acid valid, HF fails, ammonia), dilution as Le Chatelier | fixed |
| E24 | Polyprotic acids | Only in a problem type | New subsection: stepwise constants, why Ka1 >> Ka2, H2S worked numbers | fixed |
| E25 | Acid strength and structure | Missing (NCERT 6.11.6) | New subsection: bond strength down a group, electronegativity across a period; link to Vol II | fixed |
| E26 | Common-ion effect | One sentence | Worked example with the approximation checked | fixed |
| E27 | Salt hydrolysis | List and slogan | Why ions hydrolyse (conjugate seesaw), Kh = Kw/Ka, derivbox for the three pH formulas, worked examples, misleading "rule of thumb" removed | fixed |
| E28 | Buffers | Henderson equation without its approximations | Why buffers are needed; derivbox with the approximation; validity range; capacity; dilution; worked examples (acid added: 4.76 -> 4.67 vs water 7 -> 2; buffer design; basic buffer); misconception HCl/NaCl | fixed |
| E29 | Titration curves and indicators | Figure only, uncited in text | New subsection explaining each region with calculated values and indicator choice | fixed |
| E30 | Ksp | Two inline examples | Why salts dissolve; keybox with s relation; worked example with three formula types; Ksp tablebox with solubilities; misconception with Ag2CrO4 vs AgCl | fixed |
| E31 | Precipitation | Rule only | Common-ion worked example (s 750 times smaller), precipitation worked example (yes and no cases, dilution on mixing), selective precipitation and qualitative analysis | fixed |

## Figures

Every figure rendered at 150 dpi and checked against its caption and the text.

| # | where | problem | fix | status |
|---|---|---|---|---|
| F1 | fig:eqm-approach-equilibrium-forward | "forward rate (falls)" overlapped "equilibrium: rates equal"; t_eq line ran through the reverse-rate label; curves not equal at t_eq; schematic | Redrawn in pgfplots from exact kinetics (kf = 2kb, matching the either-side figure); labels clear | fixed |
| F2 | fig:eqm-liquid-vapour-equilibrium | Left panel: "condensation" label far from its arrow; right panel: "condensation" label cut by the equilibrium line, which was drawn before the curves met | Leader lines to both arrows; equilibrium line where the curves meet, labels moved clear | fixed |
| F3 | fig:eqm-same-equilibrium-either | Concentrations unlabelled as fractions; equilibrium levels not marked | Axis "concentration / total", dotted lines at 1/3 and 2/3 | fixed |
| F4 | fig:eqm-predicting-direction-comparing | Ends of the Q axis unlabelled | Q = 0 (reactants only), Q -> infinity (products only); arrow labels shortened so they do not touch | fixed |
| F5 | old fig:eqm-le-chatelier-s | Duplicated F4; arrows overlapped the "Q = K (equilibrium)" label | Replaced by fig:eqm-hi-add-hydrogen, a calculated concentration-time plot of adding H2 to the HI equilibrium (file eqm_le_chatelier_s.tex removed) | fixed |
| F6 | fig:eqm-le-chatelier-s-6 | Syringe with tints only, no molecules; caption implied full fading | Molecules drawn (N atoms conserved: 8 NO2 + 4 N2O4 -> 6 NO2 + 5 N2O4), key, laid out on a grid so nothing overlaps; tints follow NO2 per volume | fixed |
| F7 | fig:eqm-van-t-hoff | "exothermic: slope > 0" lay on top of its line; "heating" arrow crossed both lines | Labels at line ends with Delta H° signs; arrow below the lines; high T / low T marked | fixed |
| F8 | fig:eqm-ph-scale-each | No examples; caption said only "each unit tenfold" | Nine everyday liquids on slanted labels, [H+] row, acidic/basic defined by [H+] vs [OH-] | fixed |
| F9 | fig:eqm-strong-versus-weak | Numbers right for Ka 1.8e-5 and still right for 1.74e-5 (1.3 %) | Caption states the Ka and the concentration | fixed |
| F10 | fig:eqm-buffer-works-each | Arrows to box corners, reactions floating, no numbers | Redrawn as three boxes with the amounts and pH of Example "A buffer at work" (4.76 -> 4.67 / 4.85) and the pure-water comparison | fixed |
| F11 | fig:eqm-titration-weak-acid | Hand-drawn curve; text scaled to 0.8 (below 6.5 pt); equivalence dot off the curve; no x values; dashed guide through the label; no comparison | Recomputed from the exact charge balance for 25.0 mL of 0.100 M acid; strong-acid curve; indicator ranges; ticks in mL; all labels clear | fixed |
| F12 | fig:eqm-predicting-precipitation-ionic | Used Q where the text uses Q_sp | Q_sp throughout; direction arrow | fixed |
| F13 | new fig:eqm-gibbs-extent | Text said "bottom of the Gibbs valley" with no picture | Calculated G against extent for Delta G° = -RT | fixed |
| F14 | new fig:eqm-catalyst-profile | Catalyst claim had no picture | Energy profile, equal drop both ways, Delta_r H unchanged | fixed |
| F15 | new fig:eqm-lewis-adduct | Lewis definition had no picture | NH3 + BF3 with curly arrow from the lone pair, formal charges in the adduct | fixed |

## Notation

| # | where | problem | fix | status |
|---|---|---|---|---|
| N1 | throughout | K_{sp}, Q_{sp} | K_\mathrm{sp}, Q_\mathrm{sp} | fixed |
| N2 | weak acids, problem types | concentration written C | c | fixed |
| N3 | Kp problems | total pressure written P | p | fixed |
| N4 | throughout | em dashes (about 80), "toward", "e.g.", hard-coded "Section 7", "Chapter 5" | Removed; \ref and \chref | fixed |
| N5 | boxes | 18 boxes with empty titles; beyondbox used for an analogy | Titled; the analogy is now a remark box | fixed |
| N6 | worked examples | "**Worked example.**" paragraphs | exbox | fixed |
| N7 | temperatures | °C and K mixed | K in tables and comparisons (°C only as a gloss) | fixed |
| N8 | names | "acetic acid" throughout | ethanoic acid, with acetic given once | fixed |

## Coherence

| # | where | problem | fix | status |
|---|---|---|---|---|
| H1 | section openings and endings | Most sections began without saying why they come next | Each part opens with its purpose and ends leading into the next | fixed |
| H2 | Haber process | Same content twice (beyond box and connection) | Merged into one connection box after the catalyst section | fixed |
| H3 | connection box inside archetype 27 | A box nested in a box | Content moved into "What to carry forward" | fixed |
| H4 | Summary | Missing (TODO) | Ten bold-led items and a "What to carry forward" paragraph with \chref links to ch05, ch07, ch08 and Vol II | fixed |
| H5 | ch05 link | Delta G = Delta G° + RT ln Q is used in ch06 but stated in ch05 only inside a problem type | ch06 now states it (without proof) and refers to sec:thermo-gibbs-energy-equilibrium for Delta G° = -RT ln K | fixed |
| H6 | ch05 data | The CaCO3 decomposition temperature (p(CO2) = 1 bar) is estimated in ch05 at 1106 K from 298 K data; the measured value is about 1170 K. ch06 says "roughly 1100 K, the crossover estimated in ch05" | Recommend that ch05 add "measured: about 1170 K" so that both chapters stay consistent | fixed (already resolved: ch05 Example thermo-limestone gives 1106 K and "measured about 1170 K"; ch06 quotes both) |

## Problems

| # | where | problem | fix | status |
|---|---|---|---|---|
| P1 | all 27 problem types | No \tell or \trap | Written for each | fixed |
| P2 | levels | 17 bare "JEE"; several out of order | Decided honestly (most JEE Main; 5-3, 9-4, 22-3, 24-3 JEE Advanced); reordered NEET, JEE Main, JEE Advanced; prob: labels renumbered (no references from other chapters) | fixed |
| P3 | 5-3, 9-4 | No genuine JEE Advanced items in those types | New: Kp from vapour density (alpha 0.201, Kp 0.168 bar); Delta H° from K doubling between 300 and 310 K (+53.6 kJ/mol) | fixed |
| P4 | 17-1, 17-2 | "The same data" referred backwards after reordering | Both made self-contained | fixed |
| P5 | Practice problems | 10 routine items | 14, graded; new 11-14 (PCl5 quadratic where the approximation fails, partial neutralisation buffer 4.58, NH3/HCl equivalence pH 5.28 and indicator choice, AgI/AgCl selective precipitation 4.6e-9 M) | fixed |

## Tutor-readiness pass 1 (2026-12-06)

Read front to back as a Class 11 student who has read only Vol I ch01-05. Every number in text, examples,
problems, answers and figure captions recomputed in Python (standard library; scripts in the session
scratchpad, not kept). All previously checked values still correct. Every figure re-rendered at 150 dpi.
Build: 0 errors, 0 overfull boxes; qualitygate PASS (worked examples 21 -> 26, misconceptions 13 -> 16,
summary items 10 -> 11).

### Correctness

| # | where | problem | fix | status |
|---|---|---|---|---|
| T1 | Law of mass action paragraph; "Linking K to thermodynamics" | Twice said Delta G = Delta G° + RT ln Q is "stated without proof ... beyond Class 11", but ch05 (sec:thermo-gibbs-energy-equilibrium) now derives it for gases from G_m = G°_m + RT ln p. Contradiction with ch05, and log H5 is out of date | Both passages now recall the ch05 derivation (log of pressure, coefficients become powers); only the solute form is stated without proof | fixed |
| T2 | Beyond box "Salts that are not neutral" | 0.1 M Na2CO3 "pH about 11.6": with Ka2 = 4.7e-11 the quadratic gives 11.65 | "about 11.7" | fixed |
| T3 | Acids and Bases intro | "sharpened three times in fifty years": Arrhenius 1884 to Brønsted/Lewis 1923 is about forty years, three definitions | "three successive definitions ... within forty years" | fixed |
| T4 | Arrhenius paragraph | Heat of neutralisation "about -57" while ch05 measures -57.1 | -57.1 kJ/mol with \chref{ch:thermo} | fixed |
| T5 | Magnitude of K | H2 + Cl2 at 300 K, Kc 4e-31 is the NCERT value; Delta_f G°(HCl) = -95.3 kJ/mol gives about 2e33 | Kept the NCERT value (NCERT-first policy) | fixed (2026-12-11: note added giving the thermodynamic value, about 1e33) |
| T6 | Acid strength and structure | H-I bond enthalpy 299 kJ/mol (matches ch03) but ch04 gives 298 | ch06 left at 299 | fixed (already resolved, 2026-12-11: no 298 for H-I remains; 299 book-wide) |

### Explanation and foundations

| # | where | problem | fix | status |
|---|---|---|---|---|
| T7 | Dynamic equilibrium | "Rate" used with no definition (kinetics is Class 12, not yet in the book) | One-sentence definition (change in concentration per second, mol L^-1 s^-1) and the collision idea | fixed |
| T8 | Before the HI table | Molarity and [X] used from ch01 without recap | Recap of c = n/V, M, [X], with a gas-in-a-bulb example, and \ref to sec:basic-molarity-molality-dilution | fixed |
| T9 | Heterogeneous equilibria | Partial pressure used before it is defined | In-place one-line definition | fixed |
| T10 | Kp section | Partial pressure, Dalton's law and pV = nRT taken from ch08, which comes later | Recap: pV = nRT, p_A = n_A RT/V, Dalton's law, derivation of p_A = x_A p_total, air example | fixed |
| T11 | Degree of dissociation | Vapour density used without recap | Recap from ch01 (density relative to H2, = M/2) | fixed |
| T12 | Thermodynamics link | ln and log used without saying ln = 2.303 log | Stated, with pointer to the logarithm refresher | fixed |
| T13 | Catalysts | Activation energy and "catalyst" never defined in ch01-05 | Activation energy explained as an energy hill; catalyst defined; k_f/k_b linked back | fixed |
| T14 | Catalysts | No misconception | New misconception "a catalyst increases the yield", with the second-law argument | fixed |
| T15 | pH scale | No refresher on logarithms where pH first needs it | New methodbox "Working with logarithms": definition, product/quotient/power rules, log 2, 3, 5, antilog with pH 2.88 -> 1.32e-3 M | fixed |
| T16 | Polyprotic acids | [S2-] ~ Ka2 asserted without reason; numbers inline | New worked example (H2S): first step with check, second step showing [HS-]/[H+] cancels; link to sulphide control in qualitative analysis | fixed |
| T17 | Salt hydrolysis derivation | Degree of hydrolysis h not defined; pH formula jumped from [OH-] to pH | h defined through the ICE table; each log step shown | fixed |
| T18 | Salt hydrolysis | No misconception | New: "NH4Cl contains HCl so it is strongly acidic" (pH 5.12, not 1) | fixed |
| T19 | Titrations | Indicators were one sentence; pKIn +/- 1 rule unexplained; only one titration type discussed | New subsubsection "Indicators": HIn equilibrium as Henderson-Hasselbalch, 10:1 colour rule, tablebox of four indicators, choice for all four titration types (jump ranges calculated: strong 4.0-10.0 between 24.95 and 25.05 mL; weak acid 7.5-10.0) | fixed |
| T20 | Titrations | Equivalence point = neutral misconception, and end point vs equivalence point, missing | New misconception box | fixed |
| T21 | Ksp | Lattice/hydration enthalpy contest without link to ch05; no limits of the s-Ksp relation | \chref{ch:thermo} link; paragraph on limits (hydrolysing anions, Fe(OH)3 formal s, activities) | fixed |

### Worked examples (calculation types a student will meet)

| # | where | problem | fix | status |
|---|---|---|---|---|
| T22 | Calculating equilibrium concentrations | No example of Kc from equilibrium amounts | New example: N2/H2/NH3 in 10.0 L, ICE in moles then divide by volume, Kc = 1.45 L^2 mol^-2, trap of not dividing by V | fixed |
| T23 | Same | The 5 % check appeared only for weak acids | New example: N2 + O2 -> 2NO at 2000 K, Kc 4.0e-4, x = 2.0e-4 M (2 %, exact 1.98e-4), [NO] 4.0e-4 M; paragraph on what the 5 % rule means | fixed |
| T24 | Titration curves | No worked point on the curve | New example: pH 4.58 at 10.0 mL (buffer) and 11.96 at 30.0 mL (excess OH-), both matching the exact charge-balance curve | fixed |
| T25 | Ksp | Only s from Ksp, not the reverse | New example: Ksp of BaSO4 from 2.45 mg/L, 1.1e-10, matching the table | fixed |

### Figures

| # | where | problem | fix | status |
|---|---|---|---|---|
| T26 | fig:eqm-catalyst-profile | Label "catalysed" touched the dashed curve at its summit | Moved below the summit (y 2.72 -> 2.45); re-rendered, clear | fixed |
| T27 | all other 14 figures | Checked against captions and text at 150 dpi: curves meet at t_eq; 1/3, 2/3 levels; Gibbs minimum at K/(1+K) = 0.73; syringe N atoms conserved (16 in each panel); HI end values 10.6/0.61/18.8; titration values 2.88/4.76/8.73/7.00 | No change needed | fixed |

### Coherence

| # | where | problem | fix | status |
|---|---|---|---|---|
| T28 | Salts, Buffers, and Solubility | Common-ion effect came before salt hydrolysis, splitting it from the buffers it explains | Moved to directly before buffers (hydrolysis -> common ion -> buffers -> titrations -> Ksp -> common ion on solubility); part intro says why each comes next; new transitions into hydrolysis, into the common-ion effect and into buffers | fixed |
| T29 | motivbox | Did not promise ICE tables, degree of dissociation, polyprotic acids, the common-ion effect, indicators, precipitation or the log refresher | Updated to match what the chapter delivers | fixed |
| T30 | Summary | No indicators; antilog and the 5 % rule missing | New "Titrations and indicators" item; common ion added to the buffers item; [H+] = 10^-pH; ICE item states the 5 % rule | fixed |
| T31 | "Linking K to thermodynamics" opening | Said ch05 "introduced" the equation and this section shows where it comes from, though ch05 derived it | Opening reworded as a recall now that Q and K are defined | fixed |

## Tutor-readiness pass 2 (independent, 2026-12-06)

Read cold, page by page, in the built PDF and the source; every number recomputed in Python. Earlier
entries C3 ("about 75-fold"), C13 (20-3 "2.83e-3 g") and T27 (figures) are superseded where they differ
from the rows below.

### Correctness

| # | where | problem | fix | status |
|---|---|---|---|---|
| U1 | tab:eqm-hi-data, rows 1 and 3 | [H2] = [I2] = 2.13 with [HI] 15.75 gives 15.75^2/2.13^2 = 54.7 and 3470, not the 54.8 and 3480 printed (the values were computed from unrounded 2.127) | Equilibrium [H2], [I2] printed as 2.127 (exact solution for K 54.8 from 10.0 mM each); ratios 54.8 and 3480 now follow from the printed numbers | fixed |
| U2 | ex:eqm-ice-hi | Check gave 54.7 "equal to K within rounding", with no lesson drawn | x = 7.873e-3 shown to four figures; check with 0.002127 gives 54.8; one sentence on keeping a guard figure until the end | fixed |
| U3 | tab:eqm-kw, 273 K | pH of neutral water printed 7.47; -log sqrt(1.1e-15) = 7.48 | 7.48 | fixed |
| U4 | tab:eqm-ka-values, methanoic acid | Ka 1.8e-4 gives pKa 3.74, but the table (and Vol II ch03, ch09) say 3.75 | Ka 1.78e-4 (pKa 3.750), so the Vol II value stands | fixed |
| U5 | ex:eqm-common-ion vs prob:eqm-22-3 | Example said "about 75-fold", problem said "about 76" for the same ratio (0.0132/1.74e-4 = 75.9) | Both 76 | fixed |
| U6 | tab:eqm-ksp-values, BaSO4 | s printed 1.0e-5 while ex:eqm-ksp-from-s, two lines above, gets 1.05e-5 from the same Ksp | 1.05e-5 in the table | fixed |
| U7 | prob:eqm-4-3, prob:eqm-20-3 | Answers 1.25 bar and 2.83e-3 g quoted to three figures from two-figure data | 1.2 bar (1.25 before rounding); 2.8e-3 g (2.8 mg) | fixed |

### Explanation and foundations

| # | where | problem | fix | status |
|---|---|---|---|---|
| U8 | Linking K to thermodynamics, fig:eqm-gibbs-extent | Text and figure say "the minimum, where Delta G = 0" but never say that Delta G is the slope of the G curve; a student sees G non-zero at the minimum and is lost | New sentences: Delta G is the slope (change in G per mole of reaction), negative left of the minimum, positive right, zero at it | fixed |
| U9 | ex:eqm-ph-strong (c) | "Charge balance" used with no explanation (first appearance in the book for this student) | Electrical neutrality stated: [H+] = [Cl-] + [OH-], named as the charge balance | fixed |
| U10 | pH of a salt solution (derivbox), weak acid-weak base | "both ions hydrolyse to the same extent when the solution contains equal amounts of each" is false unless Ka = Kb | Reworded: the salt supplies cation and anion in equal amounts; both hydrolyse | fixed |
| U11 | The principle (Le Chatelier) | Promised that the Q-K reason "tells you when it gives no answer"; the chapter never gives such a case, only a case where the slogan misleads (inert gas) | "settles the cases where the slogan is ambiguous" | fixed |
| U12 | Indicators | "about 5.3 at these concentrations" for ammonia-HCl, with no concentrations given for that titration; methyl orange said to change "in the middle of the buffer region" (it changes at pH 3.1-4.4, before half-equivalence) | Concentrations stated (0.100 M each, matching Practice 13: 5.28); "in the early buffer region, long before equivalence" | fixed |
| U13 | ex:eqm-ice-small-k | Pointed vaguely to "one of the practice problems" | Labelled practice problem 11 (prob:eqm-practice-pcl5) and referenced it | fixed |

### Problems

| # | where | problem | fix | status |
|---|---|---|---|---|
| U14 | prob:eqm-6-1 | A Le Chatelier question (SO3 dissociation) in the "equilibrium via total pressure" type; did not use the method | Replaced: NH4HS(s) to NH3 + H2S, total 0.60 bar, Kp = 0.090 bar^2 (solid left out, equal partial pressures) | fixed |
| U15 | prob:eqm-13-3 | Word for word the same as ex:eqm-weak-acid (a) | Replaced: 0.050 M methanoic acid; approximation gives alpha 0.060 > 0.05, quadratic gives [H+] 2.90e-3 M, pH 2.54, alpha 5.8 % | fixed |
| U16 | prob:eqm-24-1 | A plain MX2 solubility question in the "selective precipitation" type | Replaced: Ag+ into 0.010 M Cl- and Br-; AgBr first (5.0e-11 M against 1.8e-8 M) | fixed |
| U17 | prob:eqm-26-3 | A weak acid-weak base salt pH (belongs to type 25) in the "buffers by partial neutralisation" type | Replaced: volume of 0.10 M NaOH added to 50.0 mL 0.10 M ethanoic acid for pH 5.06: ratio 2.0, 3.33 mmol, 33 mL | fixed |
| U18 | Practice 1-2 | Same reaction and question as prob:eqm-1-2 (2SO2 + O2) | Now C(s) + H2O(g) to CO + H2: Kc = [CO][H2]/[H2O], Delta n_g = +1, Kp = Kc RT (tests leaving the solid out) | fixed |
| U19 | Answers, item 14 | Closing "End of the equilibrium material" note sat inside answer 14 | Moved after the enumerate | fixed |

### Layout

| # | where | problem | fix | status |
|---|---|---|---|---|
| U20 | ex:eqm-writing-kc, ex:eqm-heterogeneous | Unbreakable equations made the question lines justify with wide gaps and stranded "(c)" | One equation per line | fixed |
| U21 | ex:eqm-buffer, ex:eqm-buffer-design, ex:eqm-titration-points | Question split from its reasoning across a page (and across the buffer figure); buffer-design title stranded at a page foot | \needspace before each; re-rendered pages 26-28, each example whole | fixed |
| U22 | All 15 figures | Re-checked against captions: syringe 16 N in each panel; Gibbs minimum near 0.73; HI end values; van 't Hoff slope signs; titration 2.88/4.76/8.73/7.00; pH-scale positions | No change needed | fixed |

Build after this pass: 41 pages, 0 errors, 0 overfull boxes; qualitygate PASS; stylecheck 0 issues.

## Class-10-readiness rewrite of 6.2 onwards (2026-12-07)

Owner's request: sections 6.2 onwards were hard to follow for a student with Class 10 knowledge; make them
coherent, well motivated and grounded, with much more explanation. Brief: every subsection opens with why it is
needed, gives plain words before symbols and an `\inwords` gloss after key formulae, derives in small steps,
introduces each mathematical tool at first use ("Maths toolkit" method boxes), and works every calculation as
what we know / what we want / plan / table / solve / check. All existing content, labels and numbers kept; no
errors found in the old text. Every new number recomputed in Python.

| # | where | change | status |
|---|---|---|---|
| R1 | 6.2 | New run-in topics: crowding and molarity; searching the HI data for a constant (why HI is squared); why the ratio is constant (rate constants explained); method box for writing K; maths toolkit on powers and units | fixed |
| R2 | 6.2 heterogeneous | Constant concentration of a solid shown algebraically folded into K; solvent water 55.5 M explained; link to vapour pressure | fixed |
| R3 | 6.2 magnitude | Maths toolkit on scientific notation; new Figure eqm-k-magnitude-scale; worked estimate of NO in air (about 1e-17 M) | fixed |
| R4 | 6.2 ICE | Why one unknown suffices (stoichiometry); two beginner traps; maths toolkit on quadratics; every example given plan and check; full quadratic for the NO example shown | fixed |
| R5 | 6.2 manipulating K | Each rule demonstrated on the HI expression (1/54.8, square root) and the addition rule shown algebraically | fixed |
| R6 | 6.2 Kp | Partial pressures from collisions with the wall; Kp derivation in steps; why R = 0.0831 L bar (1 L bar = 100 J); new Example eqm-kc-kp-ammonia (Δn = -2, Kp = 8.4e-4 at 500 K) | fixed |
| R7 | 6.2 degree of dissociation | α ICE table in moles; Kp(α) algebra shown; vapour-density reasoning explained physically and derived; new Example eqm-alpha-vapour-density (PCl5, d = 62.0, α = 0.679) | fixed |
| R8 | 6.3 | Q as a snapshot; full ICE solution of the Q example; natural log introduced; new Table eqm-dg-k (5.7 kJ per factor of ten); new Example eqm-direction-dg; ΔG = RT ln(Q/K) shown | fixed |
| R9 | 6.4 | Position of equilibrium defined; each disturbance motivated; quadratic of the added-H2 example shown with the rejected root; inert-gas cases explained physically; van 't Hoff derived in steps, 1/T axis explained; new Table eqm-le-chatelier-summary | fixed |
| R10 | 6.5-6.6 | Class 10 recap and open questions; why ions conduct; comparison Table eqm-acid-theories; method for spotting conjugate pairs; Kw derived by folding in water; logarithm toolkit rebuilt from scratch; Table eqm-ph-table; weak-acid ICE table before formulae, step-by-step derivations of pH = ½(pKa − log c) and Ostwald's law; new Figure eqm-dilution-weak-acid; new Examples eqm-classify-theories, eqm-kw-use, eqm-ph-to-conc, eqm-kakb | fixed |
| R11 | 6.7 | Class 10 opening (baking soda, washing soda); ion-by-ion reasoning; Table eqm-salt-types and Figure eqm-salt-types-grid; 7-step pH derivations; Example eqm-nh4cl-ice; common-ion key box; buffer bookkeeping method, HH in 5 steps, range and capacity with numbers, Example eqm-basic-buffer-base; Table eqm-titration-points; indicator choice quantified; s for each formula type derived; cube-root toolkit; Example eqm-common-ion-caf2 | fixed |
| R12 | every section | "Check your understanding" box (3-4 questions with answers) at the end of each section, for tutoring | fixed |

## Class-10-ready enrichment of 6.1 (2026-12-08)

Section 6.1 brought to the depth of the rest of the chapter: Class 10 opening (reactions with a single arrow;
copper sulphate hydrate), rate picture with a direct-proportion toolkit and Example eqm-rates-meet, isotope
evidence explained, physical equilibria each with a molecular picture (Example eqm-water-flask, Table
eqm-physical-equilibria), characteristics each with a reason, Example eqm-is-it-equilibrium (equilibrium versus
steady state), a check-your-understanding box.

| # | where | problem | fix | status |
|---|---|---|---|---|
| N1 | 6.1 isotope evidence | "Adding a little D2 leaves the totals unchanged" is wrong: it adds hydrogen | Replaced by the standard experiment: mix identical equilibrium mixtures made with H2 and with D2 | fixed |
| N2 | 6.1 characteristics | "Same state from either direction" also needs the same volume when Δn_g ≠ 0 | "in the same volume" added | fixed |
