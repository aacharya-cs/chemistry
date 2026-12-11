# Review log: Volume I, Chapter 7 (Redox Reactions)

File: `chapters/vol1/ch07-redox.tex`, figures `figures/vol1/redox_*.tex`. Review and upgrade pass, 2026-12-06.
Census before this pass: exbox 8, misconception 7, tablebox 1, derivbox 0, figures 10, words 8026.
After: exbox 9, misconception 9, tablebox 2, derivbox 1, keybox 2, problem types 21, practice 15, figures 12, words 10416.
Gate: `python3 tools/qualitygate.py chapters/vol1/ch07-redox.tex` PASS; build 0 errors, 0 overfull.

## Correctness

| # | where | problem | fix | status |
|---|---|---|---|---|
| 1 | Problem type 12 (volume strength), method and trap | Used 22.4 L mol⁻¹ (273 K, 1 atm): molarity x/11.2, normality x/5.6 | Owner decision: STP 273.15 K, 1 bar, 22.7 L mol⁻¹. Molarity x/11.35, normality x/5.675; one sentence notes the older 22.4 L convention | fixed |
| 2 | Problems 12.1, 12.2 | Answers depended on 22.4 (11.2 vol → 2 N; 5.6 vol → 1 N, 100 mL) | Recast with recomputed values (Python): 20 vol → 1.76 M, 3.52 N; 10 mL of 10 vol vs 0.100 N KMnO₄ → 176 mL | fixed |
| 3 | Section Redox and Reactivity | ΔG° = −nFE° was "stated without proof" and E° used with no definition of electrode potential, SHE or sign convention | New subsections: galvanic cells, electrode potentials and SHE, cell potential and Gibbs energy (see Explanation 1 to 4) | fixed |
| 4 | Electrochemical series vs activity series figure | Activity series lists Na above Ca, but E°(Ca) = −2.87 V < E°(Na) = −2.71 V | Text now says the difference is rate, not thermodynamics; the activity series figure is kept in its NCERT order | fixed |
| 5 | Problem 20.5 (old) | Duplicated the new worked example on Cu⁺ disproportionation | Moved to Example ex:redox-copper-disproportionation; new JEE Advanced problem 21.5 on Fe²⁺ (E°(Fe³⁺/Fe) = −0.04 V; E°cell = −1.21 V, so no disproportionation) | fixed |
| 6 | Limits paragraph, new section | Draft said acidified permanganate keeps for weeks; acid in fact speeds its decomposition | Now "a permanganate solution kept in the dark keeps for weeks", with the potentials +1.51 vs +1.23 V | fixed |
| 7 | All new numbers | — | Recomputed in Python: F = N_A e = 96 485 C mol⁻¹; Daniell 1.10 V, −212 kJ mol⁻¹, log K ≈ 37; Zn/Ag 1.56 V; Fe³⁺/I⁻ 0.23 V, −44 kJ mol⁻¹; Mg/Ag 3.16 V, −610 kJ mol⁻¹; Cu²⁺/Cu⁺ 0.16 V, disproportionation +0.36 V | fixed |

## Explanation and foundations

