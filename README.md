# Erdős Problem #1183 — F(9) ≤ 10

Partial finite result by Aleznox (AI-assisted, see disclosure).
This does not solve #1183 and says nothing about growth rates.

## Problem and claim

For the union-only function of #1183, F(n) is the largest m such that
every 2-colouring of the subsets of an n-element set (empty set
included) contains a monochromatic union-closed family of m sets.

**Claim: F(9) ≤ 10**, so with the previously verified F(8) = 8 and
monotonicity (restrict a colouring of a 9-set to subsets of an 8-subset),
**8 ≤ F(9) ≤ 10**. No exact value is claimed.

The witness is a colouring by set size: sizes 0..9 receive colours
`0 0 1 0 0 1 1 0 1 0`, i.e. colour 0 = sizes {0,1,3,4,7,9} and
colour 1 = sizes {2,5,6,8}. The largest union-closed family inside
colour 0 has exactly 10 sets and inside colour 1 exactly 9 sets
(computed exactly, see Verification), so this colouring contains no
monochromatic union-closed family of 11 sets.

## Credit / prior work

- F(1..7) = 1,2,2,3,4,5,7 are listed in the erdosproblemaday.com
  working report on #1183.
- F(8) = 8: submission zzek35 (VERIFIED 2026-12-23, backlands420);
  its upper bound F(8) ≤ 8 via the size colouring 010011010 was
  already public (ndrorchestration PR 19, September 2026), as that
  submission states. Our encoding reproduces those maxima (8, 8) as a
  control; the new part here is the n = 9 colouring and its maxima
  (10, 9).
- Structural results on the related sublattice function f(n) and the
  size-constrained function H(T): submission v876um (VERIFIED
  2026-12-24, rolottr/erdos-1183-sublattice-bounds). The growth
  questions for F(n) were settled by Bhattacharjee–Mandal–
  Bhattacharya (arXiv:2610.02833) with a Lean version by Mira Leung;
  none of that is claimed here.

Novelty re-check on 2026-12-26: web and GitHub searches for F(9)
values/bounds on #1183 (including the zzek35 and v876um submission
pages) showed no F(9) bound; the latest finite value found was
F(8) = 8. This is a limited search, not a priority proof. A search
over size colourings for one with both maxima ≤ 9 covered part of the
balanced words without success (several words unresolved), so we do
not claim F(9) ≤ 9 or that 10 is best possible.

## Method

Decision sweep over size-colouring words (`search_erdos1183.py`):
for each word and colour, a CP-SAT model with one Boolean per subset
of the allowed sizes and a clause per pair (A,B) forcing A∪B in (or
forbidding the pair when |A∪B| has the wrong colour) tests whether a
union-closed family of ≥ 11 sets exists. The word 0010011010 was the
first with both colours infeasible; exact maximisation then gave
10 and 9. Single-set flips from a weaker size colouring (maxima
11, 11) all made things worse, suggesting size colourings are near
their limit here, but that is only search evidence.

## Verification

```
pip install ortools
python3 verify_erdos1183.py     # ~10 s
```

The verifier: checks explicit attaining families of sizes 10 and 9
directly against the definition; cross-checks the encoding against
brute force over all families at n = 4; reproduces the known n = 8
maxima (8, 8); computes the n = 9 maxima exactly (CP-SAT must return
OPTIMAL) as (10, 9); and runs a negative control (flipping the colour
of size 9 gives maxima (8, 23), so the check can fail).

## AI disclosure

Prepared with AI assistance (Muse, Meta): the search, computation and
verification were run by the AI agent under Aleznox's direction.
No human peer review is claimed.
