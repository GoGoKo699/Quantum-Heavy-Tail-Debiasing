#!/usr/bin/env python3
"""Deterministic algebra checks and finite toy examples; no quantum simulation."""
from fractions import Fraction as Q
from itertools import product
from collections import defaultdict
from math import dist, log, isclose, sqrt

P_VALUES = (
    Q(101, 100), Q(11, 10), Q(6, 5), Q(5, 4), Q(4, 3),
    Q(7, 5), Q(3, 2), Q(5, 3), Q(7, 4), Q(19, 10),
    Q(199, 100), Q(2),
)


def params(p):
    return p / (2 * (p - 1)), (3 * p - 4) / (4 * (p - 1))


def log2_F(p, x, y):
    """Exact in log coordinates x=log2(s)>0 and y=log2(d)>=0."""
    a, c = params(p)
    if p <= Q(4, 3):
        return a * x
    return min(c * y + a * x, 2 * x)


def dyadic_between_cost_and_moment(kappa, upper_exp):
    """Construct dyadic r strictly in (2^-upper_exp, 2^-kappa).

    Comparisons x<2^-a/b are made exactly by raising both sides to b.
    The output r permits an exact Bernoulli(r) draw using finitely many
    fair bits per trial; the geometric level itself is unbounded.
    """
    def below_power(x, exponent):
        return x ** exponent.denominator < Q(1, 2 ** exponent.numerator)

    for bits in range(1, 128):
        den = 2 ** bits
        lo, hi = 0, den
        while hi - lo > 1:
            mid = (lo + hi) // 2
            if below_power(Q(mid, den), kappa):
                lo = mid
            else:
                hi = mid
        candidate = Q(lo, den)
        if candidate ** upper_exp.denominator > Q(1, 2 ** upper_exp.numerator):
            assert 0 < candidate < 1
            assert below_power(candidate, kappa)
            return candidate
    raise AssertionError("dyadic search cap insufficient for this chosen test")


def verify_exponents_and_schedules():
    growth_count = 0
    p2_count = 0
    exact_rates = []
    for p in P_VALUES:
        a, c = params(p)
        assert 2 * c + a == 2
        kappa = max(Q(2), a)
        if p < 2:
            beta = (kappa + p / (p - 1)) / 2
            assert kappa < beta < p / (p - 1)
            # Cost and p-th moment sums have strictly decaying geometric terms.
            assert kappa - beta < 0
            assert beta * (p - 1) - p < 0
            exact_rates.append(dyadic_between_cost_and_moment(kappa, p / (p - 1)))
        else:
            # The coarse kappa=2 has no admissible beta at p=2.
            assert kappa == p / (p - 1) == 2
            beta_low_dim = Q(3, 2)
            assert 1 < beta_low_dim < 2
            assert 1 - beta_low_dim < 0
            assert beta_low_dim - 2 < 0
            exact_rates.append(dyadic_between_cost_and_moment(Q(1), Q(2)))

        # Dimension/scale growth, including d=s^2, either side, and branch
        # transitions as s increases. Fraction coordinates avoid roundoff.
        for x in map(Q, (1, 3, 8, 16, 50)):
            ys = {Q(j) for j in (0, 1, 3, 7, 16, 32, 100, 101)}
            ys.update((max(Q(0), 2 * x - Q(1, 4)), 2 * x,
                       2 * x + Q(1, 4)))
            for y in sorted(ys):
                v = log2_F(p, x, y)
                for j in (Q(0), Q(1, 4), Q(1), Q(2), Q(5), Q(20), Q(100)):
                    v_new = log2_F(p, x + j, y)
                    assert 0 <= v_new - v <= kappa * j
                    growth_count += 1
                    if p == 2:
                        if y <= 2 * x:
                            assert v_new - v == j
                            assert v == y / 2 + x
                        else:
                            assert v == 2 * x
                        p2_count += 1

        assert log2_F(p, Q(4), Q(8)) == (a * 4 if p <= Q(4, 3) else 8)
        if p == Q(4, 3):
            assert a == 2 and c == 0
        if p == 2:
            assert a == 1 and c == Q(1, 2)

        # Fixed-constant convex optimizer exponent, with eta proportional to
        # tolerance^(2-p)/p and O(tolerance^-2) iterations.
        e_quant = 2 + (2 - p) * kappa / p
        e_class = p / (p - 1)
        if p <= Q(4, 3):
            assert e_quant == (3 * p - 2) / (2 * (p - 1))
            assert e_class - e_quant == (2 - p) / (2 * (p - 1))
        else:
            assert e_quant == 4 / p
            assert e_class - e_quant == (2 - p) ** 2 / (p * (p - 1))
        assert (e_quant < e_class) == (p < 2)

    # For p=2 in the high-dimensional branch: iid mean of N=ceil(s^2)
    # gives centered second moment at most sigma^2/N.
    from math import ceil
    for s in (Q(101, 100), Q(3, 2), Q(8), Q(127, 3)):
        N = ceil(s * s)
        assert Q(1, N) <= 1 / (s * s)
        assert N <= s * s + 1

    print(f"PASS: exact rate identities and summability signs for {len(P_VALUES)} p values")
    assert len(exact_rates) == len(P_VALUES)
    print(f"PASS: exact dyadic geometric ratios for all {len(exact_rates)} feasible schedules")
    print(f"PASS: {growth_count} exact log-coordinate growth cases ({p2_count} p=2 cases)")
    print("PASS: convex exponent identities and strict improvement precisely for p<2")


