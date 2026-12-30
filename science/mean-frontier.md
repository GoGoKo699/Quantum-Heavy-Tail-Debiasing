# The finite-variance endpoint and the matched frontier

This page completes [Theorem 1](debiasing.md#result-and-model). For the heavy-tail proof, see [robust projection](debiasing.md#from-failure-probability-to-an-unconditional-moment) and [randomized precision levels](randomized-level.md).

## The finite-variance endpoint

At $`p=2`$, the interval for $`\gamma`$ would be empty if one used the global growth exponent $`\kappa_2=2`$. We do not take a singular limit of the preceding construction. Instead split at the precision-dependent dimension threshold.

**High-dimensional branch.** If $`d\ge(\sigma/\varepsilon)^2`$, take $`N=\lceil(\sigma/\varepsilon)^2\rceil`$ independent classical samples and average them. The output is exactly unbiased. Independence and zero-mean cross terms give

```math
\mathbb E\left\|\frac1N\sum_{i=1}^N X_i-\mu\right\|_2^2
\le \frac{\sigma^2}{N}\le\varepsilon^2.
```

This uses $`O((\sigma/\varepsilon)^2)`$ queries.

**Dimension-dependent branch.** If $`d\lt (\sigma/\varepsilon)^2`$, then every finer target $`h_j\le h_0\le\varepsilon`$ lies in the dimension-dependent branch. In this branch $`F_2(d,\sigma/h_j)=\sqrt d\,\sigma/h_j`$ grows by exactly $`2^j`$. Repeat the geometric construction with growth exponent $`\kappa=1`$ and any $`1\lt \gamma\lt 2`$. Both series now converge and give cost $`\widetilde O(\sqrt d\,\sigma/\varepsilon)`$.

Together these cases cover $`p=2`$, including equality at the threshold, and finish the upper bound in Theorem 1.

## Lower bound and scope

Luo et al. [1, Theorem 3.10] establish the lower bound for the unbiased expected-query problem (their Problem 3.2) in the same sampling-oracle model. The admissible distributions satisfy the same central $`p`$-moment bound; the output is exactly unbiased with the same $`L^p`$ error condition. The three lower-bound regimes are $`\Omega_p(t^b)`$ for $`p\le4/3`$, $`\Omega_p(d^a t^b)`$ for $`p\gt 4/3`$ and $`d\le t^2`$, and $`\Omega_p(t^2)`$ for $`p\gt 4/3`$ and $`d\ge t^2`$. We inherit that theorem rather than deriving a new lower bound. The upper and lower bounds match in dimension and precision powers, not necessarily in logarithmic factors or leading constants.

Exact unbiasedness is a statement about the mean of the represented finite-valued distribution, **not** about additional error incurred when an unrelated continuous distribution is discretized. It uses ideal mathematical arithmetic, exact level sampling, and unbounded allowed precision as the randomly drawn level increases. Finite-precision implementations require a separate rounding and truncation analysis; formally exact unbiasedness does not automatically follow for them.

The expected query claim permits a heavy tail in the query count; there is no worst-case runtime guarantee for the exact unbiased construction. Costs of implementing the supplied oracle, complete gate complexity, fault-tolerant resources, or total runtime for returning a $`d`$-dimensional vector are outside the claim. Every ordinary sample used in robust centering and in the bounded-variance fallback is charged. Constants can deteriorate as $`p`$ approaches either endpoint of the open interval; no asymptotic limit uniform in $`p`$ is asserted.

The [vector variance theorem](vector-variance.md) strengthens the loss to mean square for p above 4/3. It uses the high-dimensional lower bound here by moment monotonicity.

## References

1. B. Luo, C. Liu, J. Allcock, S. Zhang, and J. C. S. Lui, [Quantum Speedups for Stochastic Optimization with Heavy-Tailed Noise](https://arxiv.org/abs/2607.25492), arXiv:2607.25492 (2026). See Definition 2.2, Problems 3.1–3.2, Theorems 3.4, 3.7, 3.9–3.10, and Remark 3.11. Their unbiased multilevel construction is the methodological precursor.
2. S. Senge, [LAIF: Autoresearch for the Rest of Us. A Framework for Open Computational Problems, with its Results of October and November 2026](https://arxiv.org/abs/2612.01141), Section 10.31.3 (2026). The detailed [pinned proof and scope remark](https://github.com/ssenge/LAIF/blob/eed24c0d3138b37a92e6788444067fa6929f9f9c/laif/heavy-tailed-quantum-mean-estimation/README.md) present the inherited bounded-error theorem.
3. A. Cornelissen, Y. Hamoudi, and S. Jerbi, [Near-Optimal Quantum Algorithms for Multivariate Mean Estimation](https://arxiv.org/abs/2111.09787), STOC 2022. This supplies the bounded-variance quantum estimation machinery underlying the bounded-error input.

[Return to README](../README.md)
