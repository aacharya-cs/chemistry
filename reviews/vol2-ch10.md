# Review log: Volume II, Chapter 10, Amines and Diazonium Salts

File: `chapters/vol2/ch10-amines.tex`; figures `figures/vol2/amine_*.tex`. Reviewed and upgraded 2026-12-06.

Census before: ideabox 0, reactionbox 1, mechbox 0, tablebox 0, exbox 0, archetypes 7, beyondbox 1,
misconceptions 1, motivbox 0, figures 3, words 2665 (gate FAIL: 21 reasons).
Census after: ideabox 1, reactionbox 2, mechbox 3, tablebox 3, exbox 8, archetypes 7, beyondbox 2,
misconceptions 6 + 1 trapbox, motivbox 1, figures 9 (8 floats + 1 figbox in a mechbox), words 10446.
`tools/qualitygate.py`: PASS (fresh build, 0 errors, 0 overfull boxes). Nothing deleted except as logged.

## Correctness

| # | where | problem | fix | status |
|---|---|---|---|---|
| 1 | Reactions, nitrous acid, 1° aliphatic | Equation `RNH2 + HNO2 -> [RN2+] -> ROH + N2` unbalanced (H2O/H+ missing) | Rewritten `RNH2 + HNO2 -> [RN2+] --H2O--> ROH + N2 + H+`, stated as written for the alcohol; mixture of alcohols and alkenes (rearranged) explained via the carbocation | fixed |
| 2 | Beyond box on Hofmann | "Nitrene-like rearrangement" is misleading (no free nitrene; concerted migration of R as Br- leaves) | Replaced by a titled mechbox with four balanced steps (N-bromoamide, anion, concerted rearrangement to isocyanate, hydrolysis to RNH2 + CO3^2-), checked to sum to the reaction-box equation; retention and no rearrangement of R explained | fixed |
| 3 | Physical properties table | Header said molar mass 73-74, but pentane is 72.2; table untitled and uncited | Recomputed M (74.1, 73.1, 73.1, 73.1, 72.2) in Python; labelled `tablebox` with a class column, cited | fixed |
| 4 | Diazonium stability | Only resonance given; the decisive reason (aryl cation with empty in-plane sp2 orbital is very unstable) missing; no structures | Both reasons explained; new resonance figure with correct formal charges (N+ on the ring-bonded N; ring forms C=N+=N-, octets checked) | fixed |
| 5 | Nitrous acid, 3° amines | Tertiary aromatic amines (p-nitroso, JEE point) missing | Added C-nitrosation of N,N-dimethylaniline, explained by NO+ | fixed |
| 6 | Hinsberg figure / text | 1° sulphonamide "dissolves in KOH" without saying why or that acid reprecipitates it; 3° fate unstated | Text explains acidity of SO2-N-H (anion delocalised onto S=O); figure shows K salt, reprecipitation with acid, 2° insoluble in acid too, 3° amine layer dissolves in dilute HCl | fixed |
| 7 | Coupling text vs problem 6-2 | Caption said "diazohydroxide", problem said "diazotate", unexplained | Text now names both (diazohydroxide and its anion, the diazotate), with pH ranges 9-10 (phenol) and 4-5 (aniline) | fixed |
| 8 | Problem 1-1 options | "propanamine", "butanamine" are not IUPAC names | propan-1-amine, butan-1-amine; solution gives the reason | fixed |
| 9 | Practice 7 answer | Nested enumerate rendered "(a) Iodobenzene. (b)..." as one sub-item | Flattened to one line | fixed |
| 10 | Gattermann reaction | Not separately stated; NCERT point that yields are lower than Sandmeyer missing | Separate reaction-box item and explanation (Cu powder forms Cu(I) at its surface) | fixed |
| 11 | All numbers | Recomputed in Python: Hofmann, carbylamine, diazotisation, H3PO2, ethanol, KI, Balz-Schiemann, nitro, phenol equations balanced; pH 0.10 M methylamine 11.80 (quadratic; shortcut 6.5% > 5%), aniline 8.81; Kb ratio 10^6; 10^(4.22-3.38) = 6.9; 10^0.04 = 1.10; 10^4.62 = 4.2e4; Van Slyke M = 59.1 (22.7 L, STP 1 bar); practice 6 pH 11.68; 10^3.62 = 4.2e3; pKb of substituted anilines from conjugate-acid pKa | values kept or corrected as stated | fixed |
| 12 | pKb data | Checked against ch03 table (NH3 4.75; Me 3.38/3.27/4.22; Et 3.29/3.00/3.25; aniline 9.38; benzylamine 4.70; p-toluidine 8.9; p-nitroaniline 13.0) and Vol I ch06 (NH3 4.75): all consistent | no change needed to other chapters | fixed |

