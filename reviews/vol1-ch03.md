# Review log: Volume I, Chapter 3, Classification of Elements and Periodicity

File: `chapters/vol1/ch03-periodicity.tex`; figures `figures/vol1/periodic_*.tex`. Review and upgrade pass 2026-12-06.

Census before: defbox 0, keybox 2, ideabox 3, methodbox 0, tablebox 0, derivbox 0, exbox 1, archetype 20,
beyondbox 4, misconception 1, remarkbox 0, motivbox 0, figures 13, words 5945; quality gate FAIL (no motivbox,
TODO left, 10 untitled boxes, 20 problem types without Tell/Trap, 17 with bare "JEE" or levels out of order,
1 worked example, 1 misconception, empty summary, 13 uncited figures, 88 style issues).

Census after: defbox 4, keybox 0, ideabox 3, methodbox 2, tablebox 5, derivbox 1, exbox 14, archetype 20,
beyondbox 4, misconception 5, remarkbox 1, motivbox 1, figures 16 (3 new), words about 13 300; quality gate PASS,
stylecheck 0 issues, build 0 errors, 0 overfull boxes.

All numbers recomputed in Python (standard library): triad averages, Mendeleev four-neighbour average (72.85),
hydrogen-like and Slater \(Z_\mathrm{eff}\) for Li (1.26, 1.30), Slater \(Z_\mathrm{eff}\) across period 3 and down
group 1, incoming-electron \(Z_\mathrm{eff}\) for F (4.85) and Ne (1.20), eV to kJ mol^-1 (96.49), 5/2 RT (6.2),
successive-IE ratios (9.2, 5.3, 4.2, 6.8, 8.5), Mulliken values (10.41/2.8 = 3.7; 8.29/2.8 = 2.96),
charge/radius ratios, electronegativity differences, O^2- formation (+639), IE formula check (5.75, 7.31, 4.11 eV).
Data checked against NCERT Class 11 Tables (radii, ionisation enthalpies, electron-gain enthalpies, Pauling
electronegativities, group 13/14 data) and against ch04 (Born--Haber: Na +496, Cl -349; H--Cl 431 in ch05).
No electronegativity, radius or ionisation value elsewhere in the book conflicts.

## Correctness

| # | where | problem | fix | status |
|---|---|---|---|---|
| C1 | Sec. early attempts | "His one flaw: a few pairs (like Ar and K) sat in the wrong order": argon was unknown in 1869 (noble gases found 1894--1898), so this cannot have been Mendeleev's anomaly | Rewritten: Te/I (127.6/126.9) and Co/Ni (58.9/58.7) as Mendeleev's inversions; Ar/K added "once the noble gases were found" | fixed |
| C2 | beyondbox (prediction engine) | Claimed eka-silicon matched "predicted density and melting point almost exactly"; Mendeleev predicted only "high" for the melting point | Reworded; NCERT data table added (Table tab:periodic-mendeleev-predictions: mass, density, m.p., oxide, chloride for eka-Al/Ga and eka-Si/Ge) | fixed |
| C3 | Sec. modern law, Fig. periods | Period lengths given as 2, 8, 8, 18, 18, 32; period 7 (32, complete since 2016) missing | Period 7 added in text, figure and summary | fixed |
| C4 | Fig. period-2 IE (periodic_first_ionisation_enthalpy_9) | Wrong data: O plotted at 1360 (true 1314) and F at 1740 (true 1681) kJ mol^-1 | Redrawn from NCERT values; every point labelled with its value | fixed |
| C5 | beyondbox (low IE) | "the same low IE is what lets ... a caesium atomic clock shed electrons on demand": a caesium clock uses a hyperfine transition, not ionisation; flame colours were attributed to ionisation | Flame colours now explained as excitation of the loosely held electron; caesium clock removed; Cs photocathodes kept (low ionisation enthalpy) | fixed |
| C6 | Problem 7-2 (O, S, Se, As radii) | Solution was a visible self-correction ("larger than Se? no ... Careful ...") | Rewritten as one decided argument with covalent radii (66, 104, 117, 121 pm) | fixed |
| C7 | Problem 8-5 statement III | "charge/radius of Be > that of Al" is true with Pauling radii (0.065 vs 0.060) but false with Shannon radii, so the question did not determine its answer | Statement changed to "similar"; solution gives the numbers | fixed |
| C8 | Problem 6-3 | "Using O1--O2" (a broken cross-reference from the source) | Rewritten: "Using the answers to the last two problems" | fixed |
| C9 | Sec. nomenclature | Elision rules missing (enn before nil; bi/tri before -ium), so "unnilennium", "unbiium"-type names could not be formed correctly | Rules, root table and worked example (107, 119, 120) added; problem 3-3 (Z = 109, Une) added | fixed |
| C10 | Problem 16-2 (strongest oxidising halogen) | Reason given ("electron-accepting tendency") omitted the actual NCERT reasons | Low F--F bond enthalpy and high hydration enthalpy of F^- given | fixed |
| C11 | Answers, item 10 | Volume-level paragraph ("These three chapters lay the groundwork...") sat inside the last answer item, with a hard-coded "Chapter 4" | Removed (its content is in the motivbox and "What to carry forward") | fixed |
| C12 | Sec. IE definition | Definition lacked "isolated", "ground state", and the energy/enthalpy distinction; no unit conversion | Defbox with \(\mathrm{M(g)\to M^+(g)+e^-}\), 5/2 RT note, eV conversion example | fixed |
| C13 | Fig. IE Z = 1--20 caption | "the s to p and half-filled-p effects of Section 11" (a source section number that does not exist here) | Caption rewritten with \ref to the exceptions section; dips named on the plot | fixed |

