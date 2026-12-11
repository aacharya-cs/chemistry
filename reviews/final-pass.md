# Final consistency pass (2026-12-11)

A book-wide pass for inconsistency, incoherence and notational inconsistency, after the merge of the two physical
chemistry volumes. Nine chapter reviewers (every chapter read against CLAUDE.md; every worked example, problem
answer and quoted value recomputed or grepped), one data audit (about 350 quantity/value pairs across all chapters
and revision sheets) and one structure audit (front matter, dividers, openings, motivboxes, carry-forward
paragraphs, duplication, reading order), then targeted fixes. Status `fixed` or `owner` (judgement call, with a
recommendation). Each row is one finding or one class of findings.

## Book-wide

| # | where | problem | fix | status |
|---|---|---|---|---|
| B1 | about 30 places (Vol II ch11 x16, Vol I ch03, ch04 x3, ch08 x2, ch11 x3, ch13; Vol II ch12, ch13; Vol III ch05, ch07, ch08, ch09 x2) | A typed "Volume~I/II" right before `\chref`, which already prints the volume: the PDF read "Volume II (Volume II, Chapter 6)" | Typed volume removed or sentence reworded | fixed |
| B2 | 45 references in Vol II and Vol III | A bare `Table~\ref`/`Section~\ref`/`Example~\ref` to a label in another volume printed a bare number that reads as the current volume's | `\chref{ch:...}` added before 33 that had no chapter context in the sentence (the rest already had one) | fixed |
| B3 | Reading order after the merge (Vol I ch11, ch13; Vol II ch03, ch04, ch05) | Vol I ch09-13 spoke of Vol II as already read ("Volume II used/met/quoted"); Vol II said "stated without proof, it belongs to kinetics" or "Raoult's law is introduced here" for results now derived earlier in Vol I | Forward pointers in Vol I ch11 and ch13; back-references with section refs in Vol II ch03, ch04, ch05 | fixed |
| B4 | Duplicated full treatments | Rate law and order (Vol II ch06 toolkit vs Vol I ch11); enzyme mechanism (Vol II ch11 vs Vol I ch11); micelles and CMC (Vol I ch13 vs Vol II ch12, each citing the other as the full account); Raoult/Dalton vapour composition (Vol II ch04 vs Vol I ch09); volume strength derivation (Vol I ch07 vs ch01); mass-fraction toolkit (Vol II ch04 vs ch01) | The earlier chapter in reading order is the home (Vol I ch11 new toolkit `tk:kin-order-ratio`; ch13 micelle physics made self-contained; ch09; ch01); the later one is a short recap with `\chref` | fixed |
| B5 | Natural logarithm | Introduced in Vol I ch05 but presented as new in ch06 `sec:eqm-ln`; ch07, ch08, ch09, ch11 and the Vol I opening cited ch06 as its origin | ch05 toolkits labelled (`tk:thermo-ln-area`, `tk:thermo-ln-sums`); ch06 recalls them; citations corrected | fixed |
| B6 | Avogadro constant | Typeset `N_A` in some chapters and `N_\mathrm{A}` in others (58 places) | `N_A` throughout, as CLAUDE.md specifies | fixed |
| B7 | Part C of Vol I | Titled "...and the Gaseous State" though ch08 covers liquids too | "Equilibrium, Electron Transfer, Gases and Liquids" in the divider, part list and opening | fixed |
| B8 | Front matter | Did not mention the revision sheets or the index | One sentence added | fixed |

## Data (cross-chapter)

| # | quantity | problem | fix | status |
|---|---|---|---|---|
| D1 | Si-Si bond enthalpy | 226 in Vol II ch01 (text, arithmetic, figure) against NCERT's 297 in Vol III ch03 and its sheet | 297 (NCERT) with the measured 226 in a note; 904 - 297 = 607 recomputed; figure updated | fixed |
| D2 | F-F bond | 144 pm and 155 kJ/mol in Vol I ch04 against 143 pm and 158.8 in Vol III ch05 | 143 pm, 158.8 kJ/mol | fixed |
| D3 | First ionisation enthalpy of F | 1680 in Vol III ch05 (table and two places), against 1681 elsewhere and that chapter's own note | 1681 | fixed |
| D4 | Na second ionisation enthalpy | 4560 in Vol I ch04 (five places) and ch03 problem 9-2, against 4562 in the table and sheet | 4562; NaCl2 cycle recomputed (+2210) | fixed |
| D5 | C-O bond in an alcohol | 143 in Vol II ch08 against 142 pm (methanol) in ch07 | "142 pm in methanol" | fixed |
| D6 | C-H mean bond enthalpy | 413 in Vol II ch01 against 414 elsewhere | 414 | fixed |
| D7 | Cs ionisation enthalpy | 376 in Vol I ch04 against 374 | 374 | fixed |
| D8 | Faraday constant | 96 500 in Vol I ch10 problems beside the 96 485 keybox | Methodbox now says 9.65e4 is 96 485 rounded, as the problems use | fixed |
| D9 | Oxygen in the Earth's crust | 45.5% in Vol III ch03 against NCERT's 46.6% in ch04 | 46.6% | fixed |
| D10 | Haber conditions | 673 K, 200 atm in Vol III ch01 against about 700 K, 200 bar in Vol I ch06 and Vol III ch04 | 700 K, 200 bar | fixed |
| D11 | Ni(dmgH)2 | "dmgH", "Ni(dmg)2" in Vol III ch09 against dmgH2, [Ni(dmgH)2] in ch07 | ch07 form in ch09 and its sheet | fixed |
| D12 | Germanium melting point | 1231 K (Mendeleev table, NCERT) in Vol I ch03 against 1218 K (group table, NCERT) in Vol III ch03 | ch03 note gives the measured 1211 K; both figures are NCERT's own | owner (recommend leave) |