| # | where | problem | fix | status |
|---|---|---|---|---|
| 1 | New subsection Galvanic cells | No account of how a redox reaction yields a voltage | Daniell cell from the zinc-in-copper-sulphate observation: half-cells, electrodes, anode/cathode by chemistry, polarity reasoned from where electrons pile up, cell notation | fixed |
| 2 | Same | Salt bridge not explained | Why it is needed (charge build-up stops the flow), what it contains, which ions move which way | fixed |
| 3 | New subsection Electrode potentials | No zero of potential | Why a single potential cannot be measured; SHE as the zero (sea-level analogy); standard state; IUPAC reduction convention; Zn −0.76 V and Cu +0.34 V derived from measurements against the SHE; keybox E°cell = E°cathode − E°anode checked on the Daniell cell | fixed |
| 4 | New subsection Cell potential and Gibbs energy | ΔG = −nFE not derived | derivbox: F = N_A e; electrical work = charge × potential (IUPAC sign); dG = w_elec at constant T and p for a reversible cell, from G = H − TS and the first law; then ΔrG° = −nFE°cell, and the link to K via ΔrG° = −RT ln K | fixed |
| 5 | Same | Using E for feasibility and disproportionation not shown | Rule stated; ex:redox-daniell-energy (Daniell ΔrG°; Fe³⁺ oxidises I⁻); ex:redox-copper-disproportionation (Cu⁺ disproportionates; potentials combined through ΔG, not added) | fixed |
| 6 | Same | Scope | Says the Nernst equation, electrolysis and conductance are in the planned Class 12 electrochemistry volume; limits (kinetics; standard conditions only) stated | fixed |
| 7 | n-factor section | Why equivalents react 1:1 was asserted, not explained | Equivalents = moles × n-factor = moles of electrons; electron conservation makes them equal at the end point; added to the keybox | fixed |
| 8 | Activity series subsection | Listed rules only | Explained as a competition for electrons; why hydrogen is in the list; two weaknesses (ordering only, thermodynamics mixed with rate) that lead into electrode potentials | fixed |
| 9 | Fig. oxidation-number-bookkeeping and caption | Electron count for O = −2 not shown (lone pairs missing) | Lone pairs drawn; caption and figure give "owns 8, has 6 valence electrons, so −2" and "owns 0, has 1, so +1" | fixed |

## Figures (all audited at 150 dpi against caption and text)

| # | where | problem | fix | status |
|---|---|---|---|---|
| 1 | redox_oxidation_number_bookkeeping | Water drawn without O lone pairs, so "O two electrons over" could not be checked; bonding pairs on O overlapped the O circle | Redrawn: two lone pairs, pairs moved clear of the circle, electron-count labels | fixed |
| 2 | redox_zinc_copper_transfer | White "Cu²⁺" label on pale blue ball nearly invisible and overflowing the ball | Dark labels, equal-size balls | fixed |
| 3 | redox_nitrogen_ladder | Tick labels unsigned (5, 4, ...) unlike the text (+5); "intermediate ⇒ can disproportionate" overclaimed | Signed ticks; box says "can act as oxidant or reductant, and may disproportionate"; caption points to the E° test | fixed |
| 4 | redox_permanganate_n_factor | Three arrows left one point and ran on top of each other; used "n" (clashes with amount n and nFE) and "E" for equivalent mass (clashes with electrode potential) | Redrawn with separate, non-crossing drops labelled −1, −3, −5; "n-factor" written out; caption gives equivalent masses in words | fixed |
| 5 | redox_iodometry_logic | Step 2 showed only the iodide half, not the oxidant being reduced; step 3 lacked the thiosulphate half; equivalents line ambiguous | Each box states both halves; line reads equivalents of oxidant = equivalents of I₂ = moles of thiosulphate (n-factor 1); boxes enlarged so text clears borders | fixed |
| 6 | redox_ion_electron_method | Basic-medium step omitted "cancel H₂O"; text touched the box edge | Box text completed and box widened | fixed |
| 7 | redox_oxidation_number_method, redox_chlorine_disproportionation | Electron written italic e⁻ (text uses upright) | Upright e⁻ in all redox figures | fixed |
| 8 | redox_activity_series_daniell | One figure held two unrelated pictures; Daniell cell had no polarity, no ion movement, no half-reactions; caption claims about hydrogen were not drawn | Split. redox_activity_series: braces for "displace H₂ from dilute acids" / "do not", reducing-power arrow. New redox_daniell_cell (see 9) | fixed |
| 9 | New redox_daniell_cell | Owner asked for a labelled Daniell cell | Anode (−) and cathode (+) with half-reactions, 1 M solutions, KNO₃ salt bridge with NO₃⁻ and K⁺ moving inside its legs, voltmeter at 1.10 V, electron arrow, cell notation; electrode/label clash at 150 dpi fixed | fixed |
| 10 | New redox_hydrogen_electrode | SHE described with no picture | Zn half-cell against the SHE (Pt black in 1 M H⁺, H₂ at 1 bar), voltmeter at 0.76 V, electron direction, both half-reactions | fixed |
| 11 | Page layout near Fig. chlorine-disproportionation | Float placement left half of a page blank before Section 7.2 | Figure moved ahead of its paragraph; blank page gone | fixed |
| 12 | redox_three_definitions, redox_oxidation_number_method, redox_chlorine_disproportionation | Checked against captions: complete, legible, no overlap | none needed | fixed |

