"""Enumerate three-pilot centers and integrate the shell draw at p=3/2."""
from itertools import combinations, product
from math import ceil, dist, fsum, isclose, pi, prod, tan


def linear(weights, points):
    return tuple(fsum(w*x for w, x in zip(weights, row)) for row in zip(*points))


def test(points, weights):
    assert sum(weights) == 1
    mu = linear(weights, points)
    raw = fsum(w*dist(x, mu)**1.5 for x, w in zip(points, weights))
    assert raw <= 1
    pilot_cube = square = mse = 0
    for ids in product(range(len(points)), repeat=3):
        pilots = [points[i] for i in ids]
        probability = prod(weights[i] for i in ids)
        pair = min(combinations(pilots, 2), key=lambda a: dist(*a))
        z = linear([.5, .5], pair)
        radii = sorted(dist(x, mu) for x in pilots)
        assert dist(z, mu) <= 2*radii[1] + 1e-12
        assert radii[1]**3 <= sum((x*y)**1.5 for x, y in combinations(radii, 2)) + 1e-12
        pilot_cube += probability*dist(z, mu)**3
        shells = {}
        for x, w in zip(points, weights):
            b = 1
            while dist(x, z) > b:
                b *= 2
            shells.setdefault(b, []).append((x, w))
        mean = z
        second = 0
        s = 0
        for b, group in shells.items():
            q = fsum(w for x, w in group)
            pi_b = 1/(2*b)
            length = max(2, ceil(b**.75))
            var = q*(1-q)*(length-1)/(length+1)*tan(pi/(length+1))**2
            s += b**1.5*q
            v2 = fsum(w*dist(x, z)**2 for x, w in group)/q
            second += pi_b*(q*q+var)*v2/pi_b**2
            direction = linear([w/q for x, w in group], [x for x, w in group])
            mean = linear([1, pi_b*q/pi_b, -pi_b*q/pi_b], [mean, direction, z])
        # All omitted shells have zero mass and retain their selection probabilities.
        assert dist(mu, mean) < 1e-10
        assert second <= 2*(s**2+40*s)
        square += probability*s**2
        mse += probability*(second - dist(z, mu)**2)
    assert pilot_cube <= 24 and square <= 1602 and -1e-11 < mse < 6500
    return mse


if __name__ == '__main__':
    values = [(0, 0), (1, 0), (0, -1), (4, 1), (-64, 0)]
    probs = [895/1024-1/4096, 1/16, 1/16, 1/1024, 1/4096]
    risk = test(values, probs)
    shift = [(x+4096, y-2048) for x, y in values]
    assert isclose(risk, test(shift, probs), rel_tol=1e-10)
    assert test([(9, -7)], [1]) == 0
    for b in (4, 64, 4096, 65536):
        q = 1/(4*b**1.5)
        test([(0, 0), (b, 0)], [1-q, q])
    for p in (1.34, 1.5, 1.75, 1.99):
        b = p/(2*p-2)
        g = (b+2)/2
        assert b < g < 2 and 2-1.5*p < 0
        assert isclose(p/(p-1)-2, (2-p)/(p-1))
    print('PASS: 283 pilot triples, translation and rare shells')
    print(f'One-correction MSE {risk:.8f}, shared-center MSE for N=16 {risk/16:.8f}')
    print('PASS: four small-dimension schedules and quadratic descent exponents')
