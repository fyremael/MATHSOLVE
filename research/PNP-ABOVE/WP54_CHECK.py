"""Exhaustive small controls: optional branch and restriction-complete acquisition."""
from functools import lru_cache
from itertools import product

def add(span, x):
    return frozenset(span | {a ^ x for a in span})

def closure(rows):
    span = frozenset({0})
    for x in rows:
        span = add(span, x)
    return span

def check():
    cases = states = choices = 0
    for mask in range(256):
        rows = frozenset(x for x in range(8) if mask >> x & 1)
        full = closure(rows)
        rank = len(full).bit_length() - 1
        @lru_cache(None)
        def visit(span, fuel, calls):
            nonlocal states, choices
            states += 1
            assert span <= full and calls <= 3
            if not fuel:
                assert span == full
                assert calls <= min(3, rank + 1)
                return
            outside = rows - span
            if not outside:
                assert span == full
                assert calls + 1 <= min(3, rank + 1)
                return
            for x in outside:
                choices += 1
                new = add(span, x)
                assert len(new) == 2 * len(span)
                visit(new, fuel - 1, calls + 1)
        visit(frozenset({0}), 3, 0)
        cases += 1
    optional_cases = yes_cases = 0
    for mask in range(256):
        def v(w): return bool(mask >> w & 1)
        def optional(b,w): return not b or v(w)
        def marked(b,w): return int(optional(b,w) and b)
        assert optional(False,0)
        full = closure(marked(b,w) for b,w in product((False,True),range(8)))
        assert full == (frozenset({0,1}) if mask else frozenset({0}))
        assert closure([marked(False,0)]) == frozenset({0})
        if mask:
            yes_cases += 1
            assert full != closure([marked(False,0)])
            for b,w in product((False,True),range(8)):
                if marked(b,w):
                    assert v(w)
        optional_cases += 1
    print(f"PASS {cases} row sets; {states} reachable span/fuel/call states; {choices} arbitrary pivot choices; {optional_cases} optional truth tables ({yes_cases} witness-bearing)")
if __name__ == "__main__":
    check()
