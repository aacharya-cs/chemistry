# Review log: Volume I, Chapter 2, Structure of the Atom (`chapters/vol1/ch02-atom.tex`)

Review and upgrade pass, 2026-12-06. Every number in text, examples, problems and answers recomputed in
Python (standard library). Every figure rendered at 150 dpi and checked against its caption and the text.

Census row (tools/census.py), before -> after:
`defbox 0 -> 1, keybox 5 -> 9, ideabox 4 -> 4, tablebox 0 -> 3, derivbox 0 -> 1, exbox 1 -> 14,
archetype 22 -> 22, beyondbox 5 -> 5, misconception 3 -> 7, remarkbox 0 -> 1, motivbox 0 -> 1,
figure 23 (+1 figbox) -> 25, tikz 20 -> 21, words 8419 -> 15009`.

## Correctness

| # | where | problem | fix | status |
|---|---|---|---|---|
| C1 | Sec. Chromium/copper anomalies; Fig. chromium-moving-one | Text said "parallel-spin pairs in a subshell" rise "from 10 to 15"; that counts the 4s electron with the 3d ones and contradicts "in a subshell" (and NCERT, which counts exchanges within 3d: d4 = 6, d5 = 10). Figure labels repeated 10 and 15. | Text and figure now give 6 -> 10 exchange pairs within 3d, with the symmetry argument added. | fixed |
| C2 | Fig. radial-probability-distribution | Curves were not normalised (2s and 2p peaks drawn higher than 1s; true heights 0.19 vs 0.54) and the 2s/2p curves had a vertical drop and a rising tail near r = 13 a0 (fixed-point overflow in the TikZ plot). | Redrawn with pgfplots from the normalised hydrogen P(r) (1s peak at a0, 2p at 4a0, 2s at 5.24 a0, node at 2a0), ticks and axis labels. | fixed |
| C3 | Fig. every-orbital-radial | The "radial part" was a decaying exponential (1s-like, maximum at r = 0) multiplied by a p-type angular part: wrong for any p orbital, whose R is zero at the nucleus. | Radial part redrawn as R_2p ~ r e^{-r/2}; result labelled 2p_z with signs and nodal plane. | fixed |
| C4 | Sec. Four quantum numbers | Spin said to be "discovered from the splitting of spectral lines (Stern--Gerlach)": Stern--Gerlach splits an atomic beam, not spectral lines. | Uhlenbeck--Goudsmit (fine structure) and Stern--Gerlach (silver beam splits in two) described separately. | fixed |
| C5 | prob:atom-2-3 (was 2-2) | 100 W at 500 nm gave 2.52e20 photons/s (E rounded down); correct 2.51e20. | Corrected. | fixed |
| C6 | prob:atom-20-2 (was 20-1) | Solution contained a self-correction ("III above II? No ---"), not a final solution. | Rewritten as a decided solution. | fixed |
| C7 | Radial distribution notation | "4 pi r^2 R^2" used for the radial distribution; with normalised R this is r^2 R^2 (4 pi r^2 psi^2 holds for s orbitals only). | P(r) defined properly in the text, figure axis P(r) = r^2 R^2. | fixed |
| C8 | Sec. Orbital energies; Fig. orbital-energies-hydrogen | "3d lies above 4s" stated without qualification, contradicting the ions section (3d below 4s once occupied). | Qualified: true for the electron being added at K and Ca; ions section explains why 4s empties first. Caption marks the diagram schematic. | fixed |
| C9 | Sec. Thomson/Rutherford | No numbers for nucleus size beyond 10^-5; alpha speed missing. | Added closest-approach example (5.0 MeV alpha on gold: 45.5 fm, about 3000 times smaller than the atom). | fixed |
| C10 | Practice answer 5, all numbers | Recomputed all 16 practice answers and all 63 problem solutions; Lyman-alpha 1240/10.2 = 122 nm now noted as 121.5 nm with exact constants. | Values confirmed or corrected. | fixed |

## Explanation and foundations

