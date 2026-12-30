# Learning route: heavy-tailed quantum estimation and debiasing

[Selected source and bridge](anchor.md) · [Scientific account](../science/README.md)

The 30 milestones form one conceptual map: 14 background milestones establish what a bounded-error estimator knows and costs; 16 narrative milestones develop the exact-unbiasedness transfer and its consequence for convex stochastic optimization. The latter phase receives more space because the decisive work is the conversion of probability bounds into moment bounds and then into expected-cost, exactly unbiased estimates. Each phase moves from local objects to the global result. This is a project map, not a learner's assessment record.

In the source pointers, **Hamoudi** means the [verified 2021 doctoral thesis](anchor.md), whose chapters teach the foundations. More recent results and the project's proofs are in the linked science pages.

## Phase I — Background and preliminaries (M01–M14)

### M01 — Which mean is being estimated?
- **Understanding target:** Explain the expectation of a finitely encoded random vector, its Euclidean error, and why a scalar estimate does not automatically solve the vector problem.
- **Dependencies and role:** None; fixes the output and error measure.
- **Connection and sources:** The vector mean is the quantity later used as a stochastic gradient. Hamoudi §§1.2, 4.2; [access model](../science/bounded-error-input.md).

### M02 — What is controlled by a central moment?
- **Understanding target:** Interpret the bound on the expectation of the p-th power of distance from the unknown mean; distinguish it from a bound on each realized sample.
- **Dependencies and role:** M01; specifies the distribution class and known scale.
- **Connection and sources:** For p below 2, this does not give a uniform covariance bound. Hamoudi §2.2 (second-moment contrast); [access model](../science/bounded-error-input.md).

### M03 — How can an uncommon outcome matter?
- **Understanding target:** Explain how a very large value drawn with small probability contributes substantially to the mean while satisfying a moment bound.
- **Dependencies and role:** M02; connects the statistical assumption to estimation difficulty.
- **Connection and sources:** Rare large events drive truncation design and classical lower bounds. Hamoudi §§2.2, 4.1; [bounded-error theorem](../science/bounded-error-input.md).

### M04 — What does the coherent sampler provide?
- **Understanding target:** Distinguish a unitary preparation with value and auxiliary registers from an oracle for arbitrary probability entries or an ordinary measured sample.
- **Dependencies and role:** M01–M03; sets the operational model.
- **Connection and sources:** Each forward or inverse invocation is charged; a measured sample uses a forward invocation. Hamoudi §§1.1, 4.2; [access model](../science/bounded-error-input.md).

### M05 — What does success probability not tell us?
- **Understanding target:** Distinguish a high-probability accuracy guarantee, zero bias, and a bound on the p-th error moment; see why rare large errors can satisfy the first and violate the others.
- **Dependencies and role:** M02–M04; identifies the scientific problem.
- **Connection and sources:** The inherited estimator promises accuracy on successful runs, not the two stronger properties. Hamoudi §§4.1, 4.4; [bounded-error theorem](../science/bounded-error-input.md), [debiasing](../science/debiasing.md).

### M06 — How do classical sample means concentrate?
- **Understanding target:** Explain why averaging independent samples reduces bounded-variance error and how a median of robust blocks increases confidence.
- **Dependencies and role:** M02, M05; supplies a classical primitive.
- **Connection and sources:** Dimension-independent norm concentration is used for conditional vector estimates and for rough centering. Hamoudi §§2.2, 4.1; [shell estimator](../science/bounded-error-input.md).

### M07 — How does amplitude amplification find rare outcomes?
- **Understanding target:** Explain the quantum state's decomposition into marked and unmarked parts, and why reflection operations can raise the probability of the marked part without changing its normalized conditional state.
- **Dependencies and role:** M04; introduces coherent rare-event access.
- **Connection and sources:** Amplified samples are still charged, not supplied for free. Hamoudi §3.2; [shell estimator](../science/bounded-error-input.md).