def sqdist(v, w):
    return sum((a - b) ** 2 for a, b in zip(v, w))


def median_center_law(values, probs):
    """Exact enumeration of all ordered five-sample tuples, including ties."""
    d = len(values[0])
    mu = tuple(sum(prob * v[r] for prob, v in zip(probs, values))
               for r in range(d))
    dsq = [sqdist(v, mu) for v in values]
    r2s = sorted(set(dsq + [x / 9 for x in dsq] +
                     [x / 2 for x in dsq] + [2 * x for x in dsq]))
    out = defaultdict(Q)
    tuples = 0
    implications = 0
    for ids in product(range(len(values)), repeat=5):
        # Third nearest includes the sample itself. All tie-breaking fixed.
        def med_score(i):
            return sorted(sqdist(values[i], values[j]) for j in ids)[2]

        center = min(ids, key=lambda i: (med_score(i), i))
        weight = Q(1)
        for i in ids:
            weight *= probs[i]
        out[center] += weight
        tuples += 1
        for r2 in r2s:
            if sum(dsq[i] <= r2 for i in ids) >= 3:
                assert dsq[center] <= 9 * r2
                implications += 1
    assert sum(out.values()) == 1
    return mu, dsq, r2s, dict(out), tuples, implications


def euclidean_projection(x, z, R):
    gap = dist(x, z)
    if gap <= R:
        return tuple(x)
    return tuple(zi + R / gap * (xi - zi) for xi, zi in zip(x, z))


def le_float(a, b):
    return a <= b + 1e-10 * max(1, abs(a), abs(b))


