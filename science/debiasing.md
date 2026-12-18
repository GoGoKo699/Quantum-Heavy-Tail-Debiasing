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

## Continue the proof

- [Tune the level law to the query frontier](randomized-level.md#tune-the-level-law-to-the-query-frontier): the constructive multilevel algorithm, exact expectation, unconditional moment, and expected cost for the heavy-tail case.
- [The finite-variance endpoint](mean-frontier.md#the-finite-variance-endpoint): the separate endpoint construction and completion of Theorem 1.
- [Lower bound and scope](mean-frontier.md#lower-bound-and-scope): inherited converse, assumptions and limitations.
- [References](mean-frontier.md#references): detailed source locators for the theorem and this projection argument.

[Return to README](../README.md)