### M08 — Why must the event probability itself be estimated?
- **Understanding target:** Distinguish estimating an event's mass from estimating the conditional mean, and explain the probability-dependent error bound of amplitude estimation.
- **Dependencies and role:** M03, M04, M07; completes the rare-event primitives.
- **Connection and sources:** A shell's contribution equals its mass times its conditional mean. Hamoudi §3.3; [shell estimator](../science/bounded-error-input.md).

### M09 — What changes when the value is a vector?
- **Understanding target:** Identify the trace-of-covariance quantity controlling finite-variance vector estimation and the dimension-versus-precision decision in the inherited quantum subroutine.
- **Dependencies and role:** M01, M06, M08; moves from scalar statistics to multivariate quantum estimation.
- **Connection and sources:** The scalar thesis does not establish the multivariate complexity law; that input is supplied by the cited multivariate research in [bounded-error theorem](../science/bounded-error-input.md). Hamoudi §4.4 gives the scalar foundation.

### M10 — Why do we recenter and truncate?
- **Understanding target:** Explain how a rough center near the true mean bounds the uncentered p-th moment of the shifted sample, and how a moment inequality bounds the discarded mean.
- **Dependencies and role:** M02, M03, M06; makes the unknown distribution tractable.
- **Connection and sources:** A cutoff creates a bounded-error approximation but may bias the estimate. Hamoudi §§2.2, 4.3–4.4; [center and truncate](../science/bounded-error-input.md).

### M11 — What does dividing data into radial shells buy?
- **Understanding target:** Reason about a shell's radius, mass bound, and mean contribution; explain how increasing radii yields smaller mass bounds.
- **Dependencies and role:** M08–M10; establishes a multiscale decomposition.
- **Connection and sources:** The input theorem separately budgets contributions from frequent and rare shells. Hamoudi §4.4 (scalar value intervals); [shell method](../science/bounded-error-input.md).

### M12 — Why use two different shell estimators?
- **Understanding target:** Distinguish masked bounded-variance estimation from amplitude-estimated mass times amplified conditional sample mean; explain why their costs depend differently on dimension and shell mass.
- **Dependencies and role:** M07–M11; assembles the two branches.
- **Connection and sources:** The inherited shell method switches at the cheaper known cost proxy. Failed amplification is masked, not postselected at zero cost. Hamoudi §§3.2–3.3, 4.4; [shell estimator](../science/bounded-error-input.md).

### M13 — Where do the three complexity regimes come from?
- **Understanding target:** Explain the role of the transition p = 4/3 and the dimension threshold d = (sigma/epsilon)^2; identify when the dimension-independent ceiling takes over.
- **Dependencies and role:** M09–M12; joins the shell costs into the rate function.
- **Connection and sources:** The full regime calculation is inherited from the cited Senge (2026) work, not a new result of this project. [Rate calculation](../science/bounded-error-input.md).

### M14 — What exactly is the bounded-error theorem supplying?
- **Understanding target:** State its input, charged query access, norm accuracy, failure parameter, worst-case budget, and the limits of that guarantee.
- **Dependencies and role:** M01–M13; synthesizes the background.
- **Connection and sources:** This theorem is the reusable black-box input to the transfer; exact unbiasedness and a controlled p-th error moment still have to be established. Hamoudi §§4.2–4.6 (scalar context); [bounded-error theorem](../science/bounded-error-input.md), [scientific overview](../science/README.md).

## Phase II — Narrative and innovation (M15–M30)

### M15 — How can a reference point have a stronger moment?
- **Understanding target:** Explain why selecting a robust center from five independent samples suppresses the probability of a very bad center, and how at least three good samples control its distance from the mean.
- **Dependencies and role:** M02, M03, M06, M10; builds the reference for controlling estimator failures.
- **Connection and sources:** A stronger moment bound for the center, not for the raw data, enables the projection argument. [Debiasing](../science/debiasing.md).

