# Exact unbiased estimation at the heavy-tail query frontier

## Result and model

Let $X$ be a finite-valued random vector in $\mathbb R^d$ with mean $\mu=\mathbb E X$ and suppose

```math
\mathbb E\|X-\mu\|_2^p\le\sigma^p,\qquad 1\lt p\le2.
```

The parameters $d\ge1$, $p$, $\sigma\gt 0$ and $0\lt \varepsilon\lt \sigma$ are known, but the law of $X$ and its mean are unknown. Use the [sampling-oracle model](bounded-error-input.md#access-model), with the reusable unitary

```math
O_X|0\rangle|0\rangle
=\sum_x\sqrt{\Pr(X=x)}\,|x\rangle|g_x\rangle,
```

and its inverse; the auxiliary states are normalized but otherwise unrestricted. Count every call to either direction. Measuring the value register produces an ordinary sample using one forward query. There is no additional conditional-sampling oracle. The model charges queries rather than output dimension, reversible arithmetic, or classical computation.

Use the notation of the [bounded-error input theorem](bounded-error-input.md#the-inherited-rate):

```math
t=\frac{\sigma}{\varepsilon},\quad
b=\frac{p}{2(p-1)},\quad
a=\frac{3p-4}{4(p-1)},
```

For $1\lt p\le4/3$, the rate is

```math
F_p(d,t)=t^b.
```

For $4/3\lt p\le2$, the rate is

```math
F_p(d,t)=\min(d^a t^b,t^2).
```

**Theorem 1 (exact unbiased estimation).** There is an all-trial estimator $\widehat\mu$ with

```math
\mathbb E\widehat\mu=\mu,\qquad
\mathbb E\|\widehat\mu-\mu\|_2^p\le\varepsilon^p
```

whose worst-case expected query count is $\widetilde O_p(F_p(d,\sigma/\varepsilon))$. Combined with Luo et al.'s Theorem 3.10 [1], this gives the optimal expected query order up to logarithmic factors.

The expectation is over every internal measurement and classical random choice. There is no postselection. The query count is finite almost surely and bounded in expectation uniformly over the stated distribution class, but need not have a finite deterministic cap.

### What is inherited

Senge's bounded-error heavy-tail estimator [2] already achieves the three-regime frontier $F_p$ for the corresponding high-probability problem. The scope remark in its linked proof explicitly excludes the unbiased problem and the convex application from Luo et al. [1]. We use the bounded-error result as an input, not as a new discovery. Luo et al. also supplied multilevel debiasing methodology and the lower bound for the unbiased problem. The added argument below is the all-dimension unbiased lift: it controls the moment on failed estimation trials, then tunes the level distribution to accommodate the largest relevant query-growth exponent.

## The bounded-error input and its limits

The bounded-error theorem, with implementation and query caps described [here](bounded-error-input.md), supplies $A_{h,\delta}$ for $0\lt h\lt \sigma$ and $0\lt \delta\lt 1/2$, with

```math
\Pr\bigl(\|A_{h,\delta}-\mu\|_2\gt h\bigr)\le\delta
```

and a worst-case query count $\widetilde O_p(F_p(d,\sigma/h))$ with logarithmic dependence on $1/\delta$. The cap includes failed mass-estimation trials: mass estimates are clipped to their known upper bounds before selecting sampling budgets, and fixed-length amplification or a capped number of attempts is used. Thus a zero-probability shell does not trigger an indefinite retry.

The polylogarithmic factors can be taken to depend on $\sigma/h$ and $1/\delta$ alone, not on arbitrarily large $d$. Writing $t_h=\sigma/h$, the quantum shell branch is selected only if $\sqrt d\le uR/\eta=O_p(t_h(1+\log t_h))$. Any logarithmic dependence on $d$ in the bounded-variance subroutine is therefore absorbed by the accuracy logarithm. The conditional accelerated-classical branch is dimension-free in query count. This is important when interpreting the all-dimension ceiling. It does not remove the dimension dependence of manipulating and returning a vector.

A high-probability bound alone does **not** imply a useful unconditional moment or exact unbiasedness. A failed trial could return a vector arbitrarily far from $\mu$. We first control failures without assuming any a priori bound on $`\|\mu\|_2`$.

## A robust sample center

**Lemma 2.** Five independent ordinary samples of $X$ suffice to construct a random center $Z$ satisfying

```math
\mathbb E\|Z-\mu\|_2^{2p}\le C_p\sigma^{2p}.
```

**Proof.** Given samples $X_1,\ldots,X_5$, let $Z$ be a sample whose distance to the third-nearest sample (counting itself) is smallest. Resolve ties by sample index. If at least three samples lie within distance $r$ of $\mu$, a good candidate has third-nearest distance at most $2r$. The selected sample therefore has at least three samples at distance at most $2r$. This set of three intersects the set of three good samples. The triangle inequality gives $`\|Z-\mu\|_2\le3r`$.

By the moment bound, independence, and a union bound over triples,

```math
\Pr\bigl(\|Z-\mu\|_2\gt 3r\bigr)
\le\min(1,10(\sigma/r)^{3p}).
```

To integrate this tail, let $`W=\|Z-\mu\|_2`$. Its moment satisfies

```math
\mathbb E W^{2p}=2p\int_0^\infty v^{2p-1}\Pr(W\gt v)\,dv.
```

Split the integral at $3\sigma$. The first part is at most $(3\sigma)^{2p}$; the second part is at most

```math
20p(3\sigma)^{3p}\int_{3\sigma}^\infty v^{-p-1}\,dv.
```

This second bound equals $20(3\sigma)^{2p}$. Thus

```math
\mathbb E W^{2p}\le21(3\sigma)^{2p}.
```

Hence $C_p=21\cdot3^{2p}$ suffices. The algorithm uses five charged ordinary samples; no assumption on the location of $\mu$ is made.

## From failure probability to an unconditional moment

**Lemma 3 (moment-controlled estimator).** For every $0\lt h\lt \sigma$ there is an estimator $H_h$ with

```math
\mathbb E\|H_h-\mu\|_2^p\le h^p
```

and worst-case query count $\widetilde O_p(F_p(d,\sigma/h))$. It need not be unbiased.

**Proof.** Obtain an independent robust sample center $Z$ as in Lemma 2. Set

```math
R=8C_p^{1/p}\frac{\sigma^2}{h},\qquad
\delta=\left(\frac{h}{8R}\right)^p.
```

Run the bounded-error estimator at accuracy $h/4$ and failure probability $\delta$. Define $H_h$ to be its classical output projected onto the closed Euclidean ball of radius $R$ about $Z$.

There are three cases.

1. If $`\|Z-\mu\|_2\le R`$ and the bounded-error call succeeds, projection onto a convex ball containing $\mu$ does not increase the error. The error is at most $h/4$.
2. If $`\|Z-\mu\|_2\le R`$ but the call fails, both $H_h$ and $\mu$ are in that ball. The error is at most $2R$.
3. If $`W=\|Z-\mu\|_2\gt R`$, the projected output is at most $R+W\lt 2W$ from $\mu$, regardless of the bounded-error call's result.

Write $`E_h=\mathbb E\|H_h-\mu\|_2^p`$ and let

```math
T_R=\mathbb E[W^p1_{W\gt R}].
```

The three cases give

```math
E_h\le (h/4)^p+(2R)^p\delta+2^p T_R.
```

On the tail, $`W^p1_{W\gt R}\le W^{2p}/R^p`$. Using Lemma 2,

```math
T_R\le C_p\sigma^{2p}/R^p.
```

Substituting the chosen $R$ and $\delta$ yields

```math
E_h\le 3(h/4)^p\le h^p.
```

The bound includes the bad-center and bad-estimation trials. Nothing is rejected.

The query cost is five samples plus one bounded-error call (the projection is classical postprocessing). We have

```math
\log(1/\delta)=O_p(1+\log(\sigma/h)).
```

Thus the stronger confidence requirement costs logarithmic factors only. Changing $h$ to $h/4$ changes $F_p$ by a constant factor for fixed $p$.

## Tune the level law to the query frontier

Consider first $1\lt p\lt 2$ and define

```math
\kappa_p=\max(2,b).
```

At any fixed $d$, increasing the ratio $t$ by $c\ge1$ increases the frontier by at most $c^{\kappa_p}$:

```math
F_p(d,ct)\le c^{\kappa_p}F_p(d,t).
```

For $p\le4/3$ this follows from the scalar branch. For $p\gt 4/3$ each of the two branches in the minimum satisfies the bound, so their minimum does as well. This is uniform even when finer accuracy crosses between the two regimes.

Choose a level exponent $\gamma$ satisfying

```math
\kappa_p\lt \gamma\lt \frac{p}{p-1}.
```

This is possible for every fixed $1\lt p\lt 2$: $b\lt p/(p-1)$ and $2\lt p/(p-1)$. (The endpoint $p=2$ is handled separately below.) Use a geometric random integer $J\ge1$ with probabilities

```math
\rho=2^{-\gamma},\qquad
w_j=\Pr(J=j)=(1-\rho)\rho^{j-1}.
```

One may choose a dyadic rational $\rho$ strictly between $2^{-p/(p-1)}$ and $2^{-\kappa_p}$ to sample each continuation with finitely many fair bits; its effective exponent then satisfies the same two strict inequalities.

Let $h_j=h_0 2^{-j}$, for a base accuracy $0\lt h_0\le\varepsilon$ to be fixed below. Draw $J$ independently of estimator calls. Conditionally on $J=j$, make fresh calls at precisions $h_0,h_j,h_{j-1}$. Return

```math
\widehat\mu=H_{h_0}+\frac{H_{h_J}-H'_{h_{J-1}}}{w_J}.
```

The prime denotes a separate call, so even when $J=1$ the second copy at level zero is well defined. Coupling the two fine-level calls is not required. Any call may realize a failed internal bounded-error trial; Lemma 3 already accounts for those outcomes.

### Exact expectation

By Lemma 3, $H_{h_j}$ converges to $\mu$ in $L^p$ and hence in $L^1$. Furthermore, writing $D_j=H_{h_j}-H'_{h_{j-1}}$,

```math
\sum_{j=1}^{\infty}\mathbb E\|D_j\|_2
\le\sum_{j=1}^{\infty}(h_j+h_{j-1})=3h_0\lt \infty.
```

The randomized correction is therefore absolutely integrable. This justifies the interchange of expectation and the infinite sum. To telescope, write $m_j=\mathbb EH_{h_j}$. We obtain

```math
\mathbb E\widehat\mu=m_0+\sum_{j=1}^\infty(m_j-m_{j-1}).
```

The right-hand side equals

```math
\lim_{j\to\infty}m_j=\mu.
```

The equality uses the complete distribution of $J$; truncating it at a fixed maximum does not in general preserve exact unbiasedness.

### Unconditional error moment

By Minkowski's inequality and Lemma 3,

```math
(\mathbb E\|D_j\|_2^p)^{1/p}
\le h_j+h_{j-1}=3h_0 2^{-j}.
```

Conditionally on $J=j$, the fresh calls have the marginal laws used in $D_j$. Write the correction moment as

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

The last series has ratio $2^{\gamma(p-1)-p}\lt 1$. Denote its sum by $S_{p,\rho}$, a finite constant independent of $d,\sigma,\varepsilon$. A second use of Minkowski yields

```math
(\mathbb E\|\widehat\mu-\mu\|_2^p)^{1/p}
\le h_0(1+3S_{p,\rho}^{1/p}).
```

Choose $h_0=\varepsilon/(1+3S_{p,\rho}^{1/p})$, or a smaller fixed-$p$ constant multiple of $\varepsilon$. Then the required $p$-th error moment is at most $\varepsilon^p$.

### Expected oracle cost

From Lemma 3, let the query count for a call at precision $h$ be bounded by

```math
Q(h)\le C'_p F_p(d,\sigma/h)
  (1+\log(\sigma/h))^{c_p}
```

for a fixed log exponent $c_p$. As explained in the bounded-error input, no logarithm of arbitrarily large $d$ is needed. At levels $h_j$ the frontier-growth bound gives

```math
Q(h_j)\le C'_p 2^{\kappa_p j}F_p(d,\sigma/h_0)
  (1+\log(\sigma/h_0)+j)^{c_p}.
```

The expected total query count is at most

```math
Q(h_0)+\sum_{j=1}^\infty w_j\bigl(Q(h_j)+Q(h_{j-1})\bigr).
```

Since $w_j$ decays at rate $2^{-\gamma j}$ and $\gamma\gt \kappa_p$, the polynomially weighted geometric series converges. Factoring out $F_p(d,\sigma/h_0)(1+\log(\sigma/h_0))^{c_p}$ leaves a constant depending only on the fixed $p$ and the chosen geometric law. The fixed factor between $h_0$ and $\varepsilon$ changes the frontier and its logarithms by at most fixed factors. The resulting expected cost is

```math
\widetilde O_p\bigl(F_p(d,\sigma/\varepsilon)\bigr).
```

The two strict inequalities on $\gamma$ do different jobs: the lower inequality controls expected query cost and the upper inequality controls the reweighted $p$-th error moment. Tuning only for the univariate precision exponent $b$ is insufficient when the dimension-free quadratic branch controls the cost.

This preserves dimension-free polylogarithms, even when the estimator uses quantum bounded-variance subroutines at a sufficiently fine random level. Whenever that subroutine is selected, the then-current precision bounds its logarithmic dimension cost, which is exactly the polynomial-in-$j$ log factor summed above. Consequently the all-dimension ceilings are $\widetilde O_p(t^b)$ for $p\le4/3$ and $\widetilde O_p(t^2)$ for $4/3\lt p\lt 2$, where the tildes do not hide dependence on unbounded $d$.

## The finite-variance endpoint

At $p=2$, the interval for $\gamma$ would be empty if one used the global growth exponent $\kappa_2=2$. We do not take a singular limit of the preceding construction. Instead split at the precision-dependent dimension threshold.

- If $d\ge(\sigma/\varepsilon)^2$, take $N=\lceil(\sigma/\varepsilon)^2\rceil$ independent classical samples and average them. The output is exactly unbiased. Independence and zero-mean cross terms give

  ```math
  \mathbb E\left\|\frac1N\sum_{i=1}^N X_i-\mu\right\|_2^2
  \le \frac{\sigma^2}{N}\le\varepsilon^2.
  ```

  This uses $O((\sigma/\varepsilon)^2)$ queries.
- If $d\lt (\sigma/\varepsilon)^2$, then every finer target $h_j\le h_0\le\varepsilon$ lies in the dimension-dependent branch. In this branch $`F_2(d,\sigma/h_j)=\sqrt d\,\sigma/h_j`$ grows by exactly $2^j$. Repeat the geometric construction with growth exponent $\kappa=1$ and any $1\lt \gamma\lt 2$. Both series now converge and give cost $`\widetilde O(\sqrt d\,\sigma/\varepsilon)`$.

Together these cases cover $p=2$, including equality at the threshold, and finish the upper bound in Theorem 1.

## Lower bound and scope

Luo et al. [1, Theorem 3.10] establish the lower bound for the unbiased expected-query problem (their Problem 3.2) in the same sampling-oracle model. The admissible distributions satisfy the same central $p$-moment bound; the output is exactly unbiased with the same $L^p$ error condition. The three lower-bound regimes are $\Omega_p(t^b)$ for $p\le4/3$, $\Omega_p(d^a t^b)$ for $p\gt 4/3$ and $d\le t^2$, and $\Omega_p(t^2)$ for $p\gt 4/3$ and $d\ge t^2$. We inherit that theorem rather than deriving a new lower bound. The upper and lower bounds match in dimension and precision powers, not necessarily in logarithmic factors or leading constants.

Exact unbiasedness is a statement about the mean of the represented finite-valued distribution, **not** about additional error incurred when an unrelated continuous distribution is discretized. It uses ideal mathematical arithmetic, exact level sampling, and unbounded allowed precision as the randomly drawn level increases. Finite-precision implementations require a separate rounding and truncation analysis; formally exact unbiasedness does not automatically follow for them.

The expected query claim permits a heavy tail in the query count; there is no worst-case runtime guarantee for the exact unbiased construction. Costs of implementing the supplied oracle, complete gate complexity, fault-tolerant resources, or total runtime for returning a $d$-dimensional vector are outside the claim. Every ordinary sample used in robust centering and in the bounded-variance fallback is charged. Constants can deteriorate as $p$ approaches either endpoint of the open interval; no uniform-in-$p$ asymptotic limit is asserted.

## References

1. B. Luo, C. Liu, J. Allcock, S. Zhang, and J. C. S. Lui, [Quantum Speedups for Stochastic Optimization with Heavy-Tailed Noise](https://arxiv.org/abs/2607.25492), arXiv:2607.25492 (2026). See Definition 2.2, Problems 3.1–3.2, Theorems 3.4, 3.7, 3.9–3.10, and Remark 3.11. Their unbiased multilevel construction is the methodological precursor.
2. S. Senge, [LAIF: Autoresearch for the Rest of Us. A Framework for Open Computational Problems, with its Results of October and November 2026](https://arxiv.org/abs/2612.01141), Section 10.31.3 (2026). The detailed [pinned proof and scope remark](https://github.com/ssenge/LAIF/blob/eed24c0d3138b37a92e6788444067fa6929f9f9c/laif/heavy-tailed-quantum-mean-estimation/README.md) present the inherited bounded-error theorem.
3. A. Cornelissen, Y. Hamoudi, and S. Jerbi, [Near-Optimal Quantum Algorithms for Multivariate Mean Estimation](https://arxiv.org/abs/2111.09787), STOC 2022. This supplies the bounded-variance quantum estimation machinery underlying the bounded-error input.

[Return to README](../README.md)