## Notation

| # | where | problem | fix | status |
|---|---|---|---|---|
| 1 | Keybox, table, Fig. permanganate | E for equivalent mass collided with E for electrode potential | Equivalent mass written in words throughout; a sentence explains why | fixed |
| 2 | Captions and figures | Bare n for the n-factor collided with amount n and the n of nFE | "n-factor" spelled out; n in nFE defined as moles of electrons per mole of reaction | fixed |
| 3 | Whole chapter | \text{cell}, \Delta G^\circ, \Delta_r G^\circ mixed | E^\circ_\mathrm{cell}, \Delta_\mathrm{r}G^\circ throughout | fixed |
| 4 | Whole chapter | Electron sometimes italic e⁻ in maths | Upright \mathrm{e}^- in chapter and figures | fixed |
| 5 | Titration relation | N means normality here, but the book notation reserves N for number of particles | Defined locally ("in this chapter N always means normality"), as ch01 uses it | fixed (already resolved, 2026-12-11: CLAUDE.md defines N as normality only in titration passages, locally) |
| 6 | STP | 22.4 | 22.7 L mol⁻¹ (see Correctness 1) | fixed |

## Coherence

| # | where | problem | fix | status |
|---|---|---|---|---|
| 1 | Opening and motivbox | Promised electrochemistry only "in Class 12" | Motivbox now lists galvanic cell, SHE, E° and ΔrG° = −nFE°cell, and points to the planned Class 12 volume | fixed |
| 2 | Ends of Parts 1 to 3 | Parts stopped without leading into the next | One linking sentence at each part boundary | fixed |
| 3 | Fig. nitrogen ladder ↔ Section cell potential | Disproportionation said to be "possible" in Part 1 but never decided | Caption and ex:redox-copper-disproportionation link the ladder to the E° criterion | fixed |
| 4 | Summary | No item on cells or potentials | Items "Galvanic cells" and "Feasibility" rewritten; carry-forward points to the Class 12 volume | fixed |
| 5 | ch01 (not this chapter) | ch01 volume-strength text and problems still use 22.4 (x/11.2, x/5.6), so the two chapters now disagree | Left for the ch01 pass (outside my files) | fixed (already resolved, 2026-12-11: ch01 uses 22.7 L throughout) |
| 6 | ch05 (not this chapter) | ch05 never states that −ΔG is the maximum non-expansion work; ch07 now derives it in a derivbox | ch07 is self-contained; ch05 could forward-reference this derivation | fixed (already resolved, 2026-12-11: ch05 defines maximum non-expansion work) |

## Problems

| # | where | problem | fix | status |
|---|---|---|---|---|
| 1 | Problem type 20 | Mixed activity-series and electrode-potential items | Split: 20 is the activity series (3 problems, new 20.3 on H₂ from acids); new type 21, "Electrode potentials, cell potential and Gibbs energy" (5 problems, NEET to JEE Advanced), each with Tell, Method and Trap | fixed |
| 2 | Practice problems | No problem on cells | New problem 15 (Mg/Ag: 3.16 V, −610 kJ mol⁻¹) | fixed |
| 3 | All types | At least two problems per type? | Checked: every one of the 21 types has at least 2 | fixed |

# Tutor-readiness pass 1 (2026-12-06)

Read front to back as a Class 11 student who has read only Vol I ch01–06. Every number and every equation in the chapter (35 equations, existing and new) was rechecked in Python for atoms and charge; all balance. Gate PASS (worked examples 9 → 15, misconceptions 9 → 10); build 0 errors, 0 overfull; 27 pages. No label renamed. Six new labels were added: `ex:redox-assign-on`, `ex:redox-tricky-on`, `ex:redox-dichromate-iodide`, `ex:redox-chlorate-disproportionation`, `ex:redox-n-factor-media`, `ex:redox-back-titration`.

## Correctness

