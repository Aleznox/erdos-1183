#!/usr/bin/env python3
"""Verify F(9) <= 10 for Erdos problem #1183 (union-only function).

F(n) is the largest m such that every 2-colouring of the subsets of an
n-element set (empty set included) contains a monochromatic
union-closed family of m sets.

Colouring used: by set size.  Sizes 0..9 get colours
    0 0 1 0 0 1 1 0 1 0
i.e. colour 0 = sizes {0,1,3,4,7,9}, colour 1 = sizes {2,5,6,8}.
We compute exactly, per colour, the largest union-closed family whose
member sizes lie in that colour class: 10 for colour 0, 9 for colour 1.
Hence this colouring has no monochromatic union-closed family of 11
sets, so F(9) <= 10.

Exactness: one Boolean variable per subset of the allowed sizes; for
every pair A,B a clause forces A|B to be selected when both are (or
forbids the pair when |A|B| has the wrong colour).  CP-SAT maximises
the family size and must return OPTIMAL with the stated values.
Requires OR-Tools:  pip install ortools

Controls:
  * positive: explicit families of sizes 10 and 9 attaining the maxima,
    checked directly against the definition;
  * the same encoding reproduces the known n=8 size colouring
    010011010 with maxima 8 and 8 (F(8) <= 8, previously public);
  * brute force over all families for n=4, several size words,
    agreeing with the encoding;
  * negative: flipping the colour of size 9 (word 0010011011) makes
    the colour-0 maximum exceed 10, so the check can fail.
"""
import itertools
import sys

from ortools.sat.python import cp_model

WORD9 = "0010011010"
FAM0 = [0, 224, 256, 352, 416, 448, 480, 491, 502, 511]   # sizes in {0,1,3,4,7,9}
FAM1 = [192, 248, 376, 440, 472, 488, 496, 504, 507]       # sizes in {2,5,6,8}


def max_family(n, sizes):
    sets = [s for s in range(1 << n) if bin(s).count("1") in sizes]
    idx = {s: i for i, s in enumerate(sets)}
    m = cp_model.CpModel()
    x = [m.NewBoolVar(f"x{i}") for i in range(len(sets))]
    for i, a in enumerate(sets):
        for b in sets[i + 1:]:
            u = a | b
            if u == a or u == b:
                continue
            if u in idx:
                m.AddBoolOr([x[i].Not(), x[idx[b]].Not(), x[idx[u]]])
            else:
                m.AddBoolOr([x[i].Not(), x[idx[b]].Not()])
    m.Maximize(sum(x))
    s = cp_model.CpSolver()
    s.parameters.num_search_workers = 4
    s.parameters.max_time_in_seconds = 120
    status = s.Solve(m)
    assert status == cp_model.OPTIMAL, f"not optimal: {s.StatusName(status)}"
    return int(s.ObjectiveValue())


def maxima(n, word):
    return [max_family(n, {i for i, ch in enumerate(word) if ch == c})
            for c in "01"]


def check_family(fam, sizes):
    assert len(set(fam)) == len(fam)
    for a in fam:
        assert bin(a).count("1") in sizes, (a, sizes)
    famset = set(fam)
    for a, b in itertools.combinations(fam, 2):
        assert (a | b) in famset, (a, b)


def brute_max(n, sizes):
    sets = [s for s in range(1 << n) if bin(s).count("1") in sizes]
    best = 0
    for r in range(len(sets) + 1):
        for fam in itertools.combinations(sets, r):
            fs = set(fam)
            if all((a | b) in fs for a, b in itertools.combinations(fam, 2)):
                best = max(best, r)
    return best


def main():
    # positive controls: attaining families, definition-level
    check_family(FAM0, {0, 1, 3, 4, 7, 9})
    check_family(FAM1, {2, 5, 6, 8})
    print("attaining families OK: sizes 10 (colour 0), 9 (colour 1)")

    # brute-force cross-check of the encoding at n=4
    for word in ["01010", "00110", "01001"]:
        got = maxima(4, word)
        want = [brute_max(4, {i for i, ch in enumerate(word) if ch == c})
                for c in "01"]
        assert got == want, (word, got, want)
    print("brute-force cross-check n=4 OK")

    # known n=8 colouring reproduced
    got8 = maxima(8, "010011010")
    assert got8 == [8, 8], got8
    print("n=8 control OK: maxima", got8)

    # main claim
    got9 = maxima(9, WORD9)
    assert got9 == [10, 9], got9
    print("n=9 word", WORD9, "maxima", got9, "=> F(9) <= 10")

    # negative control: one flipped size breaks the bound
    bad = maxima(9, "0010011011")
    assert max(bad) > 10, bad
    print("negative control OK: word 0010011011 maxima", bad)

    print("PASS")
    return 0


if __name__ == "__main__":
    sys.exit(main())
