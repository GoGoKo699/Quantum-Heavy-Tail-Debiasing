# Quantum Heavy-Tail Debiasing

**Question.** Can a reusable quantum sampling oracle estimate the mean of a heavy-tailed vector exactly without bias, at the same query frontier as a high-probability estimate?

We establish an upper bound matching the known lower bound in all dimension and tail-index regimes, up to logarithmic factors. The main step is to control the full error moment of a bounded-error estimator, then randomize its precision level with a decay law compatible with both the error and the expected query cost. A consequence is an all-dimensional query advantage for convex stochastic optimization at every fixed tail index strictly below two.

## Principal results

Let a finite-valued random vector $X$ in $\mathbb R^d$ have mean $\mu$ and centered $p$-th moment at most $\sigma^p$, for $1\lt p\le2$. We have coherent access to its sampler and inverse, including arbitrary normalized auxiliary states. We count calls to either oracle; measuring a sample is also charged.

For accuracy $0\lt\varepsilon\lt\sigma$, put $t=\sigma/\varepsilon$ and

```math
b=\frac{p}{2(p-1)},\qquad
a=\frac{3p-4}{4(p-1)}.
```
### Mean estimation

The estimator satisfies

```math
\mathbb E\widehat\mu=\mu,\qquad
\mathbb E\|\widehat\mu-\mu\|_2^p\le\varepsilon^p.
```
Its worst-case expected query complexity, up to logarithmic factors, is

| Regime | Expected queries |
| --- | --- |
| $1\lt p\le4/3$, all dimensions | $t^b$ |
| $4/3\lt p\le2$, $d\le t^2$ | $d^a t^b$ |
| $4/3\lt p\le2$, $d\ge t^2$ | $t^2$ |

Both expressions meet at $d=t^2$. At $p=2$ this is the familiar $`\min\{\sqrt d\,t,t^2\}`$ law. The estimator can have an unbounded random precision level, but the expected number of oracle calls is finite. No failed trials are discarded.

The bounded-error rate was already reported by Senge in [LAIF, Section 10.31.3](https://arxiv.org/abs/2612.01141v1), with a [pinned detailed proof](https://github.com/ssenge/LAIF/blob/eed24c0d3138b37a92e6788444067fa6929f9f9c/laif/heavy-tailed-quantum-mean-estimation/README.md). The lower bounds and earlier multilevel debiasing method are due to [Luo et al.](https://arxiv.org/abs/2607.25492). Our contribution is the rate-preserving **unbiased** construction; the bounded-error theorem and lower bounds are inherited.

### Convex stochastic optimization

For a bounded convex domain, bounded subgradients and unbiased heavy-tailed stochastic subgradients with a uniform centered moment bound, the construction yields the following expected-query bounds for expected objective gap $\epsilon$. Here $p$ and the diameter, gradient and moment scales are fixed; quantum bounds suppress accuracy polylogarithms.

| Tail index | Quantum upper bound | Classical worst-case |
| --- | --- | --- |
| $1\lt p\le4/3$ | $\widetilde O(\epsilon^{-(3p-2)/[2(p-1)]})$ | $\Theta(\epsilon^{-p/(p-1)})$ |
| $4/3\lt p\lt2$ | $\widetilde O(\epsilon^{-4/p})$ | $\Theta(\epsilon^{-p/(p-1)})$ |
| $p=2$ | $O(\epsilon^{-2})$ | $\Theta(\epsilon^{-2})$ |

The quantum exponent is strictly smaller than the classical exponent for every fixed $p\lt2$, irrespective of dimension. The classical lower bound already holds for affine objectives with rare informative gradient samples. The quantum optimization rate is an upper bound, not a claim of optimality.

## Read the research

- [Scientific account and proof map](science/README.md)
- [Sampling model and inherited bounded-error theorem](science/bounded-error-input.md)
- [Unbiased theorem and moment control](science/debiasing.md) · [Randomized precision proof](science/randomized-level.md) · [Endpoint and matching lower bound](science/mean-frontier.md)
- [Convex optimization model and descent](science/convex-optimization.md) · [Quantum upper bound](science/convex-quantum-upper.md) · [Classical obstruction and comparison](science/convex-query-comparison.md)
- [Related work and precise attribution](references/related-work.md) · [Bibliography](references/references.bib)
- [Thirty-milestone learning route](learning/README.md) · [Educational anchor and bridge](learning/anchor.md)
- [Reproducible checks](verification/README.md) · [Recorded output](verification/output.txt)
- [Guide for language-model-assisted reading](llms.txt)

## Reproduce

Python 3 and its standard library are sufficient:

    python verification/check_unbiased_transfer.py

The deterministic checks cover crossover and convergence exponents, finite robust-center and projection examples, exact telescoping toys (including residual bias from truncation), and rare-event classical lower-bound algebra. They are finite algebraic and synthetic checks, not simulations of the complete quantum algorithm or empirical demonstrations of asymptotic query cost.

## Scope and open directions

Exact unbiasedness is for the represented finite-valued sampling law. It assumes ideal arithmetic and random-level sampling with no fixed maximum level. Neither total gate complexity, physical oracle preparation cost, worst-case running time, vector processing cost, nor floating-point bias is bounded by the query theorem. A practical finite-resource estimator and a matching quantum lower bound for convex optimization remain separate questions.

## Purpose and contact

This repository serves as a record of the work and a guide for the author's self-directed learning. For discussion or potential collaboration, please contact Ruge Lin at [gogoko699@gmail.com](mailto:gogoko699@gmail.com).
