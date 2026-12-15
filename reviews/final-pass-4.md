# Final pass 4: careful read of the whole book, and an explanation pass over Volume I (2026-12-15/16)

Owner requests: "make one more careful pass through the whole book" and "make a careful pass through all of the
background chapters in physical chemistry to ensure that all concepts are properly explained". Detailed per-group
reports were kept in the session scratchpad; the substantive changes are listed here.

## Round 1: careful read of all 36 chapters and revision sheets
Every number in worked examples, problem-type solutions and answers was recomputed; MCQ letters, answer counts,
references and the seams left by d2dfbf5 were checked. About 90 targeted fixes, among them:
- **Chemistry errors:** anhydrous CuSO4 white "because no ligands" (sulphate is a weak-field ligand; Vol III ch07);
  Bi "more electronegative than H" (1.9 < 2.1; Vol III ch04); S placed in N's group (prob:pno-1-1); asbestos as a
  single-chain silicate (double chain; Vol III ch03); anhydrous Na2CO3 called washing soda (Vol III ch01); "every
  disproportionation is a decomposition" (Vol I ch07); magnetite ferrimagnetic (Vol III ch08); the eight-neighbour
  bcc metal called close-packed (Vol I ch12); Wurtz trap blamed close boiling points (Vol II ch05); Ag2SO4
  "insoluble" (sparingly soluble; Vol II ch04); benzylamine basicity argued backwards (Vol II ch10); 1,4-diene
  for 1,3-diene (sheet v2-ch12); Born–Haber caption "every step uphill" (Vol I ch04).
- **Numbers:** oxalic acid end point pH 8.5 -> 8.3 (Vol III ch09); 0.300 x 22.7 rounding (Vol III ch03); 10^5/60
  check (Vol II ch12); 3 x 120 - 208 = 152 (sheet v2-ch03); Ellingham ΔrS range includes Ag (Vol III ch08); visible
  range 1.8-3.1 eV (Vol III ch02); C≡C π-bond split 266/225 (Vol II ch01); freezing point of water stated where the
  answer depends on it (Vol I ch09).
- **History:** Wien's law deduced, not measured; "laws of combination" not Dalton's; gallium found 1875, after
  Mendeleev's prediction.
- **Seams from d2dfbf5:** dangling "derivation above" pointers, symbols no longer defined (R, T, N_A, ZPE
  symbols), references to removed toolkits and boxes, part introductions in ch11 updated for the new sections.

## Round 2: explanation pass over Volume I (ch01-ch13)
Each concept checked for why, definition, picture, derivation, worked use, misconception and limits; the sections
added in d2dfbf5 brought up to standard; every Vol II/III recap of a Vol I chapter checked against what that chapter
actually teaches, and missing material added to Vol I. Main additions:
- ch01: combustion analysis, eudiometry (general equation), equivalent mass, valency and Dulong–Petit, hardness as
  ppm CaCO3.
- ch02: flame tests, why absorption is a band, spin-forbidden d–d jumps (Mn2+), exchange energy picture, magnetism
  (Gouy balance, BM, origin of sqrt(n(n+2))); black solids need a band (correction).
- ch03: Pauling scale with worked H–Cl example; carbon's successive ionisation enthalpies; inert-pair misconception.
- ch04: HSAB grounded in LiI + CsF; ZPE numbers reconciled; inductive-effect fall-off; inner-d hybrids; dπ–pπ in
  sulphate; Drago's and Bent's rules with reasons; three-centre bonds derived (new figure), 3c-4e bond in XeF2;
  hyperconjugation counting.
- ch05: hydrogenation enthalpy and isomer stability (butenes); entropy of mixing derived; free-particle entropy rule;
  RT as thermal energy scale; neutralisation of weak acids and HF; size rules worked numerically.
- ch06: distribution law and extraction derived; species fractions derived; Pauling's oxoacid rules with example;
  dissolving salts in acid with K values; metal aqua ions as acids (worked pH); oxide ion as Lewis base.
- ch07: energy-cycle derivations explained step by step; Li/Na cycle gap attributed correctly (rounded NCERT
  hydration enthalpies, not entropy; Vol III ch02 aligned); carbon oxidation-number rule stated.
- ch08: distance laws of intermolecular forces derived; anion hydration and polarisability; Dalton's law and
  volume fractions; vapour pressure of solids (sublimation); sqrt(2) in the mean free path.
- ch09-10: charge density and hydration; ion-pair separation vs dielectric; heterolysis needs a polar solvent;
  naked anions; steam-distillation masses as w; membrane potentials; counting ions by conductivity; refining,
  local cells, anodising.
- ch11: isotope effect (new figure, worked kH/kD), Hammond postulate, kinetic vs thermodynamic control, chain
  counting, negative activation energy, thermodynamic vs kinetic stability (inert/labile), Fe3+ catalysis,
  autocatalysis.
- ch12-13: band formation (new figure), gap trends, carriers as an equilibrium, doping, exchange and domains,
  Curie/Néel; interstitial compounds (PdH_x, C in Fe), impurities and zone refining; froth flotation from wetting,
  chemisorption of H2 on Ni, catalyst poisons.

## Also
Copyright page (all rights reserved) added behind the title page; README copyright section; PDF subject metadata
names all three volumes.

## Checks
Full build 1753 pages: 0 errors, 0 undefined references, 0 overfull boxes. qualitygate 36/36 PASS; stylecheck 0
issues in 80 files; each revision sheet one page.

## Owner items
- Vol III ch09 sulphide Ksp table (ZnS 6e-22, NiS 4e-20) may differ from NCERT's printed values (NCERT lists NiS
  about 4.7e-5); the footnote is now neutral.
- Freezing point of water: 273.15 K recommended throughout, with 273.0 kept only in the NCERT table.
- "Class 11/12 physics" (Vol I ch02) and "Class 12 mathematics" (ch05) kept as syllabus statements.
- Propan-2-ol isotope effect quoted as "about six to seven" (Westheimer, about 6.7): worth confirming.