## Explanation and foundations

| # | where | problem | fix | status |
|---|---|---|---|---|
| 13 | Opening | No motivbox; links back/forward missing | "What this chapter does, and what it builds on" motivbox linking ch:bonding (VSEPR, hybridisation), ch:orgfound, ch:electronic, ch:equilibrium (Kb), ch:halo, ch:acids, ch:hydrocarbons, forward to ch:biomolecules, ch:polymers, ch:roadmap; opening ends on the unifying lone-pair theme | fixed |
| 14 | Structure | Pyramidal N asserted, not derived | Derived from VSEPR (four domains, lone-pair repulsion, 107/108 degrees) with link to ch:bonding; aniline's flattening explained by overlap; nitrogen inversion beyond box | fixed |
| 15 | Nomenclature | No naming section at all (NCERT/JEE syllabus item) | New subsection: alkanamine, N-locants, diamines, benzenamine, common names; worked example (5 compounds) | fixed |
| 16 | Preparation | Reaction box only; no reasons | Each method explained: electrons from metal (N +3 to -3), why ammonolysis gives mixtures (+I makes product more nucleophilic; excess NH3 statistical), nitrile +1 C, amide keeps groups, Gabriel acidity of phthalimide N-H and single alkylation, Hofmann -1 C; worked example on carbon count | fixed |
| 17 | Basicity | Bullet summary pointing to ch03; gas vs water, 2>1>3 (methyl), ethyl difference not explained | Full treatment: Kb/pKb and pKa+pKb=14 from ch:equilibrium; data tablebox; gas phase (proton affinities) vs water; solvation by N-H count and steric hindrance; why 2 degrees wins; why methyl and ethyl differ, with the candid limit (0.04 pKb units); key-idea box; misconception; worked pH example | fixed |
| 18 | Aniline's weak basicity | One line | Resonance argument (protonation destroys delocalisation), sp2 -I, benzylamine contrast; substituent table (p-OMe, p-Me, p-Cl, m-NO2, p-NO2) with -R vs -I explanation; ortho effect and N-alkylanilines as limits; ranking worked example | fixed |
| 19 | Carbylamine, nitrous acid | Stated as facts | Mechboxes: dichlorocarbene route showing why two N-H are needed; nitrosonium-ion sequence showing where 1 degree, 2 degrees and 3 degrees part company (unifies the nitrous-acid tests and diazotisation) | fixed |
| 20 | Tests | No worked example of distinguishing amines | Worked examples: three isomers C3H9N (Hinsberg, carbylamine, HNO2, b.p.) and Van Slyke nitrogen estimation | fixed |
| 21 | EAS in aniline | Anilinium meta direction asserted; para product unexplained; protection only in words | Explained: -NH3+ has no lone pair and is positive; para from the small free-aniline fraction (1 in 4e4 in 1 M acid) reacting much faster; acetanilide lone pair shared with C=O, too weakly basic to protonate, bulky; misconception box; worked example (2-bromo-4-methylaniline) | fixed |
| 22 | Diazonium replacement | Hub figure only; no reaction equations or reasons for reagents | Balanced reaction box (Sandmeyer, Gattermann, KI, Balz-Schiemann, NO2, OH, H); reasons for each reagent (Cu(I) catalysis, I- self-reducing, F- hydrated, H3PO2/ethanol oxidised); Sandmeyer radical mechanism as beyond box; multi-step worked example (3-bromotoluene); misconception (CuF/CuI, Gattermann vs Sandmeyer) | fixed |
| 23 | Coupling | Para stated, mechanism and pH reasoning thin | EAS mechanism with curly arrows, why para, pH compromise explained, ortho-coupling when para blocked, 2-naphthol test, misconception box | fixed |
| 24 | Sulphanilic acid | Zwitterion asserted | Explained (intramolecular acid-base) and its consequences (high m.p., insolubility) | fixed |