## Chapters (selected; every reviewer's full table is summarised)

| # | where | problem | fix | status |
|---|---|---|---|---|
| C1 | Vol I ch01 | Mole fraction, molality, colligative properties and electrolysis pointed ahead without naming the chapters (now in Vol I) | `\chref{ch:solutions}`, `\chref{ch:electrochem}` | fixed |
| C2 | Vol I ch02 | `y = mx + c` with c, m clashing with the speed of light and mass; bare R in P(r); alpha mass 7000 vs 7300; proton/electron 1840 vs 1836; Na Z_eff 2.5 vs Slater's 2.2 | Reworded or harmonised | fixed |
| C3 | Vol I ch03 | arch:periodic-4 trap contradicted itself; Al and Cl data in problems differed from the tables | Corrected to the tables | fixed |
| C4 | Vol I ch04-06 | MgO "several thousand kJ" (about 2850); methane example "ten times" (about 50); 12.5 vs 12.47 L; "1 in 75" vs 76; c used for concentration and specific heat in one example | Corrected | fixed |
| C5 | Vol I ch07-10 | ch08 ended "...and of this volume" (no longer the end); ch09 treated Vol II ch04 as already read; ch10 claimed ch11 develops overpotential | Rewritten | fixed |
| C6 | Vol I ch11-13 | Chord value 8.56e-4 (8.55e-4); N2O5 k at 318 K differs between tables (gas vs CCl4, now noted); °C in solid-state examples (now K); micelle size; "subsection after next" wrong | Corrected | fixed |
| C7 | Vol II ch03, ch04, ch06 | ch03 claimed Vol I gives ethanol's pKa (it does not); 41.8 vs 41.7 mL; K/°C mix; toolkit "scientific notation in ch:equilibrium" (it is in ch:basic) | Corrected | fixed |
| C8 | Vol II ch07-10 | ch08 promised imine reduction in ch10 (not there); ch09 "about 1%" vs 1.3%; a repeated transition sentence; Kolbe index key split in two | Corrected | fixed |
| C9 | Vol II ch11-13, Vol III ch01-02 | Historical slip (mutarotation known before Fischer); ATP activation placed on the ribosome; "DoU" undefined; Mg2+ placed in group V (it is VI); Na second IE "ten times" (nine); carry-forward promises not delivered | Corrected | fixed |
| C10 | Vol III ch03-06 | Cl2 called weaker than O2 in acid (it is stronger, +1.36 vs +1.23 V); doping cross-reference to a section that omits doping; Hall-Héroult "returns" though never introduced | Corrected | fixed |
| C11 | Vol III ch07-10 | CuSO4 dissolution enthalpy -66.5 vs -67.0 in one chapter; ZnO crossover 1200/1300 vs the computed 1235 K; Baeyer silicate statements contradicted each other; a keybox "warning" that is not in the box | Corrected | fixed |

## Owner decisions (judgement calls, left unchanged)

| # | where | question | recommendation |
|---|---|---|---|
| O1 | Vol I ch04 formal charge | `V - N - B/2` uses N (number of particles in book notation) for non-bonding electrons | NCERT's `V - L - S/2` (about 15 edits plus the sheet) |
| O2 | Vol II physical constants | ch02, ch04 give boiling/melting points in °C, ch05, ch06 in K (no single comparison mixes them) | K throughout Vol II, to match the reaction-condition rule |
| O3 | Vol I ch03 "IE" | IE used as a symbol in maths (defined; CLAUDE.md allows it only as shorthand in words) | Keep as defined shorthand |
| O4 | Vol I ch02, ch11 | U and k for Coulomb potential energy and constant in ch02; M, N as plain numbers in one ch11 derivation; V_max for enzyme rate | Keep (standard, local, defined) |
| O5 | Vol II ch12 | Plain ΔH, not Δ_r H, across Vol II | Leave unless Vol II is converted in one go |
| O6 | Vol II ch03 vs ch06 | Halide nucleophilicity in aprotic solvents "follows" vs "moves towards" the basicity order | Soften ch03 to match ch06 |
| O7 | Vol II ch08, ch09 | Rosenmund catalyst "Pd poisoned with BaSO4" (BaSO4 is the support; NCERT wording) | Leave, or "Pd on BaSO4 (partly poisoned)" in both |
| O8 | Vol II ch10 | Trimethylamine C-N-C angle 108° (NCERT) vs about 111° measured | Keep, add a measured-value note |
| O9 | Vol I ch04 / ch05 | The same two bond-enthalpy worked examples appear in both | Acceptable as a preview |
| O10 | Vol I ch12 | "n-type"/"p-type" named although doping is out of scope | Keep as one-line labels |
| O11 | Vol III ch04/ch05 | Apatite written two equivalent ways | Leave |