| # | where | problem | fix | status |
|---|---|---|---|---|
| 1 | derivbox ΔG = −nFE, last paragraph | ΔrG° = −RT ln K credited to ch:equilibrium; it is derived in ch05 (sec:thermo-gibbs-energy-equilibrium) | Cited to ch:thermo with section ref; K recapped from ch:equilibrium; ln K = nFE°/RT stated, F/RT ≈ 39 V⁻¹ | fixed |
| 2 | Problem 15.2 | Used E for equivalent mass ("E = 144/3"), which clashes with E for electrode potential (the chapter itself says it avoids E) | Item replaced (see Problems 2); equivalent mass written in words throughout | fixed |
| 3 | Archetypes 9, 10, 15, 19 | Bare n, n_ox, n_red used for the n-factor, which clashes with n in nFE | Written as "n-factor" everywhere | fixed |
| 4 | Whole chapter | Recheck | All numbers recomputed (Daniell −212 kJ mol⁻¹, log K = 37.2; Fe³⁺/I⁻ −44; Mg/Ag −610; Cu⁺ +0.36 V; Fe³⁺/Fe −0.04 V; volume strength 1.76 M, 3.52 N, 176 mL; pyrolusite 78.2%; Cu 50.0%; new back titration 55.6%). No errors found in existing content | fixed |

## Explanation and foundations

