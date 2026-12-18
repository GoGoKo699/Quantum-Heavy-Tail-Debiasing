# Randomized precision levels and exact telescoping

This page proves the heavy-tail part of [Theorem 1](debiasing.md#result-and-model) from the [moment-controlled approximation family of Lemma 3](debiasing.md#from-failure-probability-to-an-unconditional-moment). The notation and sampling model are introduced there. The bounded-error frontier is inherited from Senge, and the telescoping method from Luo et al.; see [source locators](mean-frontier.md#references).

## Tune the level law to the query frontier

Consider first $`1\lt p\lt 2`$ and define

```math
\kappa_p=\max(2,b).
```

At any fixed $`d`$, increasing the ratio $`t`$ by $`c\ge1`$ increases the frontier by at most $`c^{\kappa_p}`$:

```math
F_p(d,ct)\le c^{\kappa_p}F_p(d,t).
```

For $`p\le4/3`$ this follows from the scalar branch. For $`p\gt 4/3`$ each of the two branches in the minimum satisfies the bound, so their minimum does as well. This is uniform even when finer accuracy crosses between the two regimes.

Choose a level exponent $`\gamma`$ satisfying

```math
\kappa_p\lt \gamma\lt \frac{p}{p-1}.
```

This is possible for every fixed $`1\lt p\lt 2`$: $`b\lt p/(p-1)`$ and $`2\lt p/(p-1)`$. (The endpoint $`p=2`$ is handled separately below.) Use a geometric random integer $`J\ge1`$ with probabilities

```math
\rho=2^{-\gamma},\qquad
w_j=\Pr(J=j)=(1-\rho)\rho^{j-1}.
```

One may choose a dyadic rational $`\rho`$ strictly between $`2^{-p/(p-1)}`$ and $`2^{-\kappa_p}`$ to sample each continuation with finitely many fair bits; its effective exponent then satisfies the same two strict inequalities.

Let $`h_j=h_0 2^{-j}`$, for a base accuracy $`0\lt h_0\le\varepsilon`$ to be fixed below. Draw $`J`$ independently of estimator calls. Conditionally on $`J=j`$, make fresh calls at precisions $`h_0,h_j,h_{j-1}`$. Return

```math
\widehat\mu=H_{h_0}+\frac{H_{h_J}-H'_{h_{J-1}}}{w_J}.
```

The prime denotes a separate call, so even when $`J=1`$ the second copy at level zero is well defined. Coupling the two fine-level calls is not required. Any call may realize a failed internal bounded-error trial; Lemma 3 already accounts for those outcomes.

### Exact expectation

By Lemma 3, $`H_{h_j}`$ converges to $`\mu`$ in $`L^p`$ and hence in $`L^1`$. Furthermore, writing $`D_j=H_{h_j}-H'_{h_{j-1}}`$,

```math
\sum_{j=1}^{\infty}\mathbb E\|D_j\|_2
\le\sum_{j=1}^{\infty}(h_j+h_{j-1})=3h_0\lt \infty.
```

The randomized correction is therefore absolutely integrable. This justifies the interchange of expectation and the infinite sum. To telescope, write $`m_j=\mathbb EH_{h_j}`$. We obtain

```math
\mathbb E\widehat\mu=m_0+\sum_{j=1}^\infty(m_j-m_{j-1}).
```

The right-hand side equals

```math
\lim_{j\to\infty}m_j=\mu.
```

The equality uses the complete distribution of $`J`$; truncating it at a fixed maximum does not in general preserve exact unbiasedness.

### Unconditional error moment

By Minkowski's inequality and Lemma 3,

```math
(\mathbb E\|D_j\|_2^p)^{1/p}
\le h_j+h_{j-1}=3h_0 2^{-j}.
```

Conditionally on $`J=j`$, the fresh calls have the marginal laws used in $`D_j`$. Write the correction moment as

```math
V=\mathbb E\left\|\frac{D_J}{w_J}\right\|_2^p.
```

The level law gives

```math
V=\sum_{j=1}^\infty w_j^{1-p}\mathbb E\|D_j\|_2^p.
```

Hence

```math
V\le (3h_0)^p\sum_{j=1}^\infty w_j^{1-p}2^{-pj}.
```

The last series has ratio $`2^{\gamma(p-1)-p}\lt 1`$. Denote its sum by $`S_{p,\rho}`$, a finite constant independent of $`d,\sigma,\varepsilon`$. A second use of Minkowski yields

```math
(\mathbb E\|\widehat\mu-\mu\|_2^p)^{1/p}
\le h_0(1+3S_{p,\rho}^{1/p}).
```

Choose $`h_0=\varepsilon/(1+3S_{p,\rho}^{1/p})`$, or a smaller constant multiple depending on fixed $`p`$ of $`\varepsilon`$. Then the required $`p`$-th error moment is at most $`\varepsilon^p`$.

### Expected oracle cost

From Lemma 3, let the query count for a call at precision $`h`$ be bounded by

```math
Q(h)\le C'_p F_p(d,\sigma/h)
  (1+\log(\sigma/h))^{c_p}
```

for a fixed log exponent $`c_p`$. As explained in the bounded-error input, no logarithm of arbitrarily large $`d`$ is needed. At levels $`h_j`$ the frontier-growth bound gives

```math
Q(h_j)\le C'_p 2^{\kappa_p j}F_p(d,\sigma/h_0)
  (1+\log(\sigma/h_0)+j)^{c_p}.
```

The expected total query count is at most

```math
Q(h_0)+\sum_{j=1}^\infty w_j\bigl(Q(h_j)+Q(h_{j-1})\bigr).
```

Since $`w_j`$ decays at rate $`2^{-\gamma j}`$ and $`\gamma\gt \kappa_p`$, the polynomially weighted geometric series converges. Factoring out $`F_p(d,\sigma/h_0)(1+\log(\sigma/h_0))^{c_p}`$ leaves a constant depending only on the fixed $`p`$ and the chosen geometric law. The fixed factor between $`h_0`$ and $`\varepsilon`$ changes the frontier and its logarithms by at most fixed factors. The resulting expected cost is

```math
\widetilde O_p\bigl(F_p(d,\sigma/\varepsilon)\bigr).
```

The two strict inequalities on $`\gamma`$ do different jobs: the lower inequality controls expected query cost and the upper inequality controls the reweighted $`p`$-th error moment. Tuning only for the univariate precision exponent $`b`$ is insufficient when the dimension-free quadratic branch controls the cost.

This preserves dimension-free polylogarithms, even when the estimator uses quantum bounded-variance subroutines at a sufficiently fine random level. Whenever that subroutine is selected, the then-current precision bounds its logarithmic dimension cost, which is exactly the log factor polynomial in $`j`$ summed above. Consequently the all-dimension ceilings are $`\widetilde O_p(t^b)`$ for $`p\le4/3`$ and $`\widetilde O_p(t^2)`$ for $`4/3\lt p\lt 2`$, where the tildes do not hide dependence on unbounded $`d`$.

[Continue to the finite-variance endpoint and matched frontier](mean-frontier.md) · [Return to theorem and robust projection](debiasing.md) · [Return to README](../README.md)
