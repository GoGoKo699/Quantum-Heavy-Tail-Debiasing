# Scientific account

A high-probability error guarantee says nothing about the expectation of an arbitrarily bad failed output. This distinction matters in stochastic optimization. The model, transfer and optimization result form a connected proof:

1. [Bounded-error input](bounded-error-input.md): coherent sampling oracle, inherited dyadic shell method and dimension-dependent crossover. Both inverse calls and measured samples are charged.
2. [Exact unbiased estimation](debiasing.md): control the higher moment of a center built from five samples, project the output to control failure tails, and [telescope randomized precision corrections](randomized-level.md). The random-level exponent must fit between query growth and moment summability. The [finite-variance endpoint and lower bound](mean-frontier.md) complete the frontier.
3. [Unbiased estimation under squared loss](vector-variance.md). Above 4/3 a positive clock reading pays for exact search on one random shell. For smaller dimensions, projection and a different level law also control the second moment.
4. [Convex stochastic optimization](convex-optimization.md): use the conditionally unbiased estimate in projected descent, derive the [quantum upper bound](convex-quantum-upper.md), and [compare to classical sampling](convex-query-comparison.md) using rare informative gradients.

The first three steps concern one unknown distribution. The fourth permits a new law at each adaptively chosen point, subject to uniform centered-moment and subgradient assumptions. The mean-estimation lower bound is inherited; the optimization comparison uses direct classical and quantum lower bounds. Full attribution and source limits are in [related work](../references/related-work.md).

Study the [learning map](../learning/README.md) or reproduce the [finite checks](../verification/README.md), which support selected identities and examples without replacing the proofs.

[Return to README](../README.md)
