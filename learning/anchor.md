# Educational anchor and bridge

**Selected source:** Yassine Hamoudi, *Quantum Algorithms for the Monte Carlo Method*, doctoral thesis in computer science, Université de Paris, defended 7 July 2021. [Author-hosted full thesis (PDF)](https://yassine-hamoudi.github.io/files/other/PhDthesis.pdf). The contents, title page and relevant sections were verified in the 178-page author-hosted document. The source is accessible from the author's [research page](https://yassine-hamoudi.github.io/).

This thesis is useful as a pedagogical introduction to the shared statistical and coherent-query concepts. Its scalar bounded-variance techniques are not the more general heavy-tailed multivariate theorem, exact-unbiasedness transfer, or new optimization consequence developed here.

## Read just the relevant parts

Section and page labels below use the thesis's own printed numbering (the PDF includes front matter).

| Thesis location | What to take from it | Project connection |
|---|---|---|
| [§2.2, pp. 12–14](https://yassine-hamoudi.github.io/files/other/PhDthesis.pdf#page=22) | Markov and concentration inequalities | Moment-to-tail bounds and independent robust estimates (M02–M06, M15–M18) |
| [§3.2, pp. 18–19](https://yassine-hamoudi.github.io/files/other/PhDthesis.pdf#page=28) | The good/bad-state description and amplification of marked probability | Charged conditional sampling (M07, M12) |
| [§3.3, pp. 20–21](https://yassine-hamoudi.github.io/files/other/PhDthesis.pdf#page=30), especially Theorem 3.3.1 | Probability-sensitive amplitude-estimation error | Estimating the mass of each shell (M08, M12) |
| [§4.2, pp. 30–31](https://yassine-hamoudi.github.io/files/other/PhDthesis.pdf#page=40), Definitions 4.2.1–4.2.4 | Classical and coherent access to a random variable | Our explicit sampler and inverse model (M01, M04, M14) |
| [§§4.3–4.4, pp. 31–37](https://yassine-hamoudi.github.io/files/other/PhDthesis.pdf#page=41), Theorem 4.4.2 | Quantiles, value intervals and scalar bounded-variance mean estimation | Why recentering, truncated contributions and confidence matter (M09–M14) |
| [§8.3.2, pp. 103–105](https://yassine-hamoudi.github.io/files/other/PhDthesis.pdf#page=113), Definition 8.3.4 and Proposition 8.3.5 | Conditional gradient estimates and projected stochastic subgradient descent | Motivation for unbiasedness and optimization geometry (M26–M29) |

None of the remaining chapters is a prerequisite for the project.

## Translate the model

The thesis describes a scalar random variable and operations that prepare or measure a coherent encoding or apply value-dependent predicates. In [our access model](../science/bounded-error-input.md), the random value is instead a finite-dimensional vector $X$, with mean $\mu$ and known central p-th moment scale $\sigma$. The state-preparation unitary $O_X$ coherently writes the value in an encoded register, with arbitrary normalized auxiliary states. Its inverse is also callable. Reversible arithmetic on the value implements shell predicates and known phase operations. Both sampler directions are charged. This is a specified oracle model, not free access to arbitrary probabilities or to every underlying random seed.

The thesis uses the letter p for a marked-state probability in its amplification and estimation chapters. In our project p denotes the tail index, while q denotes a shell's probability. The thesis's time/experiment count corresponds only in spirit to our charged preparation-and-inverse query account, not to a claim of identical arithmetic or physical runtime.

In the scalar sub-Gaussian theorem, the scale is a standard deviation and the approximation succeeds with prescribed confidence. We use a known bound on the p-th central norm moment, with a vector norm error and fixed $1\lt p\le 2$. When p is below 2, the assumption is weaker than a uniform bound on the second moment. The more recent multivariate bounded-variance result and Senge's heavy-tailed bounded-error rate supply the additional ingredients in [the science account](../science/bounded-error-input.md); they are not consequences claimed in this thesis.

## A small example of the obstacle

Suppose a scalar takes value 0 with probability 0.99 and 100 with probability 0.01. Its mean is 1, but 100 independent classical samples can all be zero. The rare event is small in probability, not small in contribution to the mean. In the coherent model, a predicate for the large value marks probability 0.01; amplitude amplification can increase that marked probability with query cost scaling as the inverse square root of the original mass. An amplitude estimate controls the mass, and a conditional estimate controls the value. The two must be combined to estimate the contribution to the mean; neither alone suffices.

For an independent illustration of why unbiasedness is stronger than a typical-error guarantee, consider any estimator that returns the true scalar mean plus 0 on 99% of its runs and plus 100 on 1% of them. The estimator is very accurate on most runs, but its bias is 1; its p-th error moment is controlled by the rare large error, not the typical outcome. This example illustrates the logical distinction, not an assumption that the real estimator has a known bad-run error.

## Using the same rotation twice

In §§3.2–3.3 call the marked probability q. In Theorem 3.2.1 the good vector is unchanged by amplification. In the [one-shell construction](../science/vector-variance.md), a fresh amplified measurement therefore has the correct conditional vector law. Theorem 3.2.3 assumes q is positive. Our sine clock enforces that promise by returning zero with certainty at q = 0. The gap above its first reading controls the expected cost, even when q is tiny. The amplitude estimate in Theorem 3.3.1 alone would leave open whether the reported vector has exactly the right expectation.

## Steps beyond the anchor

1. **Use an inherited multivariate bounded-error theorem.** The source teaches scalar bounded-variance estimation, not the heavy-tailed three-regime rate. [The input theorem](../science/bounded-error-input.md) records its later attribution and explains how moment-dependent shell masses, capped amplification, vector estimation and truncation yield that input.
2. **Repair the statistical guarantee.** Accuracy with high probability does not control the estimator's output on every failed run. A separate robust center and projection give an approximation sequence with controlled p-th error moments. The failure and outside-ball contributions are bounded in [the proof](../science/debiasing.md).
3. **Remove bias at finite expected work.** The randomized level correction telescopes expected differences exactly. A convergent cost series and a different convergent p-th moment series are both required. The thesis's earlier amplitude-estimation and stochastic-gradient tools do not supply this debiasing argument. The [randomized correction proof](../science/randomized-level.md) handles both sums; the [variance endpoint](../science/mean-frontier.md) is separate.
4. **Connect to optimization.** The thesis's stochastic subgradient discussion gives the standard convexity and conditional-expectation motivation; our [optimization argument](../science/convex-optimization.md) works under a specified p-th noise-moment bound and accounts for the expected gradient-oracle queries. It does not merely apply the finite-variance estimate in Proposition 8.3.5 where that moment may be large.

Use the [30-milestone map](README.md) for the complete conceptual route and [the science entrypoint](../science/README.md) for the exact statements. Primary research references are retained with the corresponding proofs; the single educational anchor is not the sole scholarly source of the result.