## Explanation and foundations

| # | where | problem | fix | status |
|---|---|---|---|---|
| E1 | Opening | Generic two-sentence hook; no motivbox | New hook (Na, Cl, Ar, K restart) and motivbox linking ch01, ch02, forward to ch04, ch05, ch06, ch07 and Vol II ch03, ch05, ch06 | fixed |
| E2 | Early attempts | Döbereiner/Newlands/Mendeleev in three sentences; no Lothar Meyer; no reason for Newlands' failure | Expanded with triad arithmetic, octave failure reasons, Lothar Meyer, Mendeleev's three insights; worked example predicting Ge's mass | fixed |
| E3 | Modern law | Moseley stated, not explained | What was measured, why \(\sqrt{\nu}\) tracks nuclear charge, how it resolves the inversions | fixed |
| E4 | Period lengths | Stated but not derived from the \((n+l)\) order | Derivation for periods 1--6; misconception "period n holds 2n^2" added | fixed |
| E5 | Blocks | d-block group rule missing; no configuration table; He placement unexplained | d-block rule, general configurations tablebox, worked example (Z = 17, 26, 56) | fixed |
| E6 | Metals/non-metals | Listed properties only | Properties, metalloid example (Si), forward link to the explanation in the valency part | fixed |
| E7 | Z_eff | Introduced without a "why"; shielding asserted | Motivated by Li (hydrogen-like 30.6 eV vs measured 5.39 eV); physical picture from electrostatics; defbox; penetration; worked check of Slater against Li's IE | fixed |
| E8 | Slater's rules | Not flagged as empirical; no limits; only one example | "Stated without proof, because empirical"; methodbox; worked examples (Cl; period 3 and group 1 table); limits paragraph (cannot see s vs p or pairing) | fixed |
| E9 | Radii | No definition of covalent, metallic, van der Waals radius | New subsection and figure (radius definitions) | fixed |
| E10 | Radii (group 13/14) | Ga < Al and the lanthanoid contraction appeared only in problem solutions, never in the text | New subsubsection explaining d-block and lanthanoid contraction from poor d/f shielding, with NCERT data and new figure | fixed |
| E11 | Ionic radii | Mechanisms given in fragments; no numbers | Each case explained with values (Na 186 to Na^+ 95; F 64 to F^- 136; N^3- to Al^3+ series); worked example | fixed |
| E12 | IE factors | Coulomb argument without a model | derivbox: IE ≈ 13.6 Z_eff^2/n^2 from the Bohr formula, tested on Li, Na, K, with its limits stated | fixed |
| E13 | Be/B and N/O | Be/B said "better shielded"; N/O attributed to "half-filled stability" | Rewritten from penetration (2s vs 2p), screening by 2s^2, and electron--electron repulsion of the paired electron plus lost exchange; extended to Mg/Al and P/S; misconception on "stability" talk | fixed |
| E14 | Group 13/14 IE irregularities | Not mentioned (required) | Explained from poor d/f shielding (Ga ≈ Al, Tl > In, Pb > Sn), shown in new figure (b) | fixed |
| E15 | Successive IE | Gradual rise not explained; one sentence on jumps | Gradual rise vs core jump explained; data table and log-scale figure for Na, Mg, Al; remark on why Mg^2+ forms despite IE2 | fixed |
| E16 | Electron-gain enthalpy | Why it is negative not explained; noble gases, Be, Mg, N omitted; EA sign convention absent | Defbox with EA relation; incoming-electron Z_eff for F vs Ne; noble gases positive; Be, Mg, N near zero | fixed |
| E17 | Cl > F | Explained only as "compact" | Electron--electron repulsion in the n = 2 shell with radii; S > O; second ΔegH with numbers (+780, net +639) and lattice-enthalpy link | fixed |
| E18 | Electronegativity | Mulliken only in problems; Pauling basis absent; no limits | Defbox; Pauling basis stated without proof (needs bond enthalpies); Mulliken formula and worked example; why no dips; limits (hybridisation, link to alkyne acidity) | fixed |
| E19 | Valency | One sentence | Table of hydrides and highest oxides of period 3 with valency and oxidation states | fixed |
| E20 | Hydrides | Problem type 17 tested hydride trends absent from the text | Subsubsection with H--X bond enthalpies (565, 431, 366, 299) | fixed |
| E21 | Oxides | Basic/acidic asserted | Explained from ionic O^2- vs covalent oxides; equations for Na2O, Cl2O7, SO3, amphoteric Al2O3 (balanced); neutral oxides | fixed |
| E22 | First-member anomaly / diagonal | Size cancellation asserted; "lacks d orbitals" not used | Covalency cap ([BF4]^- vs [AlF6]^3-), pπ--pπ bonds; diagonal partners shown by electronegativity and charge/radius numbers; examples of shared chemistry | fixed |
| E23 | Inert-pair effect | Problem type 19 had no text behind it | New subsection explaining it from poorly screened ns^2 and weak bonds of large atoms | fixed |
| E24 | Unified method | keybox of prose | methodbox of steps with exception checks; worked example | fixed |