| # | where | problem | fix | status |
|---|---|---|---|---|
| E1 | Opening | No hook linking to ch01; no "What this chapter does" motivbox. | Hook and motivbox added (back to ch:basic, forward to ch:periodic, ch:bonding, ch:orgfound, ch:electronic). | fixed |
| E2 | Electron, proton, neutron | Experiments stated as results (no reasoning why deflection shows negative charge, how e/m and e were measured, why the neutron was needed). | Each experiment explained; Millikan's quantisation of charge; Chadwick's reaction; table of particle properties (tab:atom-particles). | fixed |
| E3 | Rutherford | Observations and conclusions run together; limits of the model in one sentence. | Three observations each tied to a conclusion; new subsection "Why the nuclear atom needed something new" (stability and spectra crises), which motivates everything after. | fixed |
| E4 | EM radiation | Wave quantities listed without the picture; amplitude/intensity not defined. | Definitions with units and the reasoning for c = nu lambda; worked example as exbox. | fixed |
| E5 | Planck | k T used without definition; status of Planck's formula unstated. | k_B defined; "stated without derivation" with reason; photon energy per mole example (bond-energy link). | fixed |
| E6 | Photoelectric effect | Classical failure asserted, not shown; stopping potential used in problems but never introduced. | Four observations, why waves fail each, how Einstein explains each; stopping potential defined; worked example; misconception (intensity vs K_max); remark on dual nature. | fixed |
| E7 | Bohr energy and radius | "Working the algebra through" omitted the derivation; v_n used in problems but never derived. | Full derivbox for r_n, v_n, E_n, K = -E, U = 2E; keybox; He+ example; meaning of negative energy and excited-state naming. | fixed |
| E8 | Spectral transitions | n(n-1)/2 used in problems without explanation. | Counting argument, single-atom caveat, worked example (n = 4 sample). Misconception on n = infinity and crowding. | fixed |
| E9 | Successes/failures of Bohr | Short list; "why Bohr fails" not built from the experiments. | Expanded: multi-electron spectra, fine structure, Zeeman/Stark, bonding, asserted rule and wrong ground-state angular momentum, definite path; ideabox "Why Bohr's model has to go" after the uncertainty principle. | fixed |
| E10 | de Broglie | p = h/lambda postulated without motivation; experimental confirmation one clause; sqrt(150/V) used in problems only. | Motivation from photon momentum (relativity used without proof); Davisson--Germer/G. P. Thomson; accelerated-electron form; worked example (electron vs cricket ball). | fixed |
| E11 | Uncertainty | No worked use; factor h/4pi not flagged. | Worked example (electron in atom vs ball) linking to the death of orbits; "stated without proof" note. | fixed |
| E12 | Schrödinger equation | Its status was not stated honestly. | Explicit "stated without proof; believed because it reproduces Bohr's energies and explains what Bohr could not". defbox for wavefunction, probability density, orbital; ideabox of the features of the model (NCERT list). | fixed |
| E13 | Quantum numbers | Orbital angular momentum sqrt(l(l+1)) h/2pi used in problems but absent from text; ceiling of l argued vaguely; no capacity table; no worked check of allowed sets. | Added to text; ceiling linked to node count; tablebox tab:atom-shells; exbox on allowed sets; misconception (2d, 1p). | fixed |
| E14 | Orbital shapes | d orbitals described in one clause, no figure; angular parts not linked to shapes; cones of d_z2 not mentioned. | Five d orbitals described and drawn (new figure); cos theta and 3cos^2 theta - 1 linked to p_z, d_z2; worked example on node counts; misconception on lobe signs. | fixed |
| E15 | Radial probability | Defined in one clause. | Shell-volume argument, why 1s peaks at a0 though psi^2 peaks at r = 0, link to penetration. | fixed |
| E16 | Orbital energies | Z_eff and screening constant (needed by ch03) never defined; (n+l) rule given as a law. | Z_eff = Z - sigma defined with the Na example; penetration read off the radial-distribution figure; (n+l) rule stated as empirical, with its limits. | fixed |
| E17 | Hund's rule | Exchange energy and pairing energy named only. | Both explained; when pairing starts in p and d. | fixed |
| E18 | Configurations | No worked example of writing configurations or orbital diagrams. | exbox (S, Fe). | fixed |
| E19 | Ions | Why 4s empties first only asserted. | Reasoning added; Fe3+ d5 stability. | fixed |
| E20 | Magnetic moment | Spin-only formula used in two problem types but never in the text. | New subsection (para/diamagnetism, mu = sqrt(n(n+2)) BM stated without proof, table of values, worked example Cr3+). | fixed |

## Figures

