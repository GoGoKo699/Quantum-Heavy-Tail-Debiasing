# An unbiased vector estimate with finite variance

**Theorem.** In the [finite-valued reversible model](bounded-error-input.md#access-model) suppose E‖X−μ‖ᵖ ≤ σᵖ for fixed 4/3 < p < 2. For 0 < ε ≤ σ there is an exactly unbiased estimate with E‖estimate−μ‖² ≤ ε² using Oₚ((σ/ε)²) expected sampler calls, uniformly in dimension and range. Both directions count. The output is a classical vector and the norm is Euclidean. For 1 < p ≤ 4/3 even the [scalar obstruction](https://github.com/GoGoKo699/Quantum-Mean-Variance-Threshold/blob/f49ab59d1484eed9607ffcf239fcb082e891797e/science/proof.md) rules out such uniform finite work.

A cutoff can lose part of the mean. Trying to sample every selected shell until success can hang on an empty shell. The spacing of the sine clock outcomes lets us avoid both problems.

## One random shell at p = 3/2

Work in units of σ, so take σ = 1 here. For the original scale, multiply the answer for X/σ by σ and target ε/σ.

1. Measure three independent samples, choose their closest pair and take its midpoint Z. Break ties by index. These three preparations are charged. Reuse Z across repetitions.
2. Write Y = X−Z for fresh inputs. Draw B = 2ʲ with j the number of tails before the first head of a fair coin. Thus π_B = 1/(2B). At B = 1 mark ‖Y‖ ≤ 1. Otherwise mark B/2 < ‖Y‖ ≤ B. No range limit enters the draw.
3. Run the length L = max(2,⌈B^(3/4)⌉) sine clock on the membership predicate. If its reading H is zero, set C = 0. Otherwise use fresh calls to draw V with the law of Y conditioned on membership and set **C = H V / π_B**.
4. Return Z plus the average of N conditionally independent corrections C. The choice N = ⌈6500/ε²⌉ suffices. The constant is conservative.

### Why the center needs a stronger moment

Let R be the second smallest of the three distances Dᵢ = ‖Xᵢ−μ‖. Two pilots are within R. The closest pair is at most 2R apart and contains at least one of those two, hence ‖Z−μ‖ ≤ 2R. Since R³ ≤ Σ_{i < j} Dᵢ^(3/2) Dⱼ^(3/2), independence gives E‖Z−μ‖³ ≤ 24. With A = E[‖Y‖^(3/2) | Z], the power inequality gives

```math
A\le\sqrt{2}(1+\|Z-\mu\|^{3/2}),\qquad \mathbb E A^2\le 100.
```

A single pilot can break this argument and the estimator itself. Put probability q = 1/(4B^(3/2)) at a distant dyadic B and the rest at zero. The centered input moment is at most 2q B^(3/2). If the pilot is B, the shell B has mass 1−q and value −B throughout. Its squared contribution after reweighting is at least 2B³(1−q)² in conditional expectation. Subtracting the squared conditional mean costs at most B². Even multiplied by the pilot probability q the variance diverges with B.

### Why rare conditional sampling is affordable

Fix Z and B and write q for the marked probability. Use the [positive-reading lemma](https://github.com/GoGoKo699/Quantum-Mean-Variance-Threshold/blob/f49ab59d1484eed9607ffcf239fcb082e891797e/science/positive-reading.md) with V the centered label. Write α = π/(L+1). The sine-basis outcome k gives H = (1−cos(kα)/cos α)/2. This clock has

```math
\mathbb E H=q,\qquad \mathbb E H^2\le q^2+40q/L^2,
```

```math
\Pr(H\gt0)\le\min\{1,(L+1)^2q/3\}.
```

The last bound follows since k = 2 gives the first positive reading, at least 3/(L+1)². The clock costs L+1 preparations and L inverses. To control a reflection, conjugate a controlled reflection about zero by the ordinary sampler and its inverse. Membership uses known arithmetic on the label.

At q = 0 the search is never started. For q > 0, after a positive reading, use doubling windows K = 1,2,4,… . Per window try one direct sample and then up to three fresh searches with uniform j from 0 to K−1 Grover steps, stopping at the first hit. Each search costs j+1 forward calls and j inverses. The lemma proves expected cost O(1/√q) and exact conditional output since the direction of the marked state stays fixed. This also works with arbitrary auxiliary registers. At q = 1 the direct sample succeeds immediately.

The extra cost averaged over readings is O(min(1,L²q)/√q) = O(L). This bound needs no lower promise on q. At q = 1/256 and L = 8 the clock fires with probability about 0.04058. Multiplying by a binary firing indicator would give over ten times the desired weight. The actual reading has mean 1/256.

## Second moment and expected calls

Condition on Z. For shell B let q_B denote its probability and m_B = B^(3/2) q_B. Since the conditional draw uses fresh calls, the expected product of H and V, counting the zero outcomes, equals the shell's contribution to E[Y | Z]. Thus E[C | Z] = μ−Z. There are finitely many occupied shells per input. The unbounded random index still assigns the correct weight to each of them.

Let S = Σ m_B, summed over dyadic B including 1. On outer shells B ≤ 2‖Y‖, so S ≤ 1 + 2^(3/2) A. This implies E S² ≤ 1602 and E S ≤ 41. The bound ‖V‖ ≤ B gives

```math
\begin{aligned}
\mathbb E[\|C\|^2\mid Z]
&\le\sum_B \frac{B^2}{\pi_B}(q_B^2+40q_B/L^2)\\
&\le 2\sum_B(m_B^2+40m_B)\\
&\le 2(S^2+40S).
\end{aligned}
```

Here L is the length for the summand B. Taking expectations gives less than 6500. Conditional independence makes the variance of the average at most this bound divided by N after averaging over Z. The complete conditional mean is μ for **every** Z, so sharing the pilots adds no variance term.

The expected calls are at most three plus a constant times

```math
N\sum_B\pi_B L=O(N),\qquad \sum_{j\ge0}2^{-j/4}\lt\infty.
```

The draw and every triggered search terminate almost surely. The result assumes exact arithmetic and gates, with no deterministic call cap. It gives no bound on the cost of processing or writing d coordinates.

## Other exponents and sharpness

For general fixed 4/3 < p < 2, still in normalized units, choose

```math
\begin{aligned}
\pi_B&=(1-2^{-2(p-1)})B^{-2(p-1)},\\
L&=\max(2,\lceil B^{p/2}\rceil),\qquad m_B=B^p q_B.
\end{aligned}
```

Replace the pilot exponents 3 and 3/2 by 2p and p. The same argument gives E‖Z−μ‖^(2p) ≤ 3·2^(2p) and E(Σ m_B)² = Oₚ(1). The second moment costs Oₚ(Σ(m_B²+m_B)) conditionally. The expected work per correction sums as Σ B^(2−3p/2), finite exactly above 4/3. Necessity at equality needs the common-null proof linked above, since a divergent series for one algorithm alone proves no obstruction.

Write t = σ/ε. The [Luo et al. lower bound](mean-frontier.md#lower-bound-and-scope) transfers by Jensen's inequality. For d ≥ t² this proves Θₚ(t²) worst-case expected queries, with no logarithmic loss. It also proves sharpness when the worst case ranges over all dimensions. At p = 3/2 this leaves room for faster estimation in small dimension.

## The sharper bound when d ≤ t²

Suppose E‖X−μ‖ᵖ ≤ σᵖ, 4/3 < p < 2 and t = σ/ε > 1. Put a = (3p−4)/(4p−4) and b = p/(2p−2). In this regime an exactly unbiased estimate with mean-square error at most ε² costs Õ(dᵃ tᵇ) expected calls for fixed p. At p = 3/2 this is Õ(d^(1/4) t^(3/2)). The [existing lower bound](mean-frontier.md#lower-bound-and-scope) applies since the second-moment guarantee implies the p-th moment guarantee by Jensen's inequality.

**Control all trials.** For a target 0 < h ≤ ε, take the [five-sample center](debiasing.md#a-robust-sample-center) Z and write W = ‖Z−μ‖. Then E W^(2p) ≤ Cₚ σ^(2p) with Cₚ = 21·3^(2p). Set

```math
R=(8C_p\sigma^{2p}/h^2)^{1/(2p-2)},\qquad \delta=h^2/(16R^2).
```

Run the [bounded-error algorithm](bounded-error-input.md) independently at accuracy h/2 and failure probability δ. Project its output onto the closed ball of radius R about Z to obtain H(h). When W ≤ R, projection cannot increase the error on success and bounds it by 2R on failure. When W > R the error is at most 2W. Thus

```math
\begin{aligned}
\mathbb E\|H(h)-\mu\|^2
&\le h^2/4+4R^2\delta+4\mathbb E[W^2 1_{\{W\gt R\}}]\\
&\le h^2/2+4C_p\sigma^{2p}/R^{2p-2}=h^2.
\end{aligned}
```

The extra confidence costs only logarithmic factors since log(1/δ) = Oₚ(1 + log(σ/h)). Every level stays in the dimension-dependent regime. Including the pilot calls, the cost is Õ(dᵃ (σ/h)ᵇ).

**Remove the bias.** Choose γ = (b+2)/2, so b < γ < 2. Put ρ = 2^(−γ) and hⱼ = h₀ 2^(−j). Draw J ≥ 1 independently with probabilities qⱼ = (1−ρ)ρ^(j−1). Return

```math
Y=H(h_0)+\Delta_J/q_J,\qquad \Delta_j=H(h_j)-H(h_{j-1}),
```

using three fresh runs. The L² norm of Δⱼ is at most 3h₀ 2^(−j). The increments are absolutely summable in L¹, so their expectations telescope to μ − E H(h₀). Hence E Y = μ. Moreover

```math
\begin{aligned}
\mathbb E\|Y-\mu\|^2
&\le 2h_0^2+2\sum_{j\ge1}\mathbb E\|\Delta_j\|^2/q_j\\
&\le h_0^2\left[2+\frac{9}{2(1-\rho)(1-1/(4\rho))}\right].
\end{aligned}
```

Choose h₀ equal to ε divided by the square root of the bracket. Expected cost converges because the level costs grow as 2^(bj) times at most a polynomial in j and log t, while γ > b. The interval for γ closes at p = 4/3. At d = t² the direct shell estimator also avoids logarithmic losses.

[Proof map](README.md) · [Descent with a finite second moment](convex-quantum-upper.md) · [Finite checks](../verification/README.md) · [Attribution](../references/related-work.md)