| # | where | problem | fix | status |
|---|---|---|---|---|
| 1 | sec:redox-oxidation-reduction-oxygen | The three definitions were stated in two sentences, with no example of each and no electronegativity recap | Each definition has its own example (2Mg + O₂; CuO + H₂; H₂S + Cl₂; 2Na + Cl₂). In-place recap of electronegativity: definition, trend, Pauling values F 4.0 … Na 0.9, consistent with ch03. Shows why gaining O and losing H are both electron loss, wholly or partly | fixed |
| 2 | Same | "Half-reaction", "ionic equation" and "spectator ion" were used later (problems, ion-electron method) but never defined | Defined at the Zn/Cu²⁺ example; half-reactions displayed | fixed |
| 3 | Same | Common error that oxidation needs oxygen | New misconception (Na/Cl₂; O oxidised in OF₂) | fixed |
| 4 | sec:redox-oxidation-number-bookkeeping | ON defined in one sentence; rules listed; only F, O(OF₂) and peroxide explained | defbox with the counting formula ON = valence e⁻ − e⁻ owned, worked on HCl; "oxidation state" given as a synonym; why gaining electrons is called *reduction*. Every rule now has its reason from electronegativity or the octet (free element, ion, F, groups 1–2, H, O incl. superoxide and O₂F₂, halogens, sum rule). The priority order (F > groups 1–2 > H > O) is stated; the rule list was reordered to match it | fixed |
| 5 | Same | No worked example of routine assignments | New ex:redox-assign-on (H₂SO₄, NH₄⁺/NO₃⁻, CrO₄²⁻/Cr₂O₇²⁻ (chromate ⇌ dichromate is not redox), K₂MnO₄, K₄[Fe(CN)₆], treating a group as a unit) | fixed |
| 6 | Same | Tricky cases H₂O₂, OF₂, CrO₅, H₂SO₅, Fe₃O₄ appeared only in a limits paragraph or in problems; C₃O₂ was absent; what a fraction means was not explained | Paragraph on why fractions are averages; new ex:redox-tricky-on works all six from their structures (C₃O₂ +2/0/+2 → 4/3; Fe₃O₄ as FeO·Fe₂O₃). The tetrathionate example now shows the +5 count step by step and links to the thiosulphate n-factor. Limits paragraph points to the example instead of repeating it | fixed |
| 7 | ON ladder paragraph | Max/min ON rules stated without reason; the ladder's meaning for oxidant/reductant roles appeared only in the figure | Reason given (valence electrons / octet); paragraph on roles leads into the next section | fixed |
| 8 | sec:redox-oxidising-reducing-agents | Nothing on species that can act both ways | Paragraph: role read from the ladder; H₂O₂ oxidising Fe²⁺ and reducing MnO₄⁻ (both balanced); forward link to electrode potentials | fixed |
| 9 | sec:redox-types-redox-reactions | "More reactive" was undefined; only one example per type | Second examples (3Mg + N₂, 2KClO₃) with ON changes; "more reactive" defined, with a forward ref to the activity series | fixed |
| 10 | Balancing, both methods | Procedures were run-on sentences; no reason given for using H⁺/OH⁻/H₂O, or for the order of the steps | Two methodboxes; paragraphs explaining why those species (abundant, ON unchanged), why electrons come last, why the OH⁻ step is legitimate, and that the two methods must agree | fixed |
| 11 | Same | No full ion-electron equation in acid (only one half); no disproportionation balanced | New ex:redox-dichromate-iodide (used later in iodometry); new ex:redox-chlorate-disproportionation (3Cl₂ + 6OH⁻, by both methods, contrasted with cold alkali) | fixed |
| 12 | sec:redox-n-factor-equivalent | Mole, molarity, n-factor and equivalent mass from ch01 used without recap; ch01 writes equivalent mass as E | Recap paragraph with refs to sec:basic-molarity-molality-dilution and sec:basic-n-factor-equivalent; note that ch01's E is written in words here | fixed |
| 13 | Same | No worked example of the n-factor in different media | New ex:redox-n-factor-media (KMnO₄ in 3 media with normality ↔ molarity; FeC₂O₄ n-factor 3) | fixed |
| 14 | sec:redox-redox-titrations-practice | Titration vocabulary not recapped; "primary standard" undefined; reasons missing (why permanganate is self-indicating, why oxalate is warmed, why dichromate needs an indicator, why KI is in excess); Mohr's salt formula not given | Recap of the vocabulary (standard solution, equivalence point vs end point, primary standard), noting the two senses of "standard"; each reason added; Mohr's salt formula and why it is preferred to FeSO₄ | fixed |
| 15 | Same | Back titration existed only in problems | Explained, plus new ex:redox-back-titration (pyrolusite + Mohr's salt, excess titrated with dichromate; 55.6%) | fixed |
| 16 | sec:redox-galvanic-cells | Charge, current and volt were used without recap; "couple" was used before it was defined | Physics recap (coulomb, e, ampere, conventional current, 1 V = 1 J C⁻¹); redox couple defined | fixed |
| 17 | sec:redox-electrode-potentials | No picture of why an electrode has a potential; no account of how non-metal couples are measured; oxidation-potential tables in other books not mentioned | Zn/Cu charge-separation picture; inert Pt electrode for Fe³⁺/Fe²⁺ and MnO₄⁻/Mn²⁺; note on older oxidation-potential sign convention | fixed |
| 18 | sec:redox-cell-potential-gibbs | Gibbs energy and "reversible" were used with only a chref | Recap of G = H − TS, the three sign cases and reversible processes (with section refs); n in nFE explained as electrons per formula of reaction, which is not necessarily a reagent's n-factor (example 2Fe³⁺ + 2I⁻) | fixed |
| 19 | ex:redox-daniell-energy | K ≈ 10³⁷ asserted | Computed: ln K = 85.7, log K = 37.2 | fixed |

## Figures

| # | where | problem | fix | status |
|---|---|---|---|---|
| 1 | redox_hydrogen_electrode | Zinc electrode unlabelled; no polarity signs (the Daniell figure has them) | "Zn" label and −/+ terminals added; re-rendered at 150 dpi, no overlap | fixed |
| 2 | All 12 figures | Audit at 150 dpi against captions and text | All elements present and legible; nothing clipped or overlapping; every figure cited where used | fixed |

## Coherence

| # | where | problem | fix | status |
|---|---|---|---|---|
| 1 | Titrations vs electrochemistry | "Standard" is used in two senses (standard solution, standard state) | Flagged explicitly where the titration sense is introduced | fixed |
| 2 | Notation | N (normality) vs number of particles; n (amount) vs n in nFE | "N never means a number of particles here"; the recap avoids the symbol n for amount | fixed |
| 3 | Motivbox / Summary | Motivbox did not mention the titration families or back titration; the Summary lacked the ON priority order, the tricky cases, disproportionation balancing and back titration | Both updated | fixed |
| 4 | CaCO₃ misconception | Badly spaced justified line | Reworded | fixed |

## Problems

| # | where | problem | fix | status |
|---|---|---|---|---|
| 1 | Problem 4.4 (H₂SO₅) | Duplicated new ex:redox-tricky-on (d) | Replaced by H₂S₂O₈ (naive +7, true +6), cross-referenced to the example | fixed |
| 2 | Problem 15.2 (FeC₂O₄ equivalent mass) | Duplicated new ex:redox-n-factor-media (b) and used E | Replaced by KHC₂O₄: redox 64, acid–base 128 | fixed |

# Tutor-readiness pass 2 (independent, 2026-12-06)

Read cold (source and PDF together, every page at 130 dpi) before this log was opened. Every equation in the
chapter were checked for atom and charge balance in Python (all balanced); every number in text, examples,
problems and answers was recomputed (all correct to the stated figures except Correctness 1).

## Correctness

| # | where | problem | fix | status |
|---|---|---|---|---|
| 1 | derivbox \(\Delta_\mathrm{r}G=-nFE\) | \((6.022\times10^{23})(1.602\times10^{-19})\) was said to equal 96 485 C mol⁻¹; with those digits it is 96 472 | Now \(=9.65\times10^4\ \mathrm{C\,mol^{-1}}\) (96 485 with more digits) | fixed |
| 2 | sec:redox-types-redox-reactions | "Four familiar patterns and two special ones" introduced a list of five | Now "NCERT's four types (combination, decomposition, displacement, disproportionation), together with comproportionation" | fixed |
| 3 | Problem 18.2 (prob:redox-18-2) | "oxidise thiosulphate to a sulphur product": the product, and so the answer 6, was not determined by the question | Question now says "all the way to sulphate (not tetrathionate, as iodine does)" | fixed |
| 4 | Problem 3.1 (prob:redox-3-1) | "Classify 2H₂O₂ → 2H₂O + O₂" has two defensible answers (decomposition, disproportionation) | Question asks for the special redox type; solution notes that it is also a decomposition | fixed |

## Explanation and foundations

| # | where | problem | fix | status |
|---|---|---|---|---|
| 1 | Problem type 1 method | Rule order "F; group 1/2; O; H" contradicted the chapter's priority (H before O, which is why O is −1 in H₂O₂) | Reordered F; groups 1, 2; H; O, with exceptions named | fixed |
| 2 | Summary (Balancing); Problem type 5 method | ON method given as "O with H₂O, H with H⁺, check charge", contradicting methodbox step 5 (charge with H⁺/OH⁻ first, then H and O with H₂O) | Both now follow the methodbox | fixed |
| 3 | Disproportionation criterion before ex:redox-copper-disproportionation | "better oxidising agent than the product it would form on oxidation, that is, when the potential of the couple in which it is reduced exceeds ..." was hard to parse | Rewritten with Cu⁺ named: the species is the oxidised form of one couple (cathode) and the reduced form of the other (anode); disproportionates when that E°cell > 0 | fixed |
| 4 | Iodometry paragraph | Why starch is added only near the end appeared only in a figure caption, yet the Summary relies on it | One sentence in the text (brown → pale yellow; strong iodine is held back by the complex and blurs the end point) | fixed |
| 5 | Motivbox | "shows that the two answers are the same" read as activity series = E°, which the chapter does not show | Now: a positive cell potential and a negative Gibbs energy change are one test | fixed |
| 6 | Summary (Oxidation number) | Priority order omitted groups 1 and 2 | Added | fixed |
| 7 | ex:redox-daniell-energy title | "free energy" (book uses Gibbs energy) | "Gibbs energy" | fixed |

## Notation

| # | where | problem | fix | status |
|---|---|---|---|---|
| 1 | Problem type 10 trap | \(M_1V_1=M_2V_2\) used M for molarity where M is molar mass throughout | \(c_1V_1=c_2V_2\) with molarities | fixed |

## Problems

| # | where | problem | fix | status |
|---|---|---|---|---|
| 1 | Problem 5.1 (prob:redox-5-1) | In the type "Balancing by the ON method", the NEET problem asked only what H₂O₂ acts as (a Problem type 2 question) | Now: balance MnO₄⁻ + H₂O₂ → Mn²⁺ + O₂ in acid by the ON method, then name the role | fixed |
| 2 | Practice answer 14 | "used by MnO₂ 4.50 mmol = 4.50 mmol of MnO₂" skipped the 1:1 step | Spelled out (5.00 − 0.500 = 4.50 mmol oxalic acid, 1:1 with MnO₂) | fixed |

## Layout

| # | where | problem | fix | status |
|---|---|---|---|---|
| 1 | Problem types and practice | Questions split from their solutions across pages (7.30.5, 7.36.4, 7.42.2, 7.46.5); "Problem Types", a problem-type subheading and "Answers" stranded at page feet; "Types of redox reactions" ended a page on a colon | `\needspace` before every `\prob`, problem type, problem-type subheading, Answers and the Types subsection; all pages re-checked | fixed |
| 2 | tab:redox-n-factors, tab:redox-electrochemical-series | Superscripted charges crowded the row below | `\arraystretch` 1.15 / 1.1 inside the tables | fixed |
| 3 | All 12 figures | Audited against captions and text: Daniell and SHE polarity, electron flow and salt-bridge ion directions correct; ladders, brackets and flow charts complete; nothing clipped or overlapping | No change needed | fixed |

## Class-10-ready enrichment of the whole main text (2026-12-08)

Owner's request: enrich the redox chapter in the manner of the ch06 rewrite (why-first openings, `\inwords`
glosses, small-step derivations, "Maths toolkit" boxes, plan/table/check worked examples, a check-your-understanding
box per section), keeping the quality goals. Four writers, one per section, to one brief; integrated and built
together. All existing content, labels and numbers kept; every new number recomputed in Python.