### M16 — What does projection accomplish when the estimator fails?
- **Understanding target:** Understand projection onto a ball around the reference point, including nonexpansion when the true mean is inside and a bound in terms of the reference error when it is outside.
- **Dependencies and role:** M05, M15; introduces a controlled output space.
- **Connection and sources:** The projected output must be analyzable even when the original bounded-error estimator returns an arbitrary value. [Debiasing](../science/debiasing.md).

### M17 — How are projection radius and confidence chosen?
- **Understanding target:** Explain the opposing effects of increasing radius and decreasing failure probability, and why the two scales are chosen jointly as precision tightens.
- **Dependencies and role:** M14–M16; sets the single-scale moment budget.
- **Connection and sources:** The robust-center tail controls an outside-ball event; the confidence parameter controls failed estimates inside the ball. [Debiasing](../science/debiasing.md).

### M18 — How does a probability bound become a moment bound?
- **Understanding target:** Partition the projected estimator's p-th error into successful, failed-inside-ball, and outside-ball cases; explain why all can be made small at the inherited query order.
- **Dependencies and role:** M14–M17; completes the moment-controlled building block.
- **Connection and sources:** The resulting estimator has controlled p-th error but need not be unbiased. [Debiasing](../science/debiasing.md).

### M19 — Why arrange estimates at geometrically finer precision?
- **Understanding target:** Recognize a sequence converging to the true mean in p-th mean error, and distinguish the growth in query cost from decay of expected corrections.
- **Dependencies and role:** M13, M18; constructs the convergent approximation sequence.
- **Connection and sources:** Differences of adjacent levels generate a telescoping identity that would be infinite if evaluated directly. [Randomized precision](../science/randomized-level.md).

### M20 — How does one random level replace an infinite sum?
- **Understanding target:** Explain why weighting the chosen adjacent-level difference by the reciprocal of its selection probability reproduces the sum of expected differences.
- **Dependencies and role:** M19; states the debiasing mechanism.
- **Connection and sources:** A base estimate plus the randomized correction returns an exactly unbiased classical vector, under the stated summability conditions. [Randomized precision](../science/randomized-level.md).

### M21 — Why is telescoping expectation justified?
- **Understanding target:** Explain absolute summability of expected differences and convergence of the level means; distinguish the formal infinite identity from a valid interchange with expectation.
- **Dependencies and role:** M18–M20; verifies exact rather than approximate unbiasedness.
- **Connection and sources:** No residual truncation bias is left by an artificial finite level cap. [Randomized precision](../science/randomized-level.md).

### M22 — When does the expected query cost converge?
- **Understanding target:** Relate the increase of the per-level query budget to the decreasing probability of selecting the level; distinguish a uniform expected budget from a worst-case cap on realized queries.
- **Dependencies and role:** M13, M19, M20; controls the work of sampling the correction.
- **Connection and sources:** The random level is unbounded; its cost-weighted geometric series must converge despite logarithmic overhead factors. [Randomized precision](../science/randomized-level.md).

### M23 — When does the p-th error moment converge?
- **Understanding target:** Explain how the reciprocal-probability correction enlarges high-level outputs and why moment convergence imposes the opposite inequality on the probability exponent from cost convergence.
- **Dependencies and role:** M18–M22; controls the statistical effect of the correction.
- **Connection and sources:** The correction's expected p-th power is weighted by selection probability raised to the power 1 minus p. [Randomized precision](../science/randomized-level.md).

### M24 — What changes under squared loss?
- **Understanding target:** Distinguish fixed p below 2, where the cost and moment exponents admit a strict overlap, from p = 2, where the high-dimensional ceiling can close that overlap.
- **Dependencies and role:** M13, M22, M23; tests the boundary rather than extrapolating the proof.
- **Connection and sources:** The endpoint uses an ordinary sample mean in the high-dimensional regime and the low-dimensional quantum rate for all finer precisions otherwise. [Endpoint and frontier](../science/mean-frontier.md). For 4/3 < p < 2 explain how the [positive trigger](../science/vector-variance.md) avoids paying for empty shells and why the second moment needs a robust center.