| # | figure | problem | fix | status |
|---|---|---|---|---|
| F1 | thomson-s-cathode | "cathode -" label ran into the glass bulb; beam left the tube through the funnel wall above the screen; magnetic field claimed in caption but not shown. | Label moved; beam bends between plates then travels straight to land on the screen; undeflected spot marked; caption says the magnetic field is not drawn. | fixed |
| F2 | three-isotopes-hydrogen | Figure file redefined \nu (dangerous). | Macro renamed \neut. Drawing checked: 1/2/3 nucleons correct. | fixed |
| F3 | two-models-rutherford | Electron minus signs set in \tiny (below 6.5 pt). | Drawn as white bars. | fixed |
| F4 | rutherford-s-scattering | "nucleus (+)" overlapped the bounce-back and deflected paths; "most pass straight through" overlapped an arrow; bounce-back path crossed other paths. | Redrawn: labels clear with leader, bounce-back path returns beside its incoming line, alpha-particles labelled. | fixed |
| F5 | wave-quantities-light | "amplitude" label overlapped the blue wave; no axis label; "i.e." in caption. | Amplitude dimensioned to the left of the axis; "distance" axis; caption gives the 0.4 / 2.5 ratio. | fixed |
| F6 | black-body-radiation | 4000 K and 3000 K labels sat on other curves; classical label clipped at the axis edge. | Labels placed from computed curve values; classical label moved and split; caption gives Wien peaks. | fixed |
| F7 | photoelectric-effect-graph | "same slope = h" overlapped the Na line; nu0(Na) label crossed by the Cu dashed line; -phi intercept labels clipped (invisible) although the caption refers to them. | clip=false, labels repositioned; caption names metals and work functions, "schematic". | fixed |
| F8 | visible-balmer-lines | Checked: line positions linear in wavelength at 656/486/434/410 nm, colours correct. | No change needed (caption: "drawn at their true wavelengths"). | fixed |
| F9 | first-three-bohr | Side table drawn with stray rules; labels crowded. | Redrawn as a proper tabular; radii 1:4:9 verified. | fixed |
| F10 | energy-levels-hydrogen | n = 3, 4, 5, infinity labels and energy values printed on top of each other (unreadable); only 2 Lyman, 2 Balmer and 1 Paschen arrows; no ionisation energy. | Redrawn to scale (0.5 cm/eV) with leader lines spreading labels; 5 Lyman, 4 Balmer, 3 Paschen arrows; regions named; ionisation-energy arrow. | fixed |
| F11 | electron-confined-one | Energies and node counts not shown though the text relies on them. | E1, 4E1, 9E1 and interior-node counts and node dots added. | fixed |
| F12 | probability-clouds-orbitals | Three clouds overlapped one another; the 2s cloud showed no "ball, gap, shell"; labels sat inside dots. | Regenerated by a Python script sampling the true hydrogen psi^2 in a slice through the nucleus, three separate panels at one scale with a 5a0 bar, dashed 2s node circle, nodal plane. | fixed |
| F13 | quantum-number-tree | Checked: 1 + 3 + 5 leaves, m_l values correct. Text size raised to footnotesize. | fixed |
| F14 | orbital-three-orbitals | No + / - signs although the caption speaks of opposite signs; p_z lobe covered the z arrowhead. | Signs added, axes lengthened. | fixed |
| F15 | number-orbitals-per | d orbital drawn without its two nodal planes; meaningless dashed circle round s; labels overlapped after resizing. | Nodal planes dotted for p and d (d_xy, signs checked against xy); labels on three lines. | fixed |
| F16 | d-orbitals (new) | Text described five d orbitals with no figure. | New figure atom_d_orbitals.tex: d_xy, d_yz, d_xz, d_x2-y2, d_z2 (ring in cross-section) with signs. | fixed |
| F17 | orbital-energies-hydrogen | "4s" label overlapped a dotted line; hydrogen side implied a scale. | Line removed, captions/notes added; marked schematic. | fixed |
| F18 | diagonal-n-l | Red arrows crossed every subshell label (labels unreadable); caption "((n+l))". | Arrows drawn under opaque boxes, n+l value at each tail, explanatory note; caption fixed. | fixed |
| F19 | three-rules-acting | Title overlapped the energy axis. | Moved. | fixed |
| F20 | de-broglie-standing | Lived in a figbox inside a problem type although the text it illustrates is in the de Broglie section; no radius marked. | Moved to the de Broglie section as a float, radius marked, n = 4 crests stated. | fixed |
| F21 | all atom_ figures | Many labels in \scriptsize carried subscripts. | Raised to \footnotesize; every figure re-rendered and re-checked for overlaps. | fixed |
| F22 | all | 22 of 24 figures were never cited in the text. | Every figure cited where it is meant to be looked at. | fixed |

## Notation

| # | where | problem | fix | status |
|---|---|---|---|---|
| N1 | throughout | Rydberg constant written R_H (italic H) and bare R in prob 9-1. | R_\mathrm{H} everywhere; text notes R is the gas constant. | fixed |
| N2 | photoelectric, Bohr, de Broglie | Electron mass written m, clashing with general mass m. | m_e for the electron. | fixed |
| N3 | Planck | kT (Boltzmann) written k, the same letter as the Coulomb constant in the Bohr derivation. | k_B for Boltzmann; k defined as 1/4 pi eps0 inside the derivation only. | fixed |
| N4 | Bohr radius | Angstrom only. | pm first (book convention), angstrom given as exam equivalent. | fixed |
| N5 | magnetic moment | n used for unpaired electrons and for the principal quantum number. | Stated explicitly where the formula is introduced and in the trap. | fixed |
| N6 | throughout | 110 em dashes, 7 "toward", 4 "i.e./e.g.", one hard-coded "Section 7". | Removed / British spelling / \ref. stylecheck 0 issues. | fixed |

