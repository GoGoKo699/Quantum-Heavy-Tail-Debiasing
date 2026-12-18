# Convex stochastic optimization

An exactly unbiased mean estimator can be used at every step of projected stochastic gradient descent. This section derives the resulting expected-query bound, compares it with classical sampling, and explains why the comparison holds without restricting dimension.

## Problem and oracle

Fix $1\lt p\le 2$ and constants $D,G,\sigma\gt0$. Let $d\ge1$ be arbitrary, let $K\subseteq\mathbb{R}^d$ be a nonempty closed convex set of diameter at most $D$ with an available Euclidean projection, and let $f:K\to\mathbb{R}$ be convex. At each $x\in K$ there is a chosen subgradient $s(x)$ with $`\|s(x)\|_2\le G`$ (the gradient when differentiable). The subgradient inequalities imply that $f$ is Lipschitz on the compact set $K$, so a minimizer $x^*\in K$ exists.

A stochastic subgradient sample $Y(x)$ is a vector with finitely many encoded values, satisfying

```math
\mathbb{E} Y(x)=s(x),\qquad
\mathbb{E}\|Y(x)-s(x)\|_2^p\le\sigma^p
```

at each point $x$. Quantum query complexity counts calls to a coherent sampler for this law and its inverse at a classically chosen point, including preparations measured for ordinary samples. No conditional samples are free. Classical query complexity counts calls returning fresh independent gradient samples at the chosen point; there is no separate oracle revealing the objective. Both models permit adaptive point selection. Projection and vector arithmetic are not charged as queries. The quantum algorithm does not require coherent queries over different points.

The goal is $\mathbb{E}[f(\widehat x)-f(x^*)]\le\epsilon$ for an output $\widehat x\in K$. Expectations include all oracle and algorithmic randomness. We study $\epsilon\downarrow0$ for fixed $p,D,G,\sigma$; uniform bounds are over all dimensions and admissible objectives.

## Projected descent with unbiased errors

