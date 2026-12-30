# Reproducible checks of the unbiased transfer

Run from the repository root with Python 3 (standard library only):

```sh
python verification/check_unbiased_transfer.py
python verification/check_vector_variance.py
```

The recorded deterministic output is in [output.txt](output.txt).

The [vector test](check_vector_variance.py) enumerates 283 ordered pilot triples. It integrates the conditional vector and the clock's first two moments analytically for each occupied shell, keeping the original shell probabilities. Empty shells contribute zero. It checks an exact translation of the input, a point mass and four rare outliers. The shared-center risk shown for 16 repetitions follows from the conditional variance identity. The [clock tests](https://github.com/GoGoKo699/Quantum-Mean-Variance-Threshold/blob/f49ab59d1484eed9607ffcf239fcb082e891797e/verification/check_trigger.py) separately reconstruct the sine distribution and conditional search cost.

The original script uses local notation a = science b, c = science a, and beta = science gamma. Its examples may choose alternate sufficient constants rather than the exact constants displayed in the general proofs.

This is a set of exact algebra checks and finite, synthetic examples supporting the mathematical argument. It does **not** simulate the coherent sampling oracle, bounded-error quantum mean-estimation algorithm, or quantum projected-SGD implementation; it cannot establish asymptotic query complexity or the theorem by testing. The general proofs carry those claims.

## What is checked

- **Rate regimes:** Write `a = p/[2(p-1)]` and `c = (3p-4)/[4(p-1)]`. The script checks `2c+a = 2` and the transition at `p = 4/3` exactly. In logarithmic coordinates `x = log2(s), y = log2(d)`, the growth test is `log2 F_p(d,s*2^j) - log2 F_p(d,s) <= kappa*j`, where `kappa = max(2,a)`. It includes both sides of `d = s^2` and scales that cross this boundary. These identities hold algebraically for the continuous regimes; the program tests a finite rational grid.
- **Level probabilities:** For `1 < p < 2`, the geometric rate `w_j = (1-r)*r^(j-1)` must satisfy `2^(-p/(p-1)) < r < 2^(-kappa)`. The corresponding `beta = -log2(r)` obeys `kappa < beta < p/(p-1)`. The script checks the exponent signs exactly and constructs a valid dyadic `r` by exact rational comparisons for each tested `p`. Thus a geometric level draw can use repeated exact Bernoulli trials (a finite fixed number of fair bits per trial), but the number of trials is unbounded. Negative exponential cost and moment exponents ensure convergence even in the presence of polynomial factors from logarithmic overheads.
- **The p = 2 boundary:** In the low-dimensional branch, the scale-growth exponent is exactly 1 and `1 < beta < 2` is feasible; starting there and reducing tolerance cannot leave that branch. At high dimension an iid empirical mean with `N = ceil(s^2)` has variance at most `sigma^2/N`.
- **Robust reference and projection:** All ordered five-sample tuples are enumerated under three finite distributions, including a rare, very distant outlier. Majority-radius implications and the probability union bound are checked exactly with rational arithmetic. For the integration bound, `C_z = 21*3^(2p)` is sufficient because the upper-tail integral can be split at `3*sigma`. Floating-point evaluations of real powers check the resulting moments and projection inequality. Projection is exercised on a synthetic estimate whose good outcome lies within `t/4` and bad outcome can be arbitrarily far away, including cases where the true mean lies outside the reference ball. The constants are conservative, not optimized.
- **Exact toy telescoping:** For `p = 2` use independent `H_j = mu + 2^(-j)*B_j`, with `B_j ~ Bernoulli(1/2)` and `w_j = 2*3^(-j)`. The correction has mean -1/2 and second moment 9/4; the sum including the independent baseline is exactly unbiased with second central moment 9/4. A hypothetical per-level cost `2^j` gives total expected cost 7. The finite enumeration is compared to these rational geometric sums.
- **Fractional-moment toy:** For `p = 3/2`, the example `H_j = mu + 4^(-j)/3` and `r = (20/101)^2` gives exact rational correction p-moment 2020/5841; the tail ratio is 101/160 per level. The mesh ratio 4, used only in this toy, changes the two geometric convergence thresholds to `4^(-3) < r < 4^(-2)`. This verifies the correction moment, not equality in the generic bound for the whole estimator.
- **Convex application and classical obstruction:** The original p-th moment method's exponent `2+(2-p)*kappa/p` gives the exponents in the comparison calculation, including 4/p above 4/3. The vector test checks the sharper exponent 2 in that regime. The gap of the original method from the classical `p/(p-1)` exponent is positive for all tested `p < 2`. A rare scalar gradient example checks the centered p-moment and rarity scaling. For a finite cap on the all-zero path, the exact probability of seeing a rare event is `q` times the expected number of queries before the hit or cap. The proof extends this identity/bound to arbitrary stopping via nonnegative sums, not via numerical truncation. The two affine objectives' average loss on an indistinguishable zero transcript is `theta*D/2`. Choosing `theta = 8E/D` makes hit probability at least 3/4 necessary for expected loss at most `E`.

## Tail accounting is essential

In the first toy, setting the correction to zero for `J > 12` produces exactly 1/8192 residual bias. The omitted correction's absolute first moment is `2^(-12)` and second moment is `(9/4)*(3/4)^12`. The infinite ideal estimator is unbiased because the expectation series is absolutely summable and telescopes, not because this finite calculation approximates it visually. The toy's explicit tail laws test that distinction. A fixed maximum level or rounded arithmetic in a real implementation can introduce bias; the theoretical construction permits an unbounded random level, exact arithmetic, and finite *expected* query count.

The source and these tests cover the same finite-valued sampling and moment-model assumptions as the accompanying proof; there is no claim about finite-precision gate count or wall-clock performance.
