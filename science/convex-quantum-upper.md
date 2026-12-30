# Quantum query bound for convex optimization

This page uses the [convex optimization model and projected descent inequality](convex-optimization.md#projected-descent-with-unbiased-errors). All oracle, accuracy and problem-scale assumptions are as specified there.

## Quantum query bound

## Sharp uniform bound above 4/3

For 4/3 < p < 2 form a fresh [unbiased estimate with finite variance](vector-variance.md) at each iterate, targeting σ/2 in root mean square. This takes constant expected calls for fixed p, conditionally on the entire past. Use new pilots for each point. At p = 2 use a single ordinary sample. In either case the conditional mean is s(x) and the conditional second moment is bounded by M² = G² + σ².

Expanding squared distance to a minimizer after a step and using nonexpansiveness of projection gives the averaged gap bound

```math
\mathbb E[f(\widehat x)-f(x^*)]\le\frac{D^2}{2\eta T}+\frac{\eta M^2}{2}.
```

Indeed the expected cross term uses the exact conditional subgradient. Convexity bounds each gap by its inner product with the displacement from the minimizer. Sum the distances telescopically and apply convexity to the average. Take η = D/(M√T) and T = ⌈D² M²/ε²⌉. The target gap ε costs O(ε⁻²) expected calls for fixed problem scales. At p = 3/2 this improves the p-moment route's exponent from 8/3 to 2.

### Why the worst dimension requires quadratic work

Set R = D/2 and fix 0 < c ≤ min(G,σ). For small ε choose k = ⌊(cR/(4ε))²⌋. On the k-dimensional ball of radius R, take hidden signs s and the affine objective f(x) = c⟨s,x⟩/k. Return c sᵢ eᵢ for a uniformly chosen coordinate i at every point. The gradient norm is c/√k and the centered sample norm is c√(1−1/k). A reversible sampler prepares a uniform index, obtains its sign with one bit lookup and writes the indicated vector, retaining the index and sign as garbage. Its inverse reverses this with one lookup. No other objective information is supplied.

Write y for the negative of the output point divided by R. The gap is

```math
\frac{cR}{\sqrt{k}}\left(1-\frac{\langle s,y\rangle}{\sqrt{k}}\right).
```

Thus expected normalized correlation is at least 3/4. For a worst-case expected budget Q, truncate after T = ⌈4Q⌉ calls and output zero on timeout. Markov's inequality and ‖y‖ ≤ 1 leave correlation at least 1/2, including for uniformly random s.

Purify the capped computation, keep outcome records and pad stopped branches by identities. Each lookup has entries affine in the signs. Induction on the calls, using sᵢ² = 1, writes the final state as

```math
\psi_s=\sum_{|S|\le T}\left(\prod_{i\in S}s_i\right)u_S,\qquad\sum_S\|u_S\|^2=1.
```

The norm identity follows by averaging over signs. Multiplication by the reported coordinate yᵢ on the output register defines an observable Yᵢ with Σ Yᵢ² ≤ I. The argument also applies to a general measurement by retaining its outcome in a dilation. Orthogonality of the sign products gives

```math
\begin{aligned}
\mathbb E\langle s,y\rangle
&=2\,\mathrm{Re}\sum_{S,i\notin S}\langle Y_i u_S,u_{S\cup\{i\}}\rangle\\
&\le 2\sqrt{\sum_{S,i}\|Y_i u_S\|^2}\sqrt{\sum_A |A|\,\|u_A\|^2}\\
&\le 2\sqrt T.
\end{aligned}
```

Here coefficients of degree above T are zero. Comparing with √k/2 gives T ≥ k/16 and Q = Ω(ε⁻²). This lower bound concerns the worst case over dimensions. It uses bounded inputs and does not follow just by citing an unbiased mean lower bound for an optimization task.

## Comparison with the p-th moment method

The following calculation keeps the earlier p-th moment route. It also covers 1 < p ≤ 4/3, where a uniformly finite-variance unbiased oracle is unavailable.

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

Robust projection and [randomized debiasing](debiasing.md) preserve that dimension-independent count: the finer-level costs grow as $`2^{\kappa j}`$ times a polynomial in the level $`j`$ and the original accuracy logarithm, with $`\kappa=\max\{2,p/[2(p-1)]\}`$. For $`p\lt2`$ a geometric level law with exponent strictly between $`\kappa`$ and $`p/(p-1)`$ makes both the expected call budget and the $`p`$-th error moment finite, uniformly in $`d`$. This is exactly the convergence condition of the unbiased estimator. Thus the displayed optimization upper bound hides only accuracy polylogarithms for fixed $`p,D,G,\sigma`$. The finite-variance argument above supersedes this upper bound for 4/3 < p < 2.

At $`p=2`$ the target $`\tau`$ does not shrink with $`\epsilon`$; a fixed batch of ordinary samples has unbiased error variance at most $`\tau^2`$, so the total query count is $`O_{D,G,\sigma}(\epsilon^{-2})`$. No strict high-dimensional advantage over classical sampling follows at this endpoint.

Next: [Classical sample complexity and quantum advantage](convex-query-comparison.md).

[Return to convex model and descent](convex-optimization.md) · [Return to repository README](../README.md)