We use the projected stochastic gradient iteration of [Luo et al., arXiv:2607.25492, Lemma 5.2 and Algorithm 4](https://arxiv.org/abs/2607.25492). The following descent inequality is inherited from that work; its proof makes precise the roles of unbiasedness and the centered moment.

Start from any $x_0\in K$ and set

```math
x_{t+1}=\Pi_K(x_t-\eta g_t),\qquad
\widehat x=\frac{1}{T}\sum_{t=0}^{T-1}x_t,\qquad
e_t=g_t-s(x_t).
```

Suppose, conditionally on the past (and hence the current point),

```math
\mathbb{E}[g_t\mid\text{past}]=s(x_t),\qquad
\mathbb{E}[\|e_t\|_2^p\mid\text{past}]\le\tau^p.
```

For step size $\eta\gt0$, positive integer $T$ and $C_p=[4(p-1)]^{p-1}/p^p$, we have

```math
\mathbb{E}[f(\widehat x)-f(x^*)]\le A+B+C.
```

Here the three terms are

```math
A=\frac{D^2}{2\eta T},\quad B=\eta G^2,\quad C=C_p\eta^{p-1}D^{2-p}\tau^p.
```

**Proof.** Suppress the time index and put $z=x_{t+1}$, $x=x_t$, $g=g_t$, $e=e_t$, and $`r=\|z-x\|_2\le D`$. The variational inequality for Euclidean projection gives

```math
\langle g,z-x^*\rangle
\le\frac{\|x-x^*\|_2^2-\|z-x^*\|_2^2-r^2}{2\eta}.
```

Convexity bounds the one-step gap by $\langle s(x),x-x^*\rangle$. Since $g=s(x)+e$,

```math
f(x)-f(x^*)\le\langle g,z-x^*\rangle+\langle g,x-z\rangle-\langle e,x-x^*\rangle.
```

Define the decrease in squared distance

```math
H=\frac{\|x-x^*\|_2^2-\|z-x^*\|_2^2}{2\eta}.
```

Combining the last inequalities gives

```math
f(x)-f(x^*)\le H+\eta G^2+r\|e\|_2-\frac{r^2}{4\eta}-\langle e,x-x^*\rangle.
```

This uses $Gr\le\eta G^2+r^2/(4\eta)$. For any $a,r\ge0$ with $r\le D$,

```math
ra-\frac{r^2}{4\eta}
\le C_p\eta^{p-1}D^{2-p}a^p.
```

For positive $a,r$, maximize $(u-1/4)/u^p$ over $u\gt0$, where $u=\eta a/r$. The maximum at $u=p/[4(p-1)]$ is $C_p$. The result follows since $r^{2-p}\le D^{2-p}$; for $a=0$ or $r=0$ it holds directly. Taking conditional expectations makes the last inner product vanish by unbiasedness. Sum and telescope the squared distances, apply the moment bound and Jensen's inequality for the average iterate. This proves the claim.

## Quantum query bound

At each point $x_t$ use the project's exactly unbiased expected-$L^p$ mean estimator with error target $\tau$ and fresh randomness. If $\tau\ge\sigma$, a single ordinary sample suffices.

Choose parameters

```math
\eta=\frac{\epsilon}{3G^2},\quad
T=\left\lceil\frac{3G^2D^2}{\epsilon^2}\right\rceil.
```

Set the noise target by

```math
\tau^p=\frac{\epsilon}{6C_p\eta^{p-1}D^{2-p}}.
```

The three terms in the descent bound are at most $\epsilon/2$, $\epsilon/3$ and $\epsilon/6$, respectively. Thus the required expected gap is attained, and

```math
\tau=\left(\frac{3^{p-1}}{6C_p}\right)^{1/p}
 \epsilon^{(2-p)/p}G^{2(p-1)/p}D^{-(2-p)/p}.
```

For $1\lt p\lt2$ and sufficiently small $\epsilon$ we have $\sigma/\tau\gt1$. Let $F_p(d,t)$ denote the mean-estimation rate for accuracy ratio $t\gt1$. For $1\lt p\le4/3$ it is

```math
F_p(d,t)=t^{p/[2(p-1)]}.
```

For $4/3\lt p\le2$ it is

```math
F_p(d,t)=\min\{d^{(3p-4)/[4(p-1)]}t^{p/[2(p-1)]},t^2\}.
```

The per-point expected query bound holds conditionally, so the tower property gives a total of $\widetilde O_p(TF_p(d,\sigma/\tau))$ expected calls. Keeping the dimension-independent branch gives the following upper bounds. For $1\lt p\le4/3$,

```math
Q_{\mathrm{convex}}(\epsilon)\le \widetilde O_{p,D,G,\sigma}(\epsilon^{-(3p-2)/[2(p-1)]}).
```

For $4/3\lt p\lt2$,

```math
Q_{\mathrm{convex}}(\epsilon)\le \widetilde O_{p,D,G,\sigma}(\epsilon^{-4/p}).
```

For the uniform claim the dimension-independent branch is actually used, rather than bounding a formula whose hidden logarithms could still depend on dimension. In the [bounded-error input](bounded-error-input.md), using only the amplified classical branch on each shell has cost at most $\widetilde O(u^{3/2}R^2/\eta_{\mathrm{shell}}^2)$. With $r=R/(2\sigma)\ge1$, $z=2\sigma/\eta_{\mathrm{shell}}$, this is at most $\widetilde O_p(z^2 r^{2-3p/2})$. Neither the amplitude estimates nor the vector median-of-means sample count has a dimension factor. For $p\le4/3$ the power of $r$ is nonnegative, and the maximum allowed radius $r=O_p(z^{1/(p-1)})$ gives $O_p(z^{p/[2(p-1)]})$. For $p\gt 4/3$ the power is negative, giving the bound $O_p(z^2)$. Summing over the logarithmically many shells introduces only accuracy and confidence logarithms.

Robust projection and [randomized debiasing](debiasing.md) preserve that dimension-independent count: the finer-level costs grow as $2^{\kappa j}$ times a polynomial in the level $j$ and the original accuracy logarithm, with $`\kappa=\max\{2,p/[2(p-1)]\}`$. For $p\lt2$ a geometric level law with exponent strictly between $\kappa$ and $p/(p-1)$ makes both the expected call budget and the $p$-th error moment finite, uniformly in $d$. This is exactly the convergence condition of the unbiased estimator. Thus the displayed optimization upper bound hides only accuracy polylogarithms for fixed $p,D,G,\sigma$. The dimension-dependent estimator can improve the query count in smaller dimensions but is not needed for the uniform consequence.

At $p=2$ the target $\tau$ does not shrink with $\epsilon$; a fixed batch of ordinary samples has unbiased error variance at most $\tau^2$, so the total query count is $O_{D,G,\sigma}(\epsilon^{-2})$. No strict high-dimensional advantage over classical sampling follows at this endpoint.

## Classical sample complexity

The same descent inequality applied to raw samples $g_t=Y(x_t)$ gives an upper bound. Choose

```math
\eta=\min\left\{\frac{\epsilon}{3G^2},\left(\frac{\epsilon}{3C_pD^{2-p}\sigma^p}\right)^{1/(p-1)}\right\}.
```

Use

```math
T=\left\lceil\frac{3D^2}{2\eta\epsilon}\right\rceil .
```

Every term in the gap bound is at most $\epsilon/3$ and the sample count is $T=O_{p,D,G,\sigma}(\epsilon^{-p/(p-1)})$.

**Matching rare-event lower bound.** This rate is necessary in the worst case even for affine functions and arbitrary adaptive, randomized algorithms with variable stopping times. Take $K$ to be the Euclidean ball of radius $D/2$ in any dimension $d\ge1$. Let

```math
f_\pm(x)=\pm a x_1,\quad a=4\epsilon/D,
```

where $\epsilon$ is sufficiently small that $a\le G$. The oracle at each point returns $0$ with probability $1-q$ and $Y_\pm(x)=\pm(a/q)e_1$ with probability $q$, where

```math
q=\left(\frac{2a^p}{\sigma^p}\right)^{1/(p-1)}\le\frac{1}{2}.
```

Here $e_1$ is the first coordinate unit vector. The mean equals the correct gradient, and the centered moment satisfies

```math
\mathbb{E}\|Y_\pm(x)\mp ae_1\|_2^p
=a^p[(1-q)+(1-q)^p q^{1-p}]
\le 2a^p q^{1-p}=\sigma^p.
```

These are finite-support oracles. If finite binary encodings are required, choose a dyadic $a$ between $4\epsilon/D$ and $8\epsilon/D$, and a $q$ that is a power of two between the displayed target value (computed from that $a$) and twice it; the constraints still hold for small enough $\epsilon$ and the rate is unchanged.

The minimizers lie at opposite ends of the first coordinate. Expected gap at most $\epsilon$ in both instances requires

```math
\mathbb{E}_+[\widehat x_1]\le-D/4,\qquad
\mathbb{E}_-[\widehat x_1]\ge D/4.
```

Since outputs satisfy $-D/2\le\widehat x_1\le D/2$, their distributions must have total variation distance at least $1/2$. Couple the two runs using the same private randomness and independent shared Bernoulli trials for their calls. Until the first rare event, sample values, chosen points, stopping decisions and outputs agree. If $N_+$ is the random sample count on the plus instance, the probability that the coupled runs see a rare event before stopping is at most

```math
\mathbb{E}_+\left[\sum_{j=1}^{N_+}\mathbf{1}_{\text{rare at }j}\right]
=q\,\mathbb{E}_+N_+ .
```

The equality follows by conditioning on the past before each call: requesting call $j$ is decided before its Bernoulli trial. Thus the coupling bounds the output total variation distance by $q\mathbb{E}_+N_+$, giving $\mathbb{E}_+N_+\ge1/(2q)$. This is an $\Omega_{p,D,G,\sigma}(\epsilon^{-p/(p-1)})$ worst-case expected-query lower bound, uniform over dimensions. Together with the upper bound, the classical sample complexity of the problem class is

```math
\Theta_{p,D,G,\sigma}(\epsilon^{-p/(p-1)}).
```

## Consequence and limits

| Fixed noise exponent | Quantum expected-query upper (uniform in dimension, up to accuracy polylogarithms) | Classical worst-case expected queries |
| --- | --- | --- |
| $1\lt p\le4/3$ | $\widetilde O(\epsilon^{-(3p-2)/[2(p-1)]})$ | $\Theta(\epsilon^{-p/(p-1)})$ |
| $4/3\lt p\lt2$ | $\widetilde O(\epsilon^{-4/p})$ | $\Theta(\epsilon^{-p/(p-1)})$ |
| $p=2$ | $O(\epsilon^{-2})$ | $\Theta(\epsilon^{-2})$ |

Subtracting the first quantum exponent from the classical exponent gives $(2-p)/[2(p-1)]\gt0$; subtracting the second gives $(2-p)^2/[p(p-1)]\gt0$. Thus each fixed $p\lt2$ admits a strict polynomial query improvement in all dimensions, including dimensions growing as accuracy increases. The two quantum expressions agree at $p=4/3$.

Luo et al. established the projected quantum stochastic gradient framework and descent inequality, together with a low-dimensional speedup using their earlier estimator. The change here is to provide a dimension-independent expected-query exactly unbiased mean estimator with the required centered moment bound. Neither the projected update nor the descent analysis is claimed as a new optimization algorithm.

The comparison is between a coherent sampler/inverse and a classical sample oracle, not elapsed time or equal physical access costs. A matching quantum optimization lower bound is not established here. No gate count, output handling, projection costs, finite-precision implementation, oracle construction, physical runtime, or worst-case duration of the randomized estimator follows from this argument. Its exact conditional unbiasedness and moment guarantee assume ideal arithmetic. The classical lower bound does not apply if other information about the objective or its slope is provided separately.

[Return to README](../README.md)
