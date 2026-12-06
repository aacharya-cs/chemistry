# Quality rubric: what a reader checks in a chapter

`tools/qualitygate.py` checks what can be counted (structure, minimum numbers of examples,
misconceptions, problem types and practice problems, figure citations, problem levels, style, a clean
build). This rubric is the part a careful reader has to judge. A chapter **passes** only when every
line is PASS. For a FAIL, the reviewer cites the place (`file:line`) and says what is wrong.

## A. Chemistry
1. **Correct.** No statement is wrong, misleading or overclaimed. Every number in the text, examples,
   problems and answers has been recomputed and is right; units and significant figures are sensible.
   Exam-facing statements follow NCERT where conventions differ.
2. **Reasoned.** Every rule is explained from the few underlying ideas (charge, electronegativity,
   resonance, orbital overlap, sterics, energy and entropy) at a level a Class 11–12 student can
   follow, or flagged as "stated without proof, because ...".
3. **Limits stated.** Every model says where it stops working: ideal gas, Bohr model, VSEPR, the octet
   rule, Markovnikov's rule, dilute-solution approximations, and so on.
4. **Structures right.** Every formula and drawing has correct valences, charges, lone pairs,
   stereochemistry and carbon counts; text and drawing agree.

## B. Teaching
5. **Need before definition.** Each concept is motivated before it is defined, then given a picture.
6. **Worked use.** Each major result or reaction type is applied in a worked example that shows the
   reasoning, not just the answer.
7. **Misconception named.** Each major concept has its standard misconception or trap stated and
   corrected.
8. **Flow.** Every section says why it comes next; nothing is used before it is introduced; the
   opening links back (including to the other volume) and the summary links forward.
9. **Notation and names.** Symbols and compound names follow CLAUDE.md; one symbol, one meaning.

## C. Illustration
10. **Illustrated where it helps.** Shapes, orbitals, energy profiles, mechanisms, apparatus and data
    trends have figures.
11. **Figures right.** The chemistry drawn matches the text; each caption says what to notice; labels
    are legible and don't overlap; nothing is clipped (checked on the rendered page).

## D. Problems
12. **Problem types sound.** Each has a useful Tell, a general Method and a real Trap; each problem has
    exactly one defensible answer, a final solution, and an honest level.
13. **Practice graded and answered.** Practice problems run from routine to demanding, cover the
    chapter, and every answer is given and correct.
14. **Exam coverage.** Everything the current JEE Main, JEE Advanced and NEET syllabi list for the
    chapter's topics is covered. Chapter 12 of Volume II covers topics that left the NCERT books (2022) and
    JEE Main (2024) and are not in NEET UG 2026, but remain in JEE Advanced (unchanged since 2023); it is written as full JEE Advanced content.
