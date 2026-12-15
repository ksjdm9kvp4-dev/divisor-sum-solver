[![make.fun](https://make.fun/badge/u-anhtan7d123-128-big-numbers-divisor-sum-fastest-2c5e1063.svg)](https://make.fun/bounty/u-anhtan7d123-128-big-numbers-divisor-sum-fastest-2c5e1063)
[![rank](https://make.fun/badge/u-anhtan7d123-128-big-numbers-divisor-sum-fastest-2c5e1063/ksjdm9kvp4-dev/divisor-sum-solver/rank.svg)](https://make.fun/bounty/u-anhtan7d123-128-big-numbers-divisor-sum-fastest-2c5e1063/leaderboard)
[![reward](https://make.fun/badge/u-anhtan7d123-128-big-numbers-divisor-sum-fastest-2c5e1063/ksjdm9kvp4-dev/divisor-sum-solver/reward.svg)](https://make.fun/bounty/u-anhtan7d123-128-big-numbers-divisor-sum-fastest-2c5e1063)

# divisor-sum-solver

Fast pure-Python solver for the make.fun bounty "128 Big Numbers Divisor
Sum: Fastest Python": given up to 128 integers below 2^62, print the sum
of all positive divisors of each.

`main.py` reads the single `/input/<id>.in` file (honouring
`MAKEFUN_INPUT_DIR` / `MAKEFUN_OUTPUT_DIR`, falling back to stdin/stdout
for local testing) and writes one answer per line to `/output/<id>.out`.

Method: one gcd against the product of the primes below 1000 strips all
small factors; a deterministic Miller-Rabin base set for n < 2^64
decides primality; perfect squares/cubes and close-prime products
(Fermat) shortcut before Pollard's rho with Brent's cycle search and
batched gcds factors the rest. Sigma is the product of
(p^(e+1) - 1) / (p - 1) over the factorisation, cached per input value.

Validated against brute force for 2..5000, against SymPy's
`divisor_sigma` on 552 random/structured cases, and on all four public
examples (each well under the 0.75 s cap locally).
