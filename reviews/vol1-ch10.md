# Review log: Volume III, Chapter 2, Electrochemistry

Written 2026-12-10 from scratch (owner's request: add the Class 12 physical chemistry the book lacked), to the
book's Class-10-ready manner (why-first openings, `\inwords` glosses, small-step derivations, Maths toolkits,
plan/table/check worked examples, misconceptions, limits, a check-your-understanding box per section) and to
CLAUDE.md. Coverage checked against the NCERT Class 12 textbook and the JEE Main, NEET (UG) and JEE Advanced
2026 syllabi (Part B chapters: JEE Advanced 2026 syllabus only, quoted in the chapter's syllabus note).

Contents: 30 worked examples, 18 misconceptions, 9 figures, 10 problem types, 17 practice problems. Every number recomputed in Python (standard library). Single-chapter build 0 errors, 0 overfull
boxes; stylecheck 0 issues; qualitygate PASS. Every figure rendered and checked.

Data quoted from standard references rather than derived (spot-checked by the integrator): extra electrode potentials (SCE 0.242 V, Ag/AgCl 0.197 V, AgCl/Ag 0.22, O2/OH⁻ 0.40, H2O/H2 −0.83 and others), ion conductivities (NCERT plus standard tables), Shedlovsky KCl data; persulphate 1.96 V (NCERT) with 2.01 V in a note.

| # | where | finding | fix | status |
|---|---|---|---|---|
| 1 | whole chapter | new chapter | written and checked as above | fixed |

## Independent review (2026-12-10)

Every number in the text, the 30 worked examples, the 30 problem-type solutions and the 17 practice answers was
recomputed in Python (standard library); all equations were checked for atom and charge balance. Every `\ref`/`\chref`
in the chapter resolves to a label in the book. Data cross-checked against Vol I ch05 (fuel cell -237.1/-285.8 kJ),
ch06 (Ka ethanoic 1.74e-5, methanoic pKa 3.75, Kb NH3 1.77e-5, Ksp AgCl 1.8e-10, AgI 8.3e-17, BaSO4 1.1e-10,
Ag2CrO4 1.1e-12), ch07 (Table tab:redox-electrochemical-series: Zn -0.76, Cu +0.34, Ag +0.80, Fe2+/Fe -0.44,
Fe3+/Fe2+ +0.77, Mg -2.36, Pb -0.13, Na -2.71, K -2.93, Li -3.05, O2/H2O +1.23, Cl2 +1.36, Br2 +1.09, I2 +0.54,
MnO4- +1.51; Ni -0.25 from ex:redox-measure-e) and Vol IV (Sn -0.14, S2O8 +1.96, O2/OH- +0.40, Al -1.66, Mg -2.36,
H2O/H2 -0.41 at pH 7). No disagreement found. All nine figures rendered at 150 dpi and inspected.

| # | where | problem | fix | status |
|---|---|---|---|---|
| | **Correctness** | | | |
| 1 | Sec. conductivity (after tab:echem-conductivities) | "A metal conducts about ten million times better than a strong salt solution"; table gives Cu 5.9e7 against 1 M KCl 11.1 S/m, a factor of about 5e6. Ions called "thousands of times heavier than an electron" (K+ is about 7e4 times) | "some five million times better than a molar salt solution"; "tens of thousands of times heavier" | fixed |
| 2 | Sec. measuring conductivity | "about 1000 reversals per second" and "a current that reverses a thousand times a second": 1 kHz AC reverses 2000 times a second | "about 1000 cycles per second (1 kHz)"; "reverses two thousand times a second" | fixed |
| 3 | Sec. Kohlrausch, comment on tab:echem-ion-conductivities | "the small, highly charged lithium and sodium ions": Li+ and Na+ carry a single charge, like K+; Li+ is not in the table | "the small sodium ion (and lithium, smaller still) ... although all three carry the same charge ... charge concentrated in a small volume" | fixed |
| 4 | keybox Debye--Hückel--Onsager | "A ... is the same for all electrolytes of one type" contradicts the later statement that theory gives A = 94 for KCl specifically (Onsager's A contains a term in Λ°) | "depends ... above all on the charge type; NCERT treats it as the same for all electrolytes of one type, and it differs only slightly between them (the full theory adds a small term in Λ°)" | fixed |
| 5 | Sec. battery criteria | "The Nernst equation explains the second requirement on the list": steady voltage is the first requirement listed | "the first requirement on the list, a steady voltage" | fixed |
| 6 | Faraday-constant paragraph | "Faraday's own measurements showed that 96 500 C ... 9 g of aluminium": overclaim (Faraday did not electrolyse aluminium; the number is modern) | "a fixed quantity of electricity always releases one equivalent mass; in modern terms 96 500 C deposit ..." | fixed |
| 7 | ex:echem-protection (c) | "iron rusts, faster still, since the gap is larger": corrosion rate is not set by the EMF alone | "the larger gap gives the cell a larger EMF, and the attack is usually more severe than with tin" | fixed |
| 8 | whole chapter | all numerical results (Nernst, ΔG, K, Ksp, Kw, pH, κ, Λm, Λeq, α, Ka, Kb, s, Faraday masses and volumes at 22.7 L, fuel-cell efficiency, rusting EMF) | recomputed: all correct to the quoted figures | fixed |
| | **Explanation** | | | |
| 9 | Sec. ionic atmosphere | "the thickness of the ionic atmosphere shrinks in proportion to 1/√c" (ambiguous) | "is proportional to 1/√c" | fixed |
| | **Figures** | | | |
| 10 | fig:echem-electrode-types (b) | label "H⁺(aq)" centred at x = 0.42 ran into the left wall of the beaker | anchored west at (0.08, 0.16), clear of the wall and the jacket; re-rendered | fixed |
| 11 | the other eight figures | checked: electron directions and supply polarity (galvanic/electrolytic, CuSO4, fuel cell), Wheatstone balance condition against the arm layout, Nernst-plot line values and zero crossing (log Q = 0.51), KCl points and weak-acid curve (from Ka 1.74e-5), dry-cell and rust-drop labels | no change needed | fixed |
| | **Notation** | | | |
| 12 | whole chapter | p lower-case, 22.7 L at STP, no Greek in \mathrm, British spelling, no em dashes | stylecheck 0 issues | fixed |
| | **Coherence** | | | |
| 13 | data | KCl Λ° 149.9 (measured, Shedlovsky) against 73.5 + 76.3 = 149.8 from the ion table; KNO3/NaNO3 145.0/121.6 measured against 144.9/121.5 from the table | differences are rounding of measured against NCERT ionic values; left as is | fixed |
| | **Problems** | | | |
| 14 | prob:echem-4-3 | "the acid is ethanoic acid": a Ka of 1.8e-5 does not identify the acid | "a value typical of ethanoic acid (1.74e-5)" | fixed |
| 15 | prob:echem-5-2 | Ksp(AgI) 8.4e-17 said to be "in agreement with" Table tab:eqm-ksp-values, which gives 8.3e-17 | "close to the 8.3e-17 of the table (the difference is the rounding of the potentials)" | fixed |
| 16 | all problem types and practice | single defensible answer, letters match solutions, levels NEET < JEE Main < JEE Advanced honest, 17 answers in order | checked; no change | fixed |
