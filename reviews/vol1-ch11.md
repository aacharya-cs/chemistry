# Review log: Volume III, Chapter 3, Chemical Kinetics

Written 2026-12-10 from scratch (owner's request: add the Class 12 physical chemistry the book lacked), to the
book's Class-10-ready manner (why-first openings, `\inwords` glosses, small-step derivations, Maths toolkits,
plan/table/check worked examples, misconceptions, limits, a check-your-understanding box per section) and to
CLAUDE.md. Coverage checked against the NCERT Class 12 textbook and the JEE Main, NEET (UG) and JEE Advanced
2026 syllabi (Part B chapters: JEE Advanced 2026 syllabus only, quoted in the chapter's syllabus note).

Contents: 28 worked examples, 16 misconceptions, 10 figures, 10 problem types, 17 practice problems. Every number recomputed in Python (standard library). Single-chapter build 0 errors, 0 overfull
boxes; stylecheck 0 issues; qualitygate PASS. Every figure rendered and checked.

Data quoted from standard references rather than derived (spot-checked by the integrator): N2O5 Arrhenius data (Ea 103 kJ/mol), H2O2 activation energies (75 and 56 kJ/mol), ³²P half-life 14.3 d; illustrative rate data labelled as such.

| # | where | finding | fix | status |
|---|---|---|---|---|
| 1 | whole chapter | new chapter | written and checked as above | fixed |

## Independent review (2026-12-10)

Every number in the text, examples, tables, problem solutions and practice answers recomputed in Python (standard
library; script kept in the reviewer's scratch folder): the N2O5 concentration table (k = 6.2e-4 s^-1), all average,
chord and tangent rates, the (1 - 1/N)^N limits, the brute-force step products, every first-order k, t1/2, t90/t99,
the radiocarbon ages, the SO2Cl2, N2O5 and di-tert-butyl peroxide pressure problems, the sucrose polarimetry
(including the predicted final/initial rotation ratio -0.314 from +66.5, +52.7, -92.4), the Arrhenius table (1/T,
ln k columns), a least-squares fit of the six N2O5 points (slope -1.238e4 K, Ea 102.9 kJ/mol; the two "read from the
line" points of the example lie on that fit), every two-temperature Ea and k, the Boltzmann fractions, the Maxwell
tail areas of the figure (0.73% and 1.40%), the collision-theory estimate, the catalyst factors and the
Michaelis-Menten data. **No wrong numerical answer was found.** Equations checked for atom balance. Data agree with
the rest of the book (C-14 5730 y, Vol I ch02; collision frequency 7e9 s^-1, Vol I ch08; specific rotations, Vol II
ch11; Delta_f G(diamond) +2.9 kJ/mol). Coverage checked against the JEE Advanced 2026 kinetics text (rates, order and
molecularity, rate law, half-life, differential and integrated laws for zero and first order, Arrhenius, homogeneous
and heterogeneous catalysis, activity and selectivity, enzyme catalysis and mechanism) and NCERT Class 12 unit 3:
nothing missing.

| # | where | problem | fix | status |
|---|---|---|---|---|
| **Correctness** | | | | |
| 1 | Ex. kin-graph-order, Check | Said the concentration fell "a little more than halving" from 20 to 40 min; 0.0633/0.1125 = 0.563, so more than half is left: a little *less* than halving (the conclusion, t1/2 a little over 20 min, was right) | wording corrected, ratio explained | fixed |
| 2 | Sec. kin-heterogeneous, Activity | "activity rises from group 5 to group 11, with the maximum around groups 7 to 9" contradicts itself (NCERT's own wording) | rewritten: rises from group 5 to a maximum at groups 7-9 and falls towards group 11, with NCERT's phrase quoted and the reason (early metals bind too strongly, Cu/Ag too weakly) | fixed |
| 3 | Sec. kin-enzymes, Characteristics | "Enzymes survive in the cold, which is why food is frozen and not boiled for storage": misleading (vegetables are blanched in boiling water before freezing precisely to destroy enzymes) | rewritten: cold slows enzymes and microbes without destroying them; blanching destroys enzymes for good | fixed |
| 4 | Beyond box, second-order reactions | "2R -> P with rate k[R]^2" then 1/[R] = 1/[R]0 + kt: true only if k is defined by -Delta[R]/Delta t; with the rate of reaction defined per equation (keybox earlier) it is 2kt | law now stated for -Delta[R]/Delta t = k[R]^2, with the factor 2 for 2R -> P noted | fixed |
| 5 | Ex. kin-collision (b) | Asked for "the rate of reaction" but answered the rate of loss of molecules (twice the rate of reaction for 2X -> products) | question now asks the rate at which molecules are used up at the start; check says "starting rate" | fixed |
| **Explanation** | | | | |
| 6 | Derivation, first-order law without calculus, step 2 | Only kt = 1 was shown; the general e^{-kt} was "stated without proof" though one line of algebra gives it | added: N = M kt turns (1 - kt/N)^N into [(1 - 1/M)^M]^{kt} -> (e^{-1})^{kt}; only the definition of e is taken on trust | fixed |
| 7 | Zero-order derivation, half-life formulae, pressure tables, two-temperature Arrhenius derivation | checked step by step: sound, every step followable by a Class 11 student | none | fixed |
| **Figures** (all ten rendered at 150 dpi and inspected) | | | | |
| 8 | Fig. kin-collision-orientation | The three H of CH3Br were drawn one directly above C (90 degrees to C-Br, even leaning towards Br) and two to the left: not a tetrahedral umbrella, and in (a) the "backside" was not clearly between the H atoms | H atoms moved to about 110 degrees from the C-Br axis on the side away from Br (two in plane, one partly behind C) in both panels; header comment updated | fixed |
| 9 | Fig. kin-catalyst-profile | The dotted reactant-level guide line ran through the label "intermediate with catalyst" | guide line broken around the label | fixed |
| 10 | Figs. conc-time-tangent, two-step-profile, half-life, straight-lines, energy-profile, maxwell-energy, arrhenius-plot, michaelis-menten | data, labels and captions checked against the text (tangent points 1.892 M and 0.524 M; tail areas; fit line; Vmax 4, KM 2): correct, legible, no overlaps | none | fixed |
| **Notation** | | | | |
| 11 | Ex. kin-sucrose-rotation; practice answer 16 | Rotation angles written r0, rt, r_inf while r is the chapter's symbol for a rate (r_av, r2/r1) | renamed alpha_0, alpha_t, alpha_inf (the book's symbol for rotation, as [alpha]_D in Vol II ch11) | fixed |
| 12 | Sec. kin-radioactive | Activity A and the Arrhenius factor A share a symbol in one chapter | one-sentence note that the activity A is not the Arrhenius A | fixed |
| 13 | Book-wide | Activation energy is italic E_a here and in Vol II ch03, ch05, ch08, ch09 but upright E_\mathrm{a} in Vol III ch05 (surface, 3 places) and Vol II ch11 (1 place) | Already resolved: no upright E_\mathrm{a} left anywhere in chapters/vol*/; Vol III ch05 and Vol II ch11 use italic E_a | fixed (already resolved) |
| **Coherence** | | | | |
| 14 | Whole chapter | Opening hook, motivbox with links back (Vol I thermo, equilibrium, gases; Vol II halo) and forward (surface); each section opens with why and closes leading on; no contradictions with other chapters found | none | fixed |
| **Problems** | | | | |
| 15 | All 10 problem types and 17 practice problems | Each answer recomputed; letters match reasons; one defensible answer each; levels in order; answers in the same order as questions | none | fixed |
| 16 | prob:kin-1-3 (JEE Advanced) | Honest within its type (hardest of the three) but closer to JEE Main difficulty | Already resolved: prob:kin-1-3 is now labelled JEE Main (levels NEET, JEE Main, JEE Main) | fixed (already resolved) |