def verify_center_projection():
    # Include a rare, distant outlier distribution. Exact probabilities ensure
    # reference-center tail events are not deleted by a simulation cutoff.
    rare = Q(1, 2 ** 45)
    cases = (
        (((-4,), (-1,), (2,), (9,)),
         (Q(1, 8), Q(1, 2), Q(1, 4), Q(1, 8))),
        (((-1, 0), (1, 0), (0, 1), (2 ** 20, -(2 ** 20))),
         ((1 - rare) / 3, (1 - rare) / 3, (1 - rare) / 3, rare)),
        (((-1, -1), (-1, 1), (1, -1), (1, 1)),
         (Q(1, 4),) * 4),
    )
    count, implications, tail_checks, projection_checks, outside = 0, 0, 0, 0, 0
    for values, probs in cases:
        mu, dsq, r2s, centers, tuples, n_imp = median_center_law(values, probs)
        count += tuples
        implications += n_imp
        mu_f = tuple(map(float, mu))
        for p_exact in P_VALUES:
            p = float(p_exact)
            sigma_p = sum(float(prob) * float(r2) ** (p / 2)
                          for prob, r2 in zip(probs, dsq))
            sigma = sigma_p ** (1 / p)
            assert sigma > 0
            # Majority -> Markov+union bound: must have >=3 bad original points.
            for r2 in r2s:
                if not r2:
                    continue
                prob_z_bad = sum(weight for i, weight in centers.items()
                                 if dsq[i] > 9 * r2)
                prob_x_bad = sum(prob for prob, x2 in zip(probs, dsq) if x2 > r2)
                assert prob_z_bad <= 10 * prob_x_bad ** 3  # exact rational
                bound = min(1.0, 10 * (sigma / sqrt(float(r2))) ** (3 * p))
                assert le_float(float(prob_z_bad), bound)
                tail_checks += 1

            # Integration of the majority tail gives E||Z-mu||^(2p)
            # <= C_z sigma^(2p), with a deliberately loose explicit C_z.
            C_z = 21 * 3 ** (2 * p)
            z_2p = sum(float(weight) * float(dsq[i]) ** p
                       for i, weight in centers.items())
            assert le_float(z_2p, C_z * sigma ** (2 * p))
            for scale in (2, 10):
                t = sigma / scale
                R = 2 * (4 * C_z) ** (1 / p) * sigma ** 2 / t
                delta = (t / (2 * R)) ** p / 4
                assert 0 < delta < 1
                # Synthetic accuracy/failure distribution, NOT an actual
                # quantum algorithm. Good result error t/4; bad may be huge.
                good = tuple(a + (t / 4 if j == 0 else 0)
                             for j, a in enumerate(mu_f))
                bad = tuple(a + (10 ** 5 * R if j == 0 else 0)
                            for j, a in enumerate(mu_f))
                E = 0.0
                tail = 0.0
                for i, weight in centers.items():
                    z = tuple(map(float, values[i]))
                    zerr = dist(z, mu_f)
                    inside = zerr <= R
                    if not inside:
                        outside += 1
                        tail += float(weight) * zerr ** p
                    for x, pr in ((good, 1 - delta), (bad, delta)):
                        y = euclidean_projection(x, z, R)
                        error = dist(y, mu_f)
                        if inside:
                            assert le_float(error, dist(x, mu_f))
                            assert le_float(error, 2 * R)
                        else:
                            assert le_float(error, 2 * zerr)
                        E += float(weight) * pr * error ** p
                        projection_checks += 1
                bound = (t / 4) ** p + (2 * R) ** p * delta + 2 ** p * tail
                assert le_float(E, bound)
                assert le_float(2 ** p * tail, 2 ** p * z_2p / R ** p)
                assert le_float(bound, t ** p)
    assert outside > 0
    print(f"PASS: {count} ordered five-sample tuples; {implications} majority-radius implications (exact)")
    print(f"PASS: {tail_checks} finite tail checks (union bound exact; real powers floating)")
    print(f"PASS: {projection_checks} projection outcomes, including {outside} outside-ball center cases")


