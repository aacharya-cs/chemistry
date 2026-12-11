# Review log: Volume IV, Chapter 3, Groups 13 and 14: the Boron and Carbon Families

Written 2026-12-10 from scratch (owner's request: add the inorganic and practical chemistry the book lacked), to the
book's Class-10-ready manner and to CLAUDE.md, with the volume's organising rule: every fact predicted from periodic
properties first, then where the prediction fails and why. Coverage checked against the JEE Advanced 2026 syllabus
(quoted in the chapter's syllabus note) and the JEE Main and NEET (UG) 2026 syllabi.

Contents: 38 worked examples, 18 misconceptions, 10 figures, 12 problem types, 21 practice problems. Every number recomputed and every equation checked for atoms and charge in Python (standard library).
Single-chapter build 0 errors, 0 overfull boxes; stylecheck 0 issues; qualitygate PASS. Every figure rendered and
checked.

Data quoted from standard references rather than the book (spot-checked by the integrator): higher ionisation enthalpies of groups 13–14, E° for Ga, In, Tl, Sn, Pb couples, boric acid Ka, diborane and Al2Cl6 dimensions, NCERT bond enthalpies (Si–Si 297, with Vol II's measured 226 noted).

| # | where | finding | fix | status |
|---|---|---|---|---|
| 1 | whole chapter | new chapter | written and checked as above | fixed |

## Independent review (2026-12-10)

Every number recomputed and 66 equations atom-counted in Python (script kept outside the repository); every figure
rendered at 150 dpi and inspected; every data value grepped against Volumes I to IV; coverage compared with the
JEE Advanced 2026 syllabus text.

**Correctness**

| # | where | problem | fix | status |
|---|---|---|---|---|
| 1 | Problem type pbc-4, prob:pbc-4-2 | Answer 6.81 L; unrounded \(5.40/26.98 \times 1.5 \times 22.7 = 6.815\), which rounds to 6.82 | 6.82 L, with the unrounded figure shown | fixed |
| 2 | Practice answer 21 (zeolite, 2.00 g) | 0.219 g; correct value 0.2195 g, rounds to 0.220 (and twice Example zeolite-capacity's 110 mg) | 0.220 g (220 mg) | fixed |
| 3 | tab:pbc-anomalous, catenation row | Reason "no stronger bond to O to tempt it apart" is wrong: C--O (360) is stronger than C--C (348) | reworded: C--O only slightly stronger, so little to gain; Si--O (452) far beats Si--Si (as Vol II ch01) | fixed |
| 4 | fig:pbc-ns-pair-energy caption | "the heaviest elements find their s pair the hardest of all to use" contradicts the plotted data (B, C highest; Ga 4941 > Tl 4848; Ge 7713 > Pb 7164) | caption now says Tl costs more than In and Pb more than Sn, against the expected fall | fixed |
| 5 | sec:pbc-silica | "Silica makes up about a quarter of the Earth's crust" is wrong (Si is 27.7% as element; free silica far less) | silica with silicates about 95% of the crust (NCERT) | fixed |
| 6 | sec:pbc-diborane, combustion | \(-1976\ \mathrm{kJ\,mol^{-1}}\) is NCERT's figure; tables of \(\Delta_\mathrm{f}H^\circ\) give \(-2166\) (H\(_2\)O(l)) or \(-2035\) (H\(_2\)O(g)); the equation carried state symbols that the NCERT value does not match | NCERT value kept for exams (per book policy), states dropped, measured values in a note | fixed |
| 7 | sec:pbc-g14-halogens | "Every element forms MX\(_4\) by direct combination": lead with chlorine gives PbCl\(_2\) | direct combination C to Sn; PbCl\(_4\) made indirectly | fixed |
| 8 | sec:pbc-g13-halogens | "thallium gives thallium(I) halides with the heavier halogens" (TlCl\(_3\), TlBr\(_3\) exist) | thallium(I) halides are the stable products; Tl(III) chloride and bromide exist but lose halogen on warming | fixed |
| 9 | Example pbc-ranking-states | "PbCl\(_2\) is not a reducing agent at all" overclaims (hypochlorite oxidises Pb(II) to PbO\(_2\)) | "hardly a reducing agent", with the exception named | fixed |
| 10 | sec:pbc-anomalous, boron | "a cation only 20 pm across" (20 pm is the radius) | "of radius only 20 pm" | fixed |
| 11 | all other numbers | IE sums, \(E^\circ\) and \(\Delta_\mathrm{r}G^\circ\), H\(_2\)/CO/CO\(_2\) volumes, borax titrations, boric acid pH, alum, thermite, water gas, densities of diamond and graphite, C\(_{60}\) counts, silicone chain, zeolite capacity, silicate charges | recomputed: correct | fixed |

**Explanation**

| # | where | problem | fix | status |
|---|---|---|---|---|
| 12 | sec:pbc-borax | Why the tetrahedral borons carry the charge was put obscurely ("one more electron pair round it than it brought") | formal-charge reason: share of four electrons, brought three | fixed |
| 13 | Example pbc-al2cl6, Check | "three from its own bonds plus two from the dative bond" miscounts electrons | three covalent bonds (six electrons) plus the dative pair | fixed |
| 14 | sec:pbc-configurations | "group number is ten more than the number of p electrons plus two" is hard to parse | ten more than the number of valence electrons, with the two cases | fixed |
| 15 | sec:pbc-boric-acid, diol titration | glycerol called a "cis-1,2-diol" (an open-chain diol is not cis) | "OH groups that can lie on the same side (a cis-diol)" | fixed |

**Figures**

| # | where | problem | fix | status |
|---|---|---|---|---|
| 16 | fig:pbc-bf3-al2cl6 (b) | "206 pm (terminal)" leader ran across the lower-left terminal Cl label | leader moved to the bond midpoint, label clear | fixed |
| 17 | fig:pbc-co-bonding (b) | CO \(\pi^*\) lobes drawn without phase shading (not wrong, but the bonding overlap with the shaded metal \(d\) lobe is not shown) | Already resolved: figure file now shades the pi* lobes (C upper/O lower shaded) in phase with the shaded metal d lobe; rendered and checked | fixed (already resolved) |
| 18 | the other eight figures | data, atom counts, lone pairs, geometry, labels checked on the rendered page | correct and legible | fixed |

**Notation**

| # | where | problem | fix | status |
|---|---|---|---|---|
| 19 | whole chapter | stylecheck | 0 issues | fixed |

**Coherence**

| # | where | problem | fix | status |
|---|---|---|---|---|
| 20 | sec:pbc-co vs Vol IV ch07 (coordination, line ~1766) | CO binds haemoglobin "about 300 times" here and in ch10, "about 200 times" in ch07 | Already resolved: Vol IV ch07 says about 300 times (the NCERT figure; measured 200--250) | fixed (already resolved) |
| 21 | Si--Si bond enthalpy | 297 (NCERT) here, 226 in Vol II ch01 | already noted in the text; no change | fixed |
| 22 | syllabus coverage | "preparation" of silicates/zeolites and of silica gel, and a CO\(_2\) use (urea), missing | one sentence each added (zeolite A from aluminate and silicate; silica gel from sodium silicate; urea) | fixed |

**Problems**

| # | where | problem | fix | status |
|---|---|---|---|---|
| 23 | all 36 problem-type problems, 21 practice problems | letters match solutions; one defensible answer each; levels in order; answers in the same order as questions | checked | fixed |
| 24 | Practice answer 18 | "Fe--CO bond is about 300 times stronger in effect" confuses affinity with bond strength | "haemoglobin binds CO about 300 times more strongly than O\(_2\)" | fixed |

Build after fixes: 0 errors, 0 overfull boxes; stylecheck 0 issues; qualitygate PASS.
