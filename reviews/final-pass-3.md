# Final pass 3: deep consistency passes and illustrative figures (2026-12-13)

Owner requests: "make few more deep passes through the entire book and improve consistency, coherence,
explainability and notational consistency throughout" and "add some colorful illustrative figures, whenever appropriate".

## Round A: deep chapter passes (all 36 chapters)
Each chapter was read in full for logical gaps, unclear explanations, wrong or inconsistent values and leftover
second-person or Class-9/10 wording; fixes were made in place.

## Figures: 91 new illustrative figures
New TikZ/pgfplots figures in the book palette (`figures/volN/*.tex`, inserted with `\tikzfig`), each cited in the text
where it should be read, data recomputed, rendered and inspected. Every chapter gained figures where a picture
explains more than prose (energy ladders, flow sheets, titration and vapour-pressure curves, Hess cycles,
mechanism and structure schematics, environmental cycles).

## Round B: read-only audits
A coherence audit (duplications, forward references, missing links) and a notation audit across the book.
The canonical decisions that resulted are now recorded in CLAUDE.md ("Uniform notation decided 2026-12-13").

## Round C: applying the audits
- Reaction quantities Δ_rG°, Δ_rH°, Δ_rS° throughout (bare ΔH only for general processes and phase changes),
  including figure labels; Δ_bond H; Δ_hydrog H; Δ_i H_n instead of IE in maths.
- Boiling and melting points and conditions in kelvin (Celsius kept where the Celsius scale is the lesson);
  figure axes converted to match; R written J K⁻¹ mol⁻¹; mmHg; units in maths; thin spaces in large numbers.
- Upright −I/+R; 1°/2°/3°; angles in maths; Étard; "enthalpy" not "heat"/"energy"; % after numbers;
  acetone (propanone) and acetic acid (ethanoic acid) at first use; oxidation state = oxidation number stated.
- Worked-example sub-labels made bold run-ins (about 2000 changes) and "Solution." became "Solve.".
- Duplications given one home with recaps elsewhere: van der Waals forces (Vol I ch04), bond-enthalpy estimates
  (ch05, tables merged), vapour pressure (ch06), Z_eff (ch02), equivalents/milliequivalents (ch01), catalysis
  (ch11), Lassaigne and organic tests (Vol II ch04/ch13; Vol III ch09 now a summary table).
- Remaining Class-10 maths toolkits removed (dimensional analysis, powers and units, combining proportionalities,
  scientific notation teaching).
- Explanations corrected: HF weak acid (bond strength and hydration entropy, not anion stability), Vol I ch06 and
  Vol III ch05 aligned; values aligned (HCl b.p. 188 K, methoxymethane 248 K, Li E° −3.05 V NCERT / −3.04 measured,
  ethanol–water azeotrope 351.4 K, oxalic acid equivalence pH 8.3).

## Revision sheets, front matter, openings
All 36 sheets updated to the chapters' values and notation, and their headings standardised (Key ideas; Key
equations / Key reactions; Data to remember / Trends and orders / Tests; Common traps). Front matter "How the chapters
are built" rewritten to describe the book as it is; volume openings aligned.

## Checks
Full build 1700 pages: 0 errors, 0 undefined references, 0 overfull boxes. qualitygate 36/36 PASS; stylecheck 0
issues in 80 files; each revision sheet one page (pp. 1622–1657).

## Owner items
- The carbonyl boiling-point bar chart (Vol II ch08) now starts at 250 K, not zero, which visually enlarges the gaps.
- ch08 (Vol I) keeps Celsius in the Charles's-law teaching passages and problems whose point is the Celsius trap.
- Vol I ch08's `gas_intermolecular_forces` figure overlaps ch04's `bond_vdw_three_kinds`; both kept.