## Coherence

| # | where | problem | fix | status |
|---|---|---|---|---|
| H1 | section openings | Sections did not say why they come next; Rutherford's crisis was not carried into the light and Bohr sections. | Each section opens with its question and closes leading into the next; Bohr's postulates refer back to the new Rutherford-limits subsection. | fixed |
| H2 | boxes | 15 boxes with empty titles (4 ideabox, 5 keybox, 5 beyondbox, 1 exbox); ideabox duplicates (two near-identical "quantum numbers are not arbitrary" boxes). | All titled; duplicate merged into the features ideabox. | fixed |
| H3 | "Worked example:" paragraphs | Inline worked examples (600 nm, He+). | Converted to exbox. | fixed |
| H4 | Series table | In a notepanel. | tablebox tab:atom-series with first-line and limit wavelengths. | fixed |
| H5 | connection box | Nested inside archetype 10 (boxes must not nest). | Moved to the end of the duality section. | fixed |
| H6 | Summary | Empty (TODO). | Seven bold-led items and "What to carry forward" with \chref links. | fixed |
| H7 | cross-chapter data | Checked against ch03 (half-filled 2p dip, Z_eff) and ch01 (Dalton, u, chlorine 35.5). | Consistent. | fixed |

## Problems

| # | where | problem | fix | status |
|---|---|---|---|---|
| P1 | all 22 problem types | No \tell and no \trap in any type. | Written for each. | fixed |
| P2 | levels | 16 problems at bare "JEE"; levels out of order in types 2, 3, 5, 6, 7, 9, 11, 12, 13, 14, 15, 18, 19, 20, 21. | Each decided (mostly JEE Main; tennis-ball and 1 kg-ball items NEET), reordered NEET -> JEE Main -> JEE Advanced, prob: labels renumbered (no external references existed). | fixed |
| P3 | type 22 | 22-1 duplicated 21-2 (Mn2+). | Replaced by Ti3+ (3d1). | fixed |
| P4 | Practice | 10 routine items, no isotones, photoelectric, uncertainty, magnetic moment or hydrogen-like identification. | 16 graded problems with answers in the same order, all recomputed. | fixed |

## Class-10-ready enrichment of the whole main text (2026-12-09)

Same brief as ch01 (see reviews/vol1-ch01.md). Two writers (particles to light; spectra to configurations). All
existing content, labels and numbers kept; every new number recomputed in Python.

| # | where | change | status |
|---|---|---|---|
| A1 | particles, models | Class 9 opening; Thomson e/m derived (Example atom-thomson-em), Millikan in steps (Figure atom-millikan-oil-drop), canal rays and Chadwick's reasoning; Rutherford observation/conclusion table; force, reciprocal and electronvolt toolkits | fixed |
| A2 | light | Interference as evidence for waves; ultraviolet catastrophe in words; photoelectric apparatus (Figure atom-photoelectric-apparatus), classical-delay example, two-point determination of h | fixed |
| A3 | spectra, Bohr | Rydberg toolkit; physics toolkit (circular motion, Coulomb, KE and PE); Bohr derived in six steps (Figure atom-bohr-force-diagram), a0 and v1 from constants; guided reading of the series | fixed |
| A4 | quantum model, configurations | Orbit versus orbital (Figure atom-orbit-versus-orbital, Table atom-orbit-vs-orbital); meaning of each quantum number; reading orbital drawings; filling rules with reasons and limits (Mo, W, Nb, Pd); 15 new examples | fixed |
| A5 | correctness | Rutherford analogy rescaled (mustard seed in a 150 m stadium); closest approach "at least about 3200 times"; m_e division shown with the precise e/m | fixed |
| A6 | correctness | Cold hydrogen absorbs only Lyman (UV) lines, not the visible Balmer lines; text and Figure atom-visible-balmer-lines caption corrected | fixed |
| A7 | note | v1 = 2.188e6 m/s; the exam value 2.18e6 kept in the keybox, Summary and problems (NCERT policy), precise value given in a note | fixed (already resolved: matches the NCERT-first data policy in CLAUDE.md; exam value 2.18e6 in keybox, Summary, problems, precise 2.188e6 in the derivation note and the de Broglie example) |
| A8 | every section | Check-your-understanding box | fixed |