## Figures (each rendered at 150 dpi and checked)

| # | figure | problem | fix | status |
|---|---|---|---|---|
| F1 | periodic_periods_have_lengths | Period 7 missing; subshells listed only as "s p d" | Period 7 added; subshells named per period (4s 3d 4p etc.) | fixed |
| F2 | periodic_block_structure_periodic | Group numbers only 1, 2, 13, 18 (and 3, 12 placed inside the table); labels at \tiny (6 pt, below the 6.5 pt minimum); no H/He or lanthanoid/actinoid markers | All 18 groups and 7 periods labelled at \scriptsize; H, He, * and ** markers; block letters inside their blocks; legend for f rows | fixed |
| F3 | periodic_shielding_effective_nuclear | "net pull Z_eff" label overlapped an inner electron and the "outer e^-" label; generic, no numbers | Redrawn for sodium (+11, 2 + 8 core electrons, 3s electron), pull and push arrows labelled outside the atom, Slater value 2.2 | fixed |
| F4 | periodic_slater_s_grouping | "← electron here" overlapped the (3d) box; no 0.35 contribution shown; arrows only from two groups | Redrawn as a worked layout for Cl 3p: role, count × contribution and the sum for each group | fixed |
| F5 | periodic_atomic_radius_against | Only Li, Na, K, F, Cl labelled; Ca unlabelled | Every point labelled; period labels repositioned | fixed |
| F6 | periodic_master_periodic_trends | Two diagonal arrows drawn on the same line, labels overlapping; caption claimed Z_eff rises "across and up" but no "up" shown | Redrawn: across and down arrows, trend lists beside the table, corner notes (F, Cs) | fixed |
| F7 | periodic_isoelectronic_series_all | Ion labels struck through by the arrow; sizes not to scale; only 4 ions | Six ions (N^3- to Al^3+) drawn to scale with Z and radius; arrow below labels | fixed |
| F8 | periodic_first_ionisation_enthalpy | Only noble gases and alkali metals labelled, so the Be/B, N/O, Mg/Al, P/S dips were unlabelled; caption cited a non-existent "Section 11" | Every element labelled; the four dips drawn red; caption uses \ref | fixed |
| F9 | periodic_first_ionisation_enthalpy_9 | Wrong O and F values (C4); no value axis or tick values, so nothing could be read | Redrawn in pgfplots with value axis, labelled points and annotations for the two dips | fixed |
| F10 | periodic_magnitude_electron_gain | Value labels at \tiny; caption contained Markdown asterisks ("*less*"); only groups 16 and 17; magnitudes only | Signed values for groups 1, 16, 17, 18 (noble gases positive), every bar named and valued, S > O and Cl > F arrows, caption fixed | fixed |
| F11 | periodic_electronegativity_rises_steadily | Bar labels printed "1", "2", "3", "4" instead of 1.0, 2.0 ...; labels at \tiny | One-decimal labels at \scriptsize; period 3 and group 1 panels added (At included in group 17) | fixed |
| F12 | periodic_oxides_period_3 | White labels on the pale middle of the gradient (SiO2, Al2O3) nearly invisible | Dark labels; oxidation states and products with water added | fixed |
| F13 | periodic_diagonal_relationships_lithium | Caption claimed similar "ionic sizes and charge densities" but the figure showed no data | Pauling χ printed in every box so the cancellation can be seen; caption rewritten | fixed |
| F14 | new: periodic_radius_definitions | Text needed a picture of covalent and metallic radius | Added (Cl2: 198/2 = 99 pm; Na: 372/2 = 186 pm) | fixed |
| F15 | new: periodic_group13_14_irregularities | Group 13/14 anomalies required and not shown | Added: radius and IE down groups 1, 13, 14 with Ga < Al, Ge ≈ Si, Ga ≥ Al, Tl > In, Pb > Sn marked | fixed |
| F16 | new: periodic_successive_ionisation | Successive-IE shell evidence had no figure | Added: log-scale bars of IE1--IE5 for Na, Mg, Al | fixed |
| F17 | all 13 original figures | None was cited in the text (gate fail) | Every figure cited with Figure~\ref at the point it is to be looked at | fixed |