## Figures

| # | where | problem | fix | status |
|---|---|---|---|---|
| 25 | fig:amine-hinsberg-test-distinguishes | Not cited in text; no reagent/conditions shown; 1 degree box omitted salt formation and reacidification; 3 degree fate unstated | Redrawn (`\tikzfig`, no `#`): reagent node with arrows to three boxes, K salt and observations; cited | fixed |
| 26 | fig:amine-diazonium-salt-synthetic | Not cited; "Sand-meyer" hyphenated inside a box; boxes cramped; Gattermann merged without "Cu powder"; no Cu(I)/KI distinction | Redrawn on an ellipse with wider boxes, explicit Cu powder (Gattermann), "no copper needed" for KI, dry ArN2+BF4- for Balz-Schiemann, pH values for coupling; mhchem/foreach traps avoided (no `'` or `\\` in bold product); cited | fixed |
| 27 | fig:amine-azo-coupling-phenol | Not cited; showed only two products with vertical N=N, no mechanism; product names cramped | Redrawn: curly-arrow mechanism (phenoxide C=C at para attacks terminal N; N-triple-bond pi to N+; O lone pair and ring arrows), sigma complex (cyclohexadienone, sp3 C with H and N=N-C6H5), product with azo para to OH (verified opposite corners), aniline yellow; trans azo drawn; rendered at 150/300 dpi and checked | fixed |
| 28 | new fig:amine-aniline-resonance | Text described pyramidal N and aniline delocalisation with no picture | Trimethylamine pyramid with lone pair; four aniline resonance structures with negative charges only at o/p (charges positioned clear of labels after two re-renders) | fixed |
| 29 | new fig:amine-gabriel-synthesis | No picture of Gabriel synthesis | Phthalimide, K salt (N- charge clear of K+ after fix), N-alkylphthalimide, RNH2 + sodium phthalate | fixed |
| 30 | new fig:amine-hofmann-rearrangement | Rearrangement not drawn | N-bromoamide anion with three curly arrows (R-C bond to N, N lone pair to C=N, N-Br to Br) giving R-N=C=O + Br-; arrow placement adjusted so none crosses the C=O | fixed |
| 31 | new fig:amine-basicity-gas-water | Gas vs water basicity had no data picture | Two-panel bar chart: gas-phase proton affinities (NIST 854, 899, 930, 949 kJ/mol) and aqueous pKb (inverted axis) for methyl and ethyl series; truncated axis stated in caption | fixed |
| 32 | new fig:amine-acetanilide-protection | Protection sequence only in words | Aniline to 4-bromoaniline and acetanilide to 4-nitroaniline, all substituents para (checked) | fixed |
| 33 | new fig:amine-diazonium-resonance | None existed | Four resonance structures with formal charges; para charge overlapped caption, fixed with extra space | fixed |

## Notation

| # | where | problem | fix | status |
|---|---|---|---|---|
| 34 | whole chapter | Em dashes (`---`) throughout (stylecheck reported 9 issues before) | Replaced by commas, colons, sentences | fixed |
| 35 | bases | "pKb" consistency; `K_b`, `K_a`, `K_w` defined at first use in the chapter | Defined in the basicity section; pKa+pKb=14 at 298 K | fixed |
| 36 | names | N-prefixes upright; mixed common/IUPAC names | Italic *N*; IUPAC names first with common names in brackets (N-ethylethanamine (diethylamine), 4-methylaniline (p-toluidine)) | fixed |
| 37 | inline equations | Long `\mathrm{...}` equations caused 3 overfull boxes (up to 152 pt) | Split `\mathrm` groups at arrows/operators so lines can break; long chains displayed; 0 overfull | fixed |
| 38 | units | "273 K" broke across lines | Non-breaking space before K throughout | fixed |
| 39 | STP | Van Slyke example | Uses 22.7 L mol^-1 at 273.15 K, 1 bar (book decision) | fixed |

