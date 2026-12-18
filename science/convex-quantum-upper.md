# Quantum query bound for convex optimization

This page uses the [convex optimization model and projected descent inequality](convex-optimization.md#projected-descent-with-unbiased-errors). All oracle, accuracy and problem-scale assumptions are as specified there.

## Quantum query bound

At each point $`x_t`$ use the project's exactly unbiased mean estimator with an $`L^p`$ guarantee with error target $`\tau`$ and fresh randomness. If $`\tau\ge\sigma`$, a single ordinary sample suffices.

Choose parameters

```math
\eta=\frac{\epsilon}{3G^2},\quad
T=\left\lceil\frac{3G^2D^2}{\epsilon^2}\right\rceil.
```

Set the noise target by

```math
\tau^p=\frac{\epsilon}{6C_p\eta^{p-1}D^{2-p}}.
```

The three terms in the descent bound are at most $`\epsilon/2`$, $`\epsilon/3`$ and $`\epsilon/6`$, respectively. Thus the required expected gap is attained, and

```math
\tau=\left(\frac{3^{p-1}}{6C_p}\right)^{1/p}
 \epsilon^{(2-p)/p}G^{2(p-1)/p}D^{-(2-p)/p}.
```

For $`1\lt p\lt2`$ and sufficiently small $`\epsilon`$ we have $`\sigma/\tau\gt1`$. Let $`F_p(d,t)`$ denote the mean-estimation rate for accuracy ratio $`t\gt1`$. For $`1\lt p\le4/3`$ it is

```math
F_p(d,t)=t^{p/[2(p-1)]}.
```

For $`4/3\lt p\le2`$ it is

```math
F_p(d,t)=\min\{d^{(3p-4)/[4(p-1)]}t^{p/[2(p-1)]},t^2\}.
```

The per-point expected query bound holds conditionally, so the tower property gives a total of $`\widetilde O_p(TF_p(d,\sigma/\tau))`$ expected calls. Keeping the dimension-independent branch gives the following upper bounds. For $`1\lt p\le4/3`$,

```math
Q_{\mathrm{convex}}(\epsilon)\le \widetilde O_{p,D,G,\sigma}(\epsilon^{-(3p-2)/[2(p-1)]}).
```

For $`4/3\lt p\lt2`$,

```math
Q_{\mathrm{convex}}(\epsilon)\le \widetilde O_{p,D,G,\sigma}(\epsilon^{-4/p}).
```

For the uniform claim the dimension-independent branch is actually used, rather than bounding a formula whose hidden logarithms could still depend on dimension. In the [bounded-error input](bounded-error-input.md), using only the amplified classical branch on each shell has cost at most $`\widetilde O(u^{3/2}R^2/\eta_{\mathrm{shell}}^2)`$. With $`r=R/(2\sigma)\ge1`$, $`z=2\sigma/\eta_{\mathrm{shell}}`$, this is at most $`\widetilde O_p(z^2 r^{2-3p/2})`$. Neither the amplitude estimates nor the vector median-of-means sample count has a dimension factor. For $`p\le4/3`$ the power of $`r`$ is nonnegative, and the maximum allowed radius $`r=O_p(z^{1/(p-1)})`$ gives $`O_p(z^{p/[2(p-1)]})`$. For $`p\gt 4/3`$ the power is negative, giving the bound $`O_p(z^2)`$. Summing over the logarithmically many shells introduces only accuracy and confidence logarithms.

Robust projection and [randomized debiasing](debiasing.md) preserve that dimension-independent count: the finer-level costs grow as $`2^{\kappa j}`$ times a polynomial in the level $`j`$ and the original accuracy logarithm, with $`\kappa=\max\{2,p/[2(p-1)]\}`$. For $`p\lt2`$ a geometric level law with exponent strictly between $`\kappa`$ and $`p/(p-1)`$ makes both the expected call budget and the $`p`$-th error moment finite, uniformly in $`d`$. This is exactly the convergence condition of the unbiased estimator. Thus the displayed optimization upper bound hides only accuracy polylogarithms for fixed $`p,D,G,\sigma`$. The dimension-dependent estimator can improve the query count in smaller dimensions but is not needed for the uniform consequence.

At $`p=2`$ the target $`\tau`$ does not shrink with $`\epsilon`$; a fixed batch of ordinary samples has unbiased error variance at most $`\tau^2`$, so the total query count is $`O_{D,G,\sigma}(\epsilon^{-2})`$. No strict high-dimensional advantage over classical sampling follows at this endpoint.

Next: [Classical sample complexity and quantum advantage](convex-query-comparison.md).

[Return to convex model and descent](convex-optimization.md) · [Return to repository README](../README.md)
