# Convex stochastic optimization

An exactly unbiased mean estimator can be used at every step of projected stochastic gradient descent. This page gives the shared optimization model and projected descent inequality. The [quantum query bound](convex-quantum-upper.md#quantum-query-bound) and [classical comparison](convex-query-comparison.md#classical-sample-complexity) follow from this inequality.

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

Next: [Quantum query bound](convex-quantum-upper.md#quantum-query-bound), or [classical sample complexity and the consequence](convex-query-comparison.md).

[Return to scientific overview](README.md) · [Return to repository README](../README.md)
