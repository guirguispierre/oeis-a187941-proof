# oeis-a187941-proof

Proof of the conjecture in [OEIS A187941](https://oeis.org/A187941):

```text
a(n) = 2^n only if n is prime or n = 1.
```

Here `a(n)` is the least positive integer having exactly `n` even divisors.

## Proof

Let `n` be composite, and choose any nontrivial factorization

```text
n = r s,   r > 1, s > 1.
```

Consider

```text
N = 2^r 3^(s-1).
```

A positive divisor of `N` is even exactly when its exponent of `2` is one of `1,...,r`. Independently, its exponent of `3` is one of `0,...,s-1`. Hence `N` has exactly

```text
r s = n
```

even divisors.

Moreover,

```text
N / 2^n
  = 2^r 3^(s-1) / 2^(rs)
  = (3 / 2^r)^(s-1)
  < 1,
```

because `r >= 2` implies `3/2^r <= 3/4 < 1`, and `s-1 >= 1`. Therefore

```text
N < 2^n.
```

Since `a(n)` is the least integer with exactly `n` even divisors,

```text
a(n) <= N < 2^n.
```

Thus `a(n)` cannot equal `2^n` for composite `n`. Equivalently, if `a(n)=2^n`, then `n` is not composite, so `n` is prime or `n=1`. This is exactly the stated conjecture. ∎

## Finite check

`verify.py` demonstrates the construction exactly for composite `n <= 500` and independently recomputes the first 20 displayed OEIS terms by divisor enumeration. Run:

```sh
python3 verify.py
```

The finite check is evidence only; the short proof above is universal.

## Status audit

As of November 27, 2026, the public OEIS entry still labels the statement as a conjecture. A focused web search found no prior independent proof. The argument is elementary; the result is the resolution of this specific long-unremarked OEIS conjecture, not a new method.

No OEIS editors or other external people have been contacted from this repository.
