# Classical comparison and dimension-independent quantum query advantage

We compare the [quantum query upper bound](convex-quantum-upper.md#quantum-query-bound) against classical sample access under the same [convex model and moment assumptions](convex-optimization.md#problem-and-oracle).

## Classical sample complexity

The same descent inequality applied to raw samples $`g_t=Y(x_t)`$ gives an upper bound. Choose

```math
\eta=\min\left\{\frac{\epsilon}{3G^2},\left(\frac{\epsilon}{3C_pD^{2-p}\sigma^p}\right)^{1/(p-1)}\right\}.
```

Use

```math
T=\left\lceil\frac{3D^2}{2\eta\epsilon}\right\rceil .
```

Every term in the gap bound is at most $`\epsilon/3`$ and the sample count is $`T=O_{p,D,G,\sigma}(\epsilon^{-p/(p-1)})`$.

**Matching rare-event lower bound.** This rate is necessary in the worst case even for affine functions and arbitrary adaptive, randomized algorithms with variable stopping times. Take $`K`$ to be the Euclidean ball of radius $`D/2`$ in any dimension $`d\ge1`$. Let

```math
f_\pm(x)=\pm a x_1,\quad a=4\epsilon/D,
```

where $`\epsilon`$ is sufficiently small that $`a\le G`$. The oracle at each point returns $`0`$ with probability $`1-q`$ and $`Y_\pm(x)=\pm(a/q)e_1`$ with probability $`q`$, where

```math
q=\left(\frac{2a^p}{\sigma^p}\right)^{1/(p-1)}\le\frac{1}{2}.
```

Here $`e_1`$ is the first coordinate unit vector. The mean equals the correct gradient, and the centered moment satisfies

```math
\mathbb{E}\|Y_\pm(x)\mp ae_1\|_2^p
=a^p[(1-q)+(1-q)^p q^{1-p}]
\le 2a^p q^{1-p}=\sigma^p.
```

These are finite-support oracles. If finite binary encodings are required, choose a dyadic $`a`$ between $`4\epsilon/D`$ and $`8\epsilon/D`$, and a $`q`$ that is a power of two between the displayed target value (computed from that $`a`$) and twice it; the constraints still hold for small enough $`\epsilon`$ and the rate is unchanged.

The minimizers lie at opposite ends of the first coordinate. Expected gap at most $`\epsilon`$ in both instances requires

```math
\mathbb{E}_+[\widehat x_1]\le-D/4,\qquad
\mathbb{E}_-[\widehat x_1]\ge D/4.
```

Since outputs satisfy $`-D/2\le\widehat x_1\le D/2`$, their distributions must have total variation distance at least $`1/2`$. Couple the two runs using the same private randomness and independent shared Bernoulli trials for their calls. Until the first rare event, sample values, chosen points, stopping decisions and outputs agree. If $`N_+`$ is the random sample count on the plus instance, the probability that the coupled runs see a rare event before stopping is at most

```math
\mathbb{E}_+\left[\sum_{j=1}^{N_+}\mathbf{1}_{\text{rare at }j}\right]
=q\,\mathbb{E}_+N_+ .
```

The equality follows by conditioning on the past before each call: requesting call $`j`$ is decided before its Bernoulli trial. Thus the coupling bounds the output total variation distance by $`q\mathbb{E}_+N_+`$, giving $`\mathbb{E}_+N_+\ge1/(2q)`$. This is an $`\Omega_{p,D,G,\sigma}(\epsilon^{-p/(p-1)})`$ worst-case expected-query lower bound, uniform over dimensions. Together with the upper bound, the classical sample complexity of the problem class is

```math
\Theta_{p,D,G,\sigma}(\epsilon^{-p/(p-1)}).
```

## Consequence and limits

| Fixed noise exponent | Quantum worst case over dimensions | Classical worst-case expected queries |
| --- | --- | --- |
| $`1\lt p\le4/3`$ | $`\widetilde O(\epsilon^{-(3p-2)/[2(p-1)]})`$ | $`\Theta(\epsilon^{-p/(p-1)})`$ |
| $`4/3\lt p\lt2`$ | $`\Theta(\epsilon^{-2})`$ | $`\Theta(\epsilon^{-p/(p-1)})`$ |
| $`p=2`$ | $`\Theta(\epsilon^{-2})`$ | $`\Theta(\epsilon^{-2})`$ |

Subtracting the first quantum exponent from the classical exponent gives $`(2-p)/[2(p-1)]\gt0`$; subtracting the second gives $`(2-p)/(p-1)\gt0`$. Thus each fixed $`p\lt2`$ admits a strict polynomial query improvement in all dimensions, including dimensions growing as accuracy increases. The first row uses the p-th error moment. The [quadratic rate](convex-quantum-upper.md#sharp-uniform-bound-above-43) requires only constant expected work per step above 4/3. Its constant can diverge as p decreases to 4/3.

Luo et al. established the projected quantum stochastic gradient framework and descent inequality, together with a low-dimensional speedup using their earlier estimator. The change here is to provide a dimension-independent expected-query exactly unbiased mean estimator with the required centered moment bound. Neither the projected update nor the descent analysis is claimed as a new optimization algorithm.

The comparison is between a coherent sampler/inverse and a classical sample oracle, not elapsed time or equal physical access costs. The affine sign argument gives a matching worst-dimension quantum bound for p above 4/3. The first row is an upper bound only. No gate count, output handling, projection costs, finite-precision implementation, oracle construction, physical runtime, or worst-case duration of the randomized estimator follows from this argument. Its exact conditional unbiasedness and moment guarantee assume ideal arithmetic. The classical lower bound does not apply if other information about the objective or its slope is provided separately.

[Return to quantum query bound](convex-quantum-upper.md) · [Return to convex model and descent](convex-optimization.md) · [Return to repository README](../README.md)