| # | where | change | status |
|---|---|---|---|
| E1 | 7.1 | Class 10 hooks (CuO/H2, corrosion, rancidity); Example redox-three-definitions-test; oxidation number from electron counting (carbon ladder), method box for assigning, Examples redox-on-from-structure, redox-rule-priority, redox-peroxide-test; peroxides, fractional states, Stock notation and limits as labelled topics; Figure redox-peroxide-bookkeeping; Table redox-common-agents; Examples redox-class10-agents, redox-classify-types | fixed |
| E2 | 7.1 correctness | Old text said a fractional oxidation number is always an average over different sites; false for superoxide O2^- (identical atoms). Both cases now given | fixed |
| E3 | 7.2 | New subsection on why balancing needs a method (atoms balance for any oxalate coefficient; charge fixes it), keybox of the three conditions, LCM toolkit; basic medium two ways (Figure redox-basic-two-routes, Example redox-om-bromide-basic); disproportionation balancing; Table redox-balancing-traps; limits (H2O2 + MnO4^- balances for any ratio; 18O labelling fixes 5:2) | fixed |
| E4 | 7.3 | Why count electrons; derivation that equal equivalents follow from the balanced equation; Example redox-titr-moles-vs-equivalents; millimole and dilution toolkits; permanganate, dichromate, back and iodometric titrations with colour logic (Figure redox-titration-colours) and choice of acid; Example redox-titr-iron-ore; volume strength of H2O2 taught in the main text (22.7 L), Example redox-titr-volume-strength | fixed |
| E5 | 7.4 | Displacement as a contest for electrons (Example redox-predict-displacement); why separating half-reactions gives a current; electricity recap and Q = It, W = QV toolkit; salt bridge; cell notation; origin of potential (Figure redox-double-layer); why a reference; SHE; Figure redox-potential-ladder; reading the series; why E° is intensive; keybox ΔG° = -nFE°, log K = nE°/0.0591; Table redox-ecell-k; feasibility method box; Example redox-k-from-ecell | fixed |
| E6 | 7.4 Table of E° | Cu2+/Cu+ (+0.16 V) is flagged in the table as derived later in Example redox-copper-disproportionation (tutor note from pass 2 resolved) | fixed |
| E7 | every section | "Check your understanding" box with 4 questions and answers | fixed |