## Notation

| # | where | problem | fix | status |
|---|---|---|---|---|
| N1 | throughout, figures | `Z_{\text{eff}}` | `Z_\mathrm{eff}` (CLAUDE.md) | fixed |
| N2 | throughout, figures | `\Delta_{eg}H` with italic "eg" | `\Delta_\mathrm{eg}H`, consistent with `\Delta_\mathrm{r}H` | fixed |
| N3 | Ionisation enthalpy | Only "IE"; NCERT symbol absent | `\Delta_\mathrm{i}H_1`, `\Delta_\mathrm{i}H_2` defined, with IE_1, IE_2 as stated shorthand | fixed |
| N4 | Electron affinity, electronegativity | EA used without definition or sign; χ used in figure only | `A_\mathrm{e}` defined (≈ −ΔegH); χ, χ_M, χ_P defined before use | fixed |
| N5 | throughout | 88 style issues: em dashes, "i.e./e.g.", "toward", hard-coded "Chapter 4", "Section 11" | All removed; \chref and \ref used | fixed |
| N6 | Book-wide notation list | CLAUDE.md's notation section has no entries for ionisation and electron-gain enthalpy, electron affinity or electronegativity | Recommend adding: `\Delta_\mathrm{i}H` (IE as shorthand), `\Delta_\mathrm{eg}H`, `A_\mathrm{e}`, `\chi` (Pauling, NCERT one-decimal values), so ch04 and Vol II use the same symbols | fixed (already resolved: CLAUDE.md notation now has a Periodicity entry with these symbols) |

