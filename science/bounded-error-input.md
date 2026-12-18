# Bounded-error input theorem

This page records the access model and the already-known bounded-error input used in the unbiased theorem. The three-regime complexity law and the shell strategy in this page are due to [Senge (2026), LAIF, Section 10.31.3](https://arxiv.org/abs/2612.01141v1), with the [original detailed argument](https://github.com/ssenge/LAIF/blob/eed24c0d3138b37a92e6788444067fa6929f9f9c/laif/heavy-tailed-quantum-mean-estimation/README.md) published on 6 November 2026. We use a formulation with explicit failure masking and query caps. The new result of this project is not the bounded-error rate.

## Access model

Fix a tail index $1\lt p\le 2$, a dimension $d\ge 1$, and a known positive scale $\sigma$. The random vector $X$ takes finitely many encoded values in $\mathbb{R}^d$. Let $\mu=\mathbb{E}X$ and suppose

```math
\mathbb{E}\|X-\mu\|_2^p\le \sigma^p.
```
The oracle is a reusable unitary $O_X$ with

```math
O_X|0\rangle|0\rangle
=\sum_x\sqrt{\Pr(X=x)}\,|x\rangle|g_x\rangle,
```
where each auxiliary state $|g_x\rangle$ is normalized and otherwise unrestricted. We assume both $O_X$ and $O_X^\dagger$ are callable. Count each invocation of either direction as one query. A fresh classical sample costs one forward query followed by measurement. The law, mean and individual probabilities are not given to the algorithm; $p,d,\sigma$ are known.

The values $x$ are encoded in a computational-basis register. Coherent arithmetic on these values and known phase operations, measurements, classical processing and independent algorithmic randomness are available in the query model. Nothing here gives free access to the conditional distribution of a rare event, to an underlying random seed, or to coherent classical data loading. A guarantee on query count is not a guarantee on total arithmetic, memory, output size, gate complexity or physical runtime.

The model is the sampling model of [Luo et al. (2026)](https://arxiv.org/abs/2607.25492), Definition 2.2. Theorem 3.9 in that paper gives the bounded-error lower bound, whereas Theorem 3.10 gives the lower bound for unbiased estimation with a prescribed $p$-th error moment.

## The inherited rate

For $0\lt \varepsilon\lt \sigma$, put

```math
t=\frac{\sigma}{\varepsilon},\qquad
b=\frac{p}{2(p-1)},\qquad
a=\frac{3p-4}{4(p-1)}.
```
For $1\lt p\le4/3$, define the rate

```math
F_p(d,t)=t^b.
```

For $4/3\lt p\le 2$, define

```math
F_p(d,t)=\min\{d^a t^b,t^2\}.
```

For $p\gt 4/3$, the two terms meet at $d=t^2$, because $2a+b=2$. The $p=2$ endpoint is the standard bounded-variance law $`\min\{\sqrt{d}\,t,t^2\}`$.

**Bounded-error theorem (inherited).** With success probability at least $1-\delta$, for $0\lt \delta\lt 1/2$, an estimate $A_\varepsilon$ of $\mu$ satisfies $`\|A_\varepsilon-\mu\|_2\le\varepsilon`$ with a worst-case query budget

```math
\widetilde O_p(F_p(d,t)).
```
Here and throughout, the subscript $p$ allows constants to depend on fixed $p$; the tilde hides powers of logarithms in accuracy and failure parameters. Any dimension-dependent logarithms in the quantum bounded-variance subroutine can be absorbed into these logarithms by using that subroutine only in the relevant low-dimensional regime, as detailed below. In particular, the high-dimensional ceiling has no dimension factor in oracle queries. The theorem does not constrain output error on every failed run, nor does it imply exact unbiasedness.

## Why this bound holds

The following derivation spells out the shell method of Senge, using the quantum bounded-variance estimator of [Cornelissen, Hamoudi and Jerbi (2022)](https://arxiv.org/abs/2111.09787). The latter also applies in the sampling model above, as recorded explicitly by Luo et al., Lemma 3.3 and Appendix A.1.

### 1. Center and truncate

Obtain a rough estimate $\zeta$ with $`\|\zeta-\mu\|_2\le\sigma`$ with failure probability at most $\delta/2$. The classical robust mean estimator of Luo et al., Theorem 2.5, does this using $O_p(\log(1/\delta))$ charged classical samples at this fixed relative accuracy.

Condition on the centering success and let $Y=X-\zeta$ and $S=2\sigma$. The elementary inequality for the $p$-th power of a sum gives

```math
\mathbb{E}\|Y\|_2^p\le S^p.
```
For $R\gt 0$, the discarded mean outside radius $R$ has norm at most $S^p/R^{p-1}$. Choose $J$ to be the smallest nonnegative integer such that $R_J\ge (4S^p/\varepsilon)^{1/(p-1)}$, where $R_j=S2^j$. Define $`D_0=\{\|Y\|_2\le R_0\}`$ and

```math
D_j=\{R_{j-1}\lt \|Y\|_2\le R_j\},\qquad 1\le j\le J.
```
The desired mean differs from $\zeta+\sum_{j=0}^J v_j$, with $`v_j=\mathbb{E}[Y\,1_{D_j}]`$, by at most $\varepsilon/4$. There are $J+1=O_p(1+\log t)$ shells. From Markov's inequality their probabilities $q_j$ have explicit bounds $q_j\le u_j$, where $u_0=1$ and

```math
u_j=\min\{1,(S/R_{j-1})^p\}\quad(j\ge 1).
```
### 2. Estimate each shell by the cheaper of two procedures

Give each shell a norm error budget $\eta=\varepsilon/[2(J+1)]$. If $u_{j}R_{j}\le\eta$, return zero. Otherwise write $R,u,q,D$ for the shell's radius, mass bound, actual mass and predicate.

**Quantum bounded-variance branch.** Use the original oracle and reversible arithmetic to produce $`W=Y\,1_D`$. Its covariance trace is at most $uR^2$. The bounded-variance subroutine estimates $\mathbb{E}W$ within $\eta$ at query cost

```math
\widetilde O\left(\frac{\sqrt d\,\sqrt u\,R}{\eta}\right).
```
This invokes the original sampler and its inverse a constant number of times per transformed-oracle query. It does not require a separately supplied sampler for the shell.

**Amplified classical branch.** Estimate $q$ to additive error $\tau=\eta/(20R)$. The amplitude-estimation bound $O(\sqrt q/N+N^{-2})$ gives query cost $`\widetilde O(\sqrt u\,R/\eta)`$, since $uR\gt \eta$. Clip the result $\widehat q$ into the known interval $[0,u]$. If $\widehat q\le 2\tau$, return zero. When the mass estimate succeeds, the resulting shell error is at most $3\tau R\lt \eta$.

Otherwise, on success of the mass estimate, $q\ge\widehat q/2$. Fixed-point amplitude amplification with this lower probability bound prepares a state whose good component has exactly the distribution of $Y$ conditioned on $D$ and whose failure probability is at most $\eta/(20uR)$. Measure it; output zero on a failure outcome, without repeating or postselecting. The resulting random vector $V$ has norm at most $R$ and mean $(1-f)m$, where $m=\mathbb{E}[Y\mid D]$ and $0\le f\le\eta/(20uR)$. This follows from the two-dimensional invariant subspace of amplitude amplification: the normalized good component does not change.

Draw an independent batch of these masked samples and apply a dimension-independent vector median-of-means estimator to approximate $\mathbb{E}V$ within $\eta/(3\widehat q)$. For prescribed failure probability the batch uses $\widetilde O((\widehat q R/\eta)^2)$ samples. For example, take independent sample-mean blocks, use the bounded second moment and Markov's inequality for each block, then select a block mean close to a majority of the others. The count has no factor $d$.

The estimate of $v_j=qm$ is $\widehat q$ times this batch estimate $\overline V$. On success,

```math
\|\widehat q\overline V-qm\|_2\le E_1+E_2+E_3.
```
Here the separate error terms are

```math
E_1=\widehat q\|\overline V-\mathbb{E}V\|_2,
```

```math
E_2=|\widehat q-q|R,\qquad E_3=\widehat q fR.
```

They satisfy $E_1\le\eta/3$, $E_2\le\eta/20$, and $E_3\le\eta/20$, so their sum is below $\eta$.

The number of original oracle calls per amplified experiment is $\widetilde O(1/\sqrt{\widehat q})$. Including the mass estimate, each shell therefore costs

```math
\widetilde O\left(\frac{u^{3/2}R^2}{\eta^2}\right).
```
Indeed the sampling cost is bounded using $\widehat q\le u$, and the mass-estimation cost is no larger since $uR\gt \eta$. The small-mass skip and clipping also bound the scheduled number of queries on a failed mass-estimation run. No uncontrolled repeat-until-success loop is needed.

For both branches, the phase marking $D$ is reversible arithmetic on the encoded vector. Reflection about the sampler output is implemented as $O_X R_0 O_X^\dagger$, with $R_0$ the known reflection about the all-zero input. Its controlled version uses the same two uncontrolled oracle calls surrounding a controlled $R_0$. Arbitrary known reflection phases also suffice for fixed-point amplitude amplification. Thus this procedure does not demand a free controlled version of an arbitrary black-box state preparation.

Select the smaller cost proxy using $u,R,d,\eta$, which are all computable before the actual shell mass is known. Split the remaining failure budget over the finite list of shell subroutines. The sum of their errors plus the discarded-tail error is less than $\varepsilon$ on joint success.

### 3. Obtain the three regimes

Let $r=R/S\ge 1$ and $z=S/\eta$. We have $u=O_p(r^{-p})$. Ignoring logarithmic factors, the smaller shell cost is bounded by

```math
\min\{\sqrt d\,z r^{1-p/2},\ z^2r^{2-3p/2}\}.
```
There are only logarithmically many shells, with $r\le O_p(z^{1/(p-1)})$.

- If $p\le 4/3$, the second expression is nondecreasing in $r$ and is at most $O_p(z^b)$ at the largest relevant radius.
- If $p\gt 4/3$, the first expression is nondecreasing and the second is decreasing. When $d\ge z^2$, the second expression is bounded by $z^2$ throughout.
- If $p\gt 4/3$ and $d\le z^2$, the two curves cross at $r=(z/\sqrt d)^{1/(p-1)}$. The common cost is $d^a z^b$, bounding the smaller cost at every radius.

Replacing $z$ by $t$ costs only powers of logarithms, since $z=O_p(t(1+\log t))$ and the growth exponent of $F_p$ in its second argument is bounded for fixed $p$. The shell count and rough centering cost are absorbed in the same bound.

Finally, if the quantum branch is chosen then its proxy is no larger than the other branch, implying $\sqrt d\le uR/\eta=O_p(S/\eta)$. Hence $\log d$ in this subroutine is at most logarithmic in accuracy. This explains why no hidden dimension logarithm is needed for arbitrarily large $d$.

## From this input to an unbiased estimator

An estimate with a high-probability error bound alone may still have an expectation very far from $\mu$: failures contribute to its expectation as well. The inherited shell estimate controls the error with high probability and does not solve that issue by itself.

The next stage of the analysis uses robust projection to control the full $p$-th error moment, then a randomized telescoping sum whose sampling distribution is chosen to preserve the rate $F_p(d,t)$. This is the distinction between the bounded-error task in Luo et al., Problem 3.1, and their unbiased task, Problem 3.2.

See [related work and source locators](../references/related-work.md).

[Return to README](../README.md)