### M25 — What makes the unbiased rate sharp?
- **Understanding target:** Combine the projected estimates and randomized correction with the endpoint branch and inherited lower bound; state how the resulting all-regime upper and lower bounds agree up to polylogarithms.
- **Dependencies and role:** M14–M24; synthesizes the estimation result.
- **Connection and sources:** The claim is in expected queries with the prescribed p-th error moment, not an exact gate count or runtime statement. [Endpoint and frontier](../science/mean-frontier.md). Use moment monotonicity to transfer the lower bound to [squared loss](../science/vector-variance.md) and find where the low-dimensional level law has room to converge.

### M26 — Why does stochastic optimization ask for unbiased gradients?
- **Understanding target:** Distinguish a chosen subgradient (the gradient when differentiable) from a noisy oracle vector with that conditional mean; explain why bias can introduce a systematic direction error.
- **Dependencies and role:** M01, M05, M25; transfers the estimation result to an iterative task.
- **Connection and sources:** Every iterate is itself data-dependent; fresh randomness provides the required conditional guarantee. Hamoudi §§8.3.1–8.3.2; [convex optimization](../science/convex-optimization.md).

### M27 — How can an optimization step work under heavy tails?
- **Understanding target:** Understand bounded domain geometry, projection, and a one-step progress inequality designed for p-th rather than second-moment noise.
- **Dependencies and role:** M02, M16, M26; supplies the optimization proof's local mechanism.
- **Connection and sources:** The centered subgradient-estimation moment bound is the usable resource; finite variance of the original noise is not assumed. Hamoudi §8.3.2 for the standard projection/convexity idea; [convex optimization](../science/convex-optimization.md).

### M28 — How are iteration count and estimation precision balanced?
- **Understanding target:** Explain why solving each gradient estimation problem at the final objective precision can be wasteful; connect the required per-step p-th error to the final optimization accuracy.
- **Dependencies and role:** M25–M27; joins local progress across iterations.
- **Connection and sources:** The total query count multiplies the number of gradient updates by a uniform expected cost at the chosen inner precision. [Quantum query bound](../science/convex-quantum-upper.md). Above 4/3 show why a constant inner precision now suffices.

### M29 — What proves the strict fixed-tail quantum improvement?
- **Understanding target:** Compare the two quantum exponents in the fixed-p regimes with the classical exponent p/(p-1), and explain why two opposite linear objectives with rarely nonzero samples force a classical algorithm to see the rare informative event.
- **Dependencies and role:** M03, M13, M25, M28; interprets the upper bound against a defined classical-access comparator.
- **Connection and sources:** The separation is dimension-independent in query complexity for fixed p below 2 and fixed problem scales; it is not a hardware or practical-runtime guarantee. [Classical comparison](../science/convex-query-comparison.md). Compare with the [hidden-sign argument](../science/convex-quantum-upper.md#why-the-worst-dimension-requires-quadratic-work) for the quantum lower bound in growing dimension.

### M30 — What is proved, inherited, and still limited?
- **Understanding target:** Retell the full path from coherent heavy-tailed sampling to bounded-error input, robust projection, unbiased geometric correction, and projected convex optimization while distinguishing the inherited rates from the new transfer.
- **Dependencies and role:** M01–M29; integrates the complete scientific story.
- **Connection and sources:** Explain why unbounded random levels, ideal arithmetic, callable inverses, known moment scale, and expected-query accounting are load-bearing. Distinguish statistical and query guarantees from time, storage, finite-precision implementation, or a claim of optimality at each fixed dimension. [Scientific overview](../science/README.md), [bounded-error input](../science/bounded-error-input.md), [debiasing](../science/debiasing.md), [convex optimization](../science/convex-optimization.md).
