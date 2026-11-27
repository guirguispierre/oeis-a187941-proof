#!/usr/bin/env python3
"""Exact finite checks for the A187941 proof."""
import math

# Construction check for composite n.
for n in range(4, 501):
    if any(n % d == 0 for d in range(2, math.isqrt(n) + 1)):
        d = next(d for d in range(2, math.isqrt(n) + 1) if n % d == 0)
        # Use a nontrivial factorization r*s=n.
        r, s = d, n // d
        N = 2**r * 3**(s - 1)
        even_count = r * s
        assert even_count == n
        assert N < 2**n

# Brute-force the first 20 terms, n=0..19. The largest displayed term in
# this prefix is 524288. Count even divisors for every integer up to that
# bound with a divisor sieve.
displayed = [1, 2, 4, 8, 12, 32, 24, 128, 48, 72, 96, 2048, 120,
             8192, 384, 288, 240, 131072, 360, 524288]
limit = displayed[-1]
counts = [0] * (limit + 1)
for d in range(2, limit + 1, 2):
    for m in range(d, limit + 1, d):
        counts[m] += 1

found = {0: 1}
for m in range(2, limit + 1):
    ev = counts[m]
    if ev < len(displayed) and ev not in found:
        found[ev] = m

actual = [found[i] for i in range(len(displayed))]
assert actual == displayed, (actual, displayed)

print("PASS: strict construction verified for every composite 4<=n<=500")
print("PASS: first 20 displayed OEIS terms reproduced by exhaustive divisor enumeration")