## Coherence

| # | where | problem | fix | status |
|---|---|---|---|---|
| 40 | sections | Sections began abruptly | Each section/part now opens with why it comes next (structure, then names, preparation, properties, basicity, nucleophilic reactions, ring reactions, diazonium) | fixed |
| 41 | tert-butylamine note | Classification caveat buried in prose | Turned into a misconception box | fixed |
| 42 | Summary | Missing (TODO) | Eight bold-led items and "What to carry forward" with \chref links | fixed |
| 43 | cross-chapter | Checked ch03 (basicity), ch06 (Sandmeyer/Gattermann), ch07 (phenol from diazonium), ch09 (Hofmann), ch13 (reagent and test tables): consistent with this chapter | none needed | fixed |

## Problems

| # | where | problem | fix | status |
|---|---|---|---|---|
| 44 | all 7 problem types | No `\tell` or `\trap` | Added a Tell and a real Trap to each | fixed |
| 45 | solutions | Several solutions gave only a letter | Each MCQ solution states letter and reason | fixed |
| 46 | new problems | Basicity type had no JEE Advanced item; coupling had 2 items; preparation had none at JEE Advanced | Added 1-5 (Hofmann retention, label recomputed: (S)-butan-2-amine), 2-3 (factor 4e3), 2-4 (gas vs water), 3-2 (nitrosamine), 6-3 (ortho coupling when para blocked) | fixed |
| 47 | Practice | 8 problems (< 10) | 12 problems, graded, with answers in the same order (added naming, pH of ethanamine, diazonium stability, identification of p-toluidine) | fixed |

## Owner items

| # | where | problem | fix | status |
|---|---|---|---|---|
| 48 | ch03 Section on basicity of amines | ch03 and ch10 now both tabulate alkylamine pKb values (identical numbers). Recommendation: keep both (ch03 introduces, ch10 extends), or let ch03 point forward to Table tab:amine-alkyl-data and Fig. amine-basicity-gas-water | none (other chapter) Resolved 2026-12-11: both tables kept with identical values; ch03 points forward to Table tab:amine-alkyl-data and Fig. amine-basicity-gas-water. | fixed (already resolved) |
| 49 | Fig. amine-basicity-gas-water | Gas-phase proton affinities are NIST values, not NCERT data (beyond syllabus, used only to show the trend). Recommendation: keep, as the caption flags the axis | none Resolved 2026-12-11: kept as recommended; values (854, 899, 930, 949 kJ/mol) checked against NIST; caption flags the truncated axis. | fixed (already resolved) |

## Class-10-ready enrichment of the whole main text (2026-12-09)

Same brief as Vol I ch01. One writer. All existing content, labels and numbers kept; every new number recomputed.

| # | where | change | status |
|---|---|---|---|
| N1 | preparations | Two strategies; oxidation-state ladder and balanced tin equation with a mass example; Gabriel mechanism box; Hofmann migration with 13C check and mass example; method-choice table | fixed |
| N2 | basicity | pKb comparison toolkit; solvation (Figure amine-solvation-ammonium); methylamine order quantified; aniline weakness by counting resonance structures; separation example | fixed |
| N3 | reactions, diazonium | Acylation arrow by arrow; Hinsberg as a chain of questions with method box; why aryl diazonium is stable cold (Figure amine-aryl-cation-orbital); replacement-reagent and coupling-pH examples; colour of azo dyes | fixed |
| N4 | every section | Check-your-understanding box | fixed |
