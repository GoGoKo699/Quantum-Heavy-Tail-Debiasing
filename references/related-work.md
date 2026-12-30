# Related work and scope

The project studies **exactly unbiased multivariate mean estimation with a heavy-tailed error moment**, using a reusable quantum sample-preparation oracle and its inverse. It builds on known bounded-error estimation and randomized multilevel debiasing; the contribution is the all-regime expected-query law and its consequence for heavy-tailed convex stochastic optimization.

## Closest previous results

### Luo, Liu, Allcock, Zhang and Lui (2026)

[Quantum Speedups for Stochastic Optimization with Heavy-Tailed Noise](https://arxiv.org/abs/2607.25492), arXiv:2607.25492.

This is the closest problem statement and lower-bound source. Definition 2.2 defines coherent preparation of a finite-valued random vector in a computational-basis value register, with normalized auxiliary states. Problems 3.1 and 3.2 distinguish high-probability error from unbiased estimation with controlled $p$-th error moment.

- Theorem 3.4 gives a bounded-error estimator via robust centering, truncation and the bounded-variance quantum vector estimator.
- Algorithm 2 and Theorem 3.7 already prove exact unbiasedness using multilevel randomization, with the same $`\widetilde O_p(\sqrt d\,(\sigma/\varepsilon)^b)`$ expected-query rate as their bounded-error construction, where $b=p/[2(p-1)]$.
- Theorem 3.9 gives the lower bound for Problem 3.1; Theorem 3.10 gives the corresponding lower bound for Problem 3.2 with **worst-case expected** query count. Both are explicitly attributed and used here, not proved afresh. They establish the three regimes later matched by the bounded-error result of LAIF.
- Theorem 5.3, Algorithm 4 and the projected stochastic subgradient analysis in Appendix E.2 show how the unbiased mean estimator is used in convex stochastic optimization. The present project retains that optimization framework and replaces its mean-estimation cost.

In terms of the dimension $d$ and accuracy ratio $t=\sigma/\varepsilon$, the lower bound of either mean-estimation theorem is $\Omega_p(F_p(d,t))$. Write

```math
b=\frac{p}{2(p-1)},\qquad a=\frac{3p-4}{4(p-1)}.
```

For $1\lt p\le4/3$,

```math
F_p(d,t)=t^b.
```

For $4/3\lt p\le2$,

```math
F_p(d,t)=\min\{d^a t^b,t^2\}.
```

The unbiased lower bound is the one pertinent to the new theorem in this project.

Source inspection: the [author-distributed complete v1 preprint](https://www.researchgate.net/publication/410931429_Quantum_Speedups_for_Stochastic_Optimization_with_Heavy-Tailed_Noise) was available and read at Definition 2.2, Lemma 3.3, Problems 3.1–3.2, Theorems 3.4, 3.7, 3.9–3.10, Algorithm 2, Theorem 5.3 and relevant appendices. The revised version's arXiv abstract and version metadata were available, but its full exact v2 PDF was not directly accessible during source inspection. The authors' later [QTML 2026 extended abstract](https://indico.nithecs.ac.za/event/12/contributions/506/attachments/379/416/QTML_On_the_Query_Complexity_of_Quantum_Mean_Estimation_For_Multivariate_Heavy_Tailed_Distributions%20%281%29.pdf), presented on [8 December 2026](https://indico.nithecs.ac.za/event/12/contributions/506/), independently states the same access model (Definition 1.3), the two estimation tasks (Problems 1.4–1.5), and the rates and lower bounds for both (Tables 1–2). The source boundary is therefore precise: the numbered theorem references above refer to the inspected v1 text.

### Senge / LAIF (2026)

[LAIF: Autoresearch for the Rest of Us. A Framework for Open Computational Problems, with its Results of October and November 2026](https://arxiv.org/abs/2612.01141v1), Section 10.31.3, December 2026.

The all-regime **bounded-error** rate $\widetilde O_p(F_p(d,t))$ was already reported in the LAIF project on 6 November 2026. Senge's [pinned detailed proof and remarks](https://github.com/ssenge/LAIF/blob/eed24c0d3138b37a92e6788444067fa6929f9f9c/laif/heavy-tailed-quantum-mean-estimation/README.md) identify the same switch between the bounded-variance quantum estimator and amplitude-amplified classical conditional estimation of rare shells. The exposition on our [bounded-error input page](../science/bounded-error-input.md) explicitly credits this result.

Importantly, the LAIF proof's scope remark excludes the unbiased task and the convex method from that result. A direct substitution of the sharper bounded-error rate into the original multilevel schedule does not give an immediate dimension-uniform bound. In the region where the inherited rate is $t^2$, the cost of the original geometric precision schedule of Luo et al. grows relative to its level probability when $p\gt 3/2$, and yields a borderline sum at $p=3/2$. For every fixed $d$, sufficiently fine levels ultimately leave that region, so this observation concerns the uniform dependence on $d$ and accuracy; it is not a claim that the original expected cost diverges for every fixed $d$.

Source inspection: Section 10.31.3 in the December preprint was available through a publicly indexed PDF and the detailed project text was retrieved at GitHub commit eed24c0d3138b37a92e6788444067fa6929f9f9c (README blob 7b6437d247d545ca9c5b3da824ad80f2f7afee70). The stable arXiv citation and source commit are supplied above; the proof text, rather than only the summary or its reported emulation tests, was inspected. LAIF describes the result as a claim accompanied by emulation; no independent human peer-review status is inferred.

## The stronger loss and the conditional sample

[Luo et al. v2](https://arxiv.org/html/2607.25492v2), Problem 3.2 and Theorem 3.10, also give the p-th error formulation and the lower bound used here. The previously recorded inspection of v1 above concerns the original theorem. For p below two an L² guarantee implies the Lᵖ guarantee by Jensen. The reverse inference fails.

The [bounded sine estimator](https://github.com/GoGoKo699/Bounded-Unbiased-Amplitude-Estimation/blob/231feac78ac96e59fd95b4bb678fecea9652e6ab/science/variance-proof.md) supplies the law of the mass reading. The [positive-reading lemma and threshold](https://github.com/GoGoKo699/Quantum-Mean-Variance-Threshold/blob/f49ab59d1484eed9607ffcf239fcb082e891797e/science/positive-reading.md) combine its spectral gap with unknown-mass search. Senge already uses conditional vectors in a bounded-error construction. Here [one weighted shell](../science/vector-variance.md) handles every trial without a truncation radius or a cap on search. Robust centering controls the squared contribution of the random shell means. A separate change of projection radius and level law treats small dimensions.

The resulting second moment permits the ordinary squared-distance proof for projected descent. The [affine sign lower bound](../science/convex-quantum-upper.md#why-the-worst-dimension-requires-quadratic-work) uses the standard degree growth of query amplitudes on Boolean inputs, as in [Beals et al., Lemma 4.1](https://arxiv.org/abs/quant-ph/9802049), followed by a bound on vector correlation.

## Inherited techniques

- [Cornelissen, Hamoudi and Jerbi, *Near-Optimal Quantum Algorithms for Multivariate Mean Estimation*](https://arxiv.org/abs/2111.09787) (STOC 2022). The bounded-norm estimator in Theorem 3.3 and the multivariate bounded-covariance estimator in Theorem 3.4 supply the quantum subroutine used on truncated vectors. The paper already splits a distribution into norm bands and treats the bounded-variance quantum/classical crossover; neither of these ideas alone is new here. The [authors' full paper](https://yassine-hamoudi.github.io/files/publications/Mean.pdf) was inspected, especially Sections 3.1–3.3. Luo et al. explain applicability in the coherent sampling model in their Lemma 3.3 and Appendix A.1.
- [Sidford and Zhang, *Quantum Speedups for Stochastic Optimization*](https://arxiv.org/abs/2308.01582) (NeurIPS 2023). Their [published paper](https://proceedings.neurips.cc/paper_files/paper/2023/hash/6ed9931d6e1fb6a85efa1b2c014a47e1-Abstract-Conference.html), Algorithm 1 and Theorem 4, converts biased multivariate bounded-variance estimates into unbiased, low-variance estimates using randomized multilevel Monte Carlo. Luo et al. develop that idea for $p$-th moments. Randomized telescoping is therefore an inherited technique, not a new algorithmic primitive invented by the present project.
- [Blanchet, Szegedy and Wang, *Quadratic Speed-up in Infinite Variance Quantum Monte Carlo*](https://arxiv.org/abs/2401.07497) (2024). Their scalar estimation results provide the heavy-tailed one-dimensional benchmark. They do not characterize the full multivariate unbiased task.
- [Hamoudi, *Quantum Sub-Gaussian Mean Estimator*](https://arxiv.org/abs/2108.12172) (ESA 2021). Scalar quantum truncation and quantile methods motivate the treatment of probability tails.
- [Minsker, *Geometric Median and Robust Estimation in Banach Spaces*](https://arxiv.org/abs/1308.1334) (Bernoulli 2015). Robustly combine independent, weakly concentrated vector statistics. Our robust centering and the bounded conditional sampling analysis use elementary versions of this principle.
- [Brassard, Høyer, Mosca and Tapp, *Quantum Amplitude Amplification and Estimation*](https://arxiv.org/abs/quant-ph/0005055) (Contemporary Mathematics, 2002) and [Yoder, Low and Chuang, *Fixed-Point Quantum Search with an Optimal Number of Queries*](https://arxiv.org/abs/1409.3305) (Physical Review Letters, 2014). These are the amplitude-estimation and fixed-point-amplification primitives behind the cost of rare conditional samples. No claim of novelty is made for either primitive.

## What remains as the new result

The inherited shell estimator and its three-regime bound settle the bounded-error task. They do not automatically provide an estimator whose expectation equals the unknown mean or whose entire error distribution has the required $p$-th moment.

This project first obtains control of the full error moment through a robust reference point and projection. It then selects a random-level decay that is compatible with both the $p$-moment series and the **fastest possible growth** of the inherited query bound with precision. This closes the all-regime expected-query law for the unbiased task (Problem 3.2 of Luo et al.). At $p=2$ the ordinary classical sample mean is used on the high-dimensional side; at lower $p$ the decay can be chosen so that both series are finite uniformly in dimension. This is a rate-preserving extension of known debiasing, rather than a different bounded-error estimator.

The optimization consequence is a dimension-independent query upper bound for heavy-tailed convex stochastic optimization at each fixed $1\lt p\lt 2$, in the specified coherent stochastic gradient access model. This is a query-complexity comparison against classical stochastic sampling, not a claim of practical speedup, and not an optimal quantum bound for every convex objective.

The research comparison is bounded by the cited primary texts and identifiable later results. It does not certify a globally exhaustive priority search or imply peer review of the current theoretical derivation.

[Return to README](../README.md)