def verify_toy_debiasing():
    # p=2, low dimension: independent H_j=mu+2^-j B_j,
    # B_j~Bernoulli(1/2); kappa=1; w_j=2*3^-j.
    mu = Q(5, 7)
    full_corr_mean = Q(-1, 2)
    full_corr_second = Q(9, 4)
    truncation = 12
    first = Q(0)
    second = Q(0)
    mean_abs = Q(0)
    toy_cost = Q(1)
    for j in range(1, truncation + 1):
        w = Q(2, 3 ** j)
        vals = [Q(B - 2 * B_prev, 2 ** j)
                for B, B_prev in product((0, 1), repeat=2)]
        first += sum(vals) / 4
        second += sum(v * v for v in vals) / (4 * w)
        mean_abs += sum(abs(v) for v in vals) / 4
        toy_cost += w * (2 ** j + 2 ** (j - 1))
    assert first == full_corr_mean * (1 - Q(1, 2 ** truncation))
    assert second == full_corr_second * (1 - Q(3, 4) ** truncation)
    assert mean_abs == 1 - Q(1, 2 ** truncation)
    assert toy_cost == 7 - 6 * Q(2, 3) ** truncation

    # Set correction to zero for J>truncation; residual exact bias remains.
    trunc_mean = mu + Q(1, 2) + first
    trunc_moment = Q(1, 2) + first + second  # baseline independent
    assert trunc_mean - mu == Q(1, 2 ** (truncation + 1))
    assert trunc_moment == Q(1, 2 ** (truncation + 1)) + full_corr_second * (1 - Q(3, 4) ** truncation)
    assert mu + Q(1, 2) + full_corr_mean == mu
    assert Q(1, 2) + full_corr_mean + full_corr_second == Q(9, 4)

    # p=3/2 toy gives an exact fractional-power correction moment. Here
    # the level ratio is four rather than two; both r and (1-r) are rational
    # squares so taking the square root of w_j is exact. H_j=mu+4^-j/3.
    r_sqrt, one_minus_r_sqrt = Q(20, 101), Q(99, 101)
    r = r_sqrt ** 2
    assert r + one_minus_r_sqrt ** 2 == 1
    assert Q(1, 64) < r < Q(1, 16)
    moment_ratio = Q(1, 8) / r_sqrt
    expected_cost_ratio = 16 * r
    assert moment_ratio < 1 and expected_cost_ratio < 1
    full_p_moment = Q(1, 8) / one_minus_r_sqrt / (1 - moment_ratio)
    finite_p_moment = sum(Q(1, 8 ** j) /
                          (one_minus_r_sqrt * r_sqrt ** (j - 1))
                          for j in range(1, truncation + 1))
    finite_mean = -sum(Q(1, 4 ** j) for j in range(1, truncation + 1))
    assert finite_mean == -Q(1, 3) * (1 - Q(1, 4 ** truncation))
    assert finite_p_moment == full_p_moment * (1 - moment_ratio ** truncation)
    assert full_p_moment - finite_p_moment == full_p_moment * moment_ratio ** truncation

    print("PASS: p=2 exact toy E[output]=mu, second central moment=9/4, expected toy cost=7")
    print(f"PASS: p=2 cutoff {truncation} still has bias {trunc_mean - mu}; tail second moment={full_corr_second * Q(3, 4) ** truncation}")
    print(f"PASS: p=3/2 exact geometric correction moment={full_p_moment}, omitted tail ratio=({moment_ratio})^{truncation}")


def verify_classical_convex_lower():
    # f_s(x)=s*theta*x_1 on radius-D/2 domain. All-zero gradient
    # transcripts have the same distribution for both signs.
    # Rare gradients: 0 with prob 1-q, s*theta/q with prob q.
    checks = 0
    for p_exact in P_VALUES:
        p = float(p_exact)
        for q_exact in (Q(1, 2), Q(1, 8), Q(1, 64), Q(1, 1024)):
            q = float(q_exact)
            # sigma=1, and theta^p=q^(p-1)/2 exactly algebraically.
            theta = (q ** (p - 1) / 2) ** (1 / p)
            central_moment = theta ** p * ((1 - q) + q ** (1 - p) * (1 - q) ** p)
            assert le_float(central_moment, 1.0)
            assert isclose(log(q), (log(2) + p * log(theta)) / (p - 1),
                           rel_tol=1e-10, abs_tol=1e-10)
            checks += 1

    # Exact stopping algebra for policies with a finite cap on the all-zero
    # path (including mixtures of caps). The expected cost needed to see a
    # first rare response is the hit probability divided by q. Any further
    # queries only increase cost; the analytical argument uses monotone
    # convergence for arbitrary stopping rules, not a finite cap assumption.
    stopping_checks = 0
    for q in (Q(1, 2), Q(1, 8), Q(1, 64)):
        for N in (0, 1, 4, 13, 25, 100):
            hit = 1 - (1 - q) ** N
            calls = sum((1 - q) ** j for j in range(N))
            assert q * calls == hit
            stopping_checks += 1
    D, target = Q(3), Q(1, 100)
    theta = 8 * target / D
    # Average affine suboptimality over signs on any common zero transcript
    # is theta*D/2=4*target regardless of its output in the domain.
    for x in (-D / 2, -D / 4, Q(0), D / 4, D / 2):
        plus = theta * (x + D / 2)
        minus = theta * (D / 2 - x)
        assert (plus + minus) / 2 == 4 * target
    assert 1 - target / (theta * D / 2) == Q(3, 4)
    print(f"PASS: {checks} rare-gradient p-moment/scaling checks; {stopping_checks} exact capped-stopping identities")
    print("PASS: classical affine lower-bound algebra (necessary hit probability >=3/4)")


if __name__ == "__main__":
    verify_exponents_and_schedules()
    verify_center_projection()
    verify_toy_debiasing()
    verify_classical_convex_lower()
    print("ALL CHECKS PASSED (algebra and finite toy tests only).")