## Coherence

| # | where | problem | fix | status |
|---|---|---|---|---|
| H1 | every section | Sections began abruptly | Each part opens by saying why it comes next and leads into the following part | fixed |
| H2 | ten boxes | Empty titles | Every box titled | fixed |
| H3 | archetype 14 | A `connection` box nested inside an archetype (forbidden), duplicating the end-of-chapter connection | Removed; content merged into the single connection before the Summary | fixed |
| H4 | Summary | Empty (TODO) | Eight bold-led items and "What to carry forward" with \chref links (ch04 Born--Haber values, ch07, ch06, Vol II ch03, ch05, ch06) | fixed |
| H5 | Old misconception box | Was not a misconception (it restated the rule) | Replaced by five real misconceptions (2n^2 periods; Z_eff down a group; noble-gas radius; IE dips as "stability"; F has most negative ΔegH) | fixed |
| H6 | ch04 line 14 | ch04 says "the ionisation enthalpies and electronegativities of Chapter 3" (hard-coded number; another agent's file) | Recommend `\chref{ch:periodic}` there | fixed (already resolved: ch04 cites \chref{ch:periodic}; no hard-coded "Chapter 3") |

## Problems

| # | where | problem | fix | status |
|---|---|---|---|---|
| P1 | all 20 problem types | No \tell or \trap | Tell and a specific Trap written for each | fixed |
| P2 | 17 problems | Bare "JEE" | Decided: 16 as JEE Main (single-step recall or ranking), 0 promoted; Advanced kept only for Slater on Si, Ga < Al, IE2 ordering and the oxidation-state count | fixed |
| P3 | types 3, 11, 16 and others | Levels out of difficulty order | Reordered NEET, JEE Main, JEE Advanced; `prob:` labels renumbered (no references elsewhere in the book) | fixed |
| P4 | type 4 trap | Clarified the 0.85 rule for 3d electrons screening a 4s electron | Trap states the correct rule | fixed |
| P5 | Practice problems | 10 routine items, no numerical or Slater item | 16 graded items (added: systematic name of 119, Mg vs Al, Slater Z_eff for O = 4.55, identify Be from IE data, Mulliken for Cl data = 2.96, Tl vs In and inert pair); answers same count and order, all recomputed | fixed |

## Class-10-ready enrichment of the whole main text (2026-12-09)

Same brief as ch01 (see reviews/vol1-ch01.md). One writer. All existing content, labels and numbers kept; every new
number recomputed in Python.

| # | where | change | status |
|---|---|---|---|
| P1 | history, table | Class 10 openings; triads tested numerically (Example periodic-triad-test); Moseley's √ν law derived and used (Example periodic-moseley); locating tricky elements | fixed |
| P2 | Z_eff first | Coulomb-law toolkit, shell picture with analogy and its limits, penetration, why each Slater number has its value; Figure periodic-zeff-sawtooth; Fe 4s/3d and isoelectronic examples | fixed |
| P3 | trends and anomalies | N/O dip by exchange pairs and Be/B dip by penetration (Figure periodic-ie-dips-boxes), put in proportion; F versus Cl electron gain (attraction favours F, crowding outweighs it); Mulliken example; diagonal relationship by charge-to-radius; oxide acidity by the E–O–H picture; inert-pair balance sheet | fixed |
| P4 | toolkits | Averages and percentage difference, straight line through two points, inverse laws, undoing a square, spotting jumps with ratios | fixed |
| P5 | correctness | Old text said fluorine's valence electrons "feel the larger Z_eff"; false by Slater's rules (F 5.20, Cl 6.10). Rewritten | fixed |
| P6 | every section | Check-your-understanding box | fixed |
