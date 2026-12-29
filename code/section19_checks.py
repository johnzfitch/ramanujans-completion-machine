"""Numbers quoted in Section 19 of "Ramanujan's Completion Machine".

Needs only the Python standard library:  python3 section19_checks.py
Each part prints what the section says and stops with an AssertionError
if the computed value is different.
"""
from fractions import Fraction
from math import acosh, exp, factorial, isqrt, log, pi, sqrt


# 19.2  McShane's identity on the most symmetric once-punctured torus.
# A simple closed geodesic corresponds to a region of the Markov tree; the
# region with Markov number m has trace 3m and length 2 arccosh(3m/2).
def markov_regions(limit):
    regions = [1, 1, 1]

    def grow(a, b, c):              # c is the new region between a and b
        if c <= limit:
            regions.append(c)
            grow(a, c, 3 * a * c - b)
            grow(c, b, 3 * c * b - a)

    for _ in range(3):
        grow(1, 1, 2)
    return regions


def term(m):                        # 1/(1+e^length)
    return 1 / (1 + exp(2 * acosh(1.5 * m)))


print("19.2  sum of 1/(1+exp(length)) over the simple closed geodesics")
quoted = {1: (3, 0.38197), 2: (6, 0.46775), 5: (12, 0.49454)}
for limit in (1, 2, 5, 13, 10**3, 10**6, 10**12):
    regions = markov_regions(limit)
    total = sum(map(term, regions))
    print(f"   Markov numbers up to {limit:<14d} {len(regions):4d} geodesics, sum {total:.12f}")
    if limit in quoted:
        assert (len(regions), round(total, 5)) == quoted[limit]
assert abs(total - 0.5) < 1e-12
for m in (1, 2, 5, 13):             # the closed form of the term
    assert abs(term(m) - (1 - sqrt(1 - 4 / (9 * m * m))) / 2) < 1e-14


# 19.3  The multiplicity of r alpha_1 + s alpha_2 in H(a) by the formula of
# Kang and Melville, which is (3.3) in the paper of Kang, Lee and Lee.
def moebius(n):
    result, p = 1, 2
    while n > 1:
        if n % p == 0:
            n //= p
            if n % p == 0:
                return 0
            result = -result
        p += 1
    return result


def multiplicity(a, r, s):
    A = [0, 1]
    while A[-1] <= max(r, s):
        A.append(a * A[-1] - A[-2] + 1)

    def signed_sum(r, s):
        parts = []                  # (contribution to r, to s, sign)
        for i in range(len(A) - 1):
            parts.append((A[i + 1], A[i], (-1) ** i))
            parts.append((A[i], A[i + 1], (-1) ** i))
        total = Fraction(0)

        def rec(k, r, s, count, weight):
            nonlocal total
            if k == len(parts):
                if r == s == 0 and count:
                    total += weight * factorial(count - 1)
                return
            x, y, sign = parts[k]
            c = 0
            while c * x <= r and c * y <= s:
                rec(k + 1, r - c * x, s - c * y, count + c,
                    weight * Fraction(sign ** c, factorial(c)))
                c += 1
        rec(0, r, s, 0, Fraction(1))
        return total

    return sum(Fraction(moebius(d), d) * signed_sum(r // d, s // d)
               for d in range(1, min(r, s) + 1) if r % d == 0 and s % d == 0)


print("19.3  multiplicities in H(3)")
for k in (1, 2, 3, 4, 5):
    print(f"   {k} alpha_1 + {k} alpha_2: {multiplicity(3, k, k)}")
assert multiplicity(3, 4, 4) == 6 and multiplicity(3, 1, 1) == 1


# 19.8  Smallest solutions of a^2 - 4 = p s^2.
print("19.8  smallest positive solution (a, s) of a^2 - 4 = p s^2")
for p, expected in ((5, (3, 1)), (13, (11, 3)), (17, (66, 16))):
    s = 1
    while isqrt(p * s * s + 4) ** 2 != p * s * s + 4:
        s += 1
    found = (isqrt(p * s * s + 4), s)
    print(f"   p = {p}: {found}")
    assert found == expected

# The exponents of Phi_1 for p = 5 are the coefficients of the quotient of the
# Eisenstein series E = 1 + 6 sum (sigma(n) - 5 sigma(n/5)) q^n and
# H = sum_n (sum_{d|n} d chi_5(n/d)) q^n.  The root alpha_1 + alpha_2 has the
# exponent a(1).
N = 8
sigma = lambda n: sum(d for d in range(1, n + 1) if n % d == 0)
chi = lambda n: (0, 1, -1, -1, 1)[n % 5]
E = [1] + [6 * (sigma(n) - (5 * sigma(n // 5) if n % 5 == 0 else 0)) for n in range(1, N)]
H = [sum(d * chi(n // d) for d in range(1, n + 1) if n % d == 0) for n in range(1, N + 1)]
f = []                              # f = q^{-1} (f[0] + f[1] q + ...)
for n in range(N):
    f.append(E[n] - sum(f[k] * H[n - k] for k in range(n)))
print("   p = 5: q f_1 =", f, "so a(1) =", f[2])
assert f[:3] == [1, 5, 11] and f[5] == -54

# The denominator function of H(a), multiplied by the exponential of the Weyl
# vector, is the alternating sum over the Weyl group.  In light-cone
# coordinates that are scaled so that the Weyl vector is (1, 1), its orbit is
# (u^j, u^-j) with the sign (-1)^j, where u = (a + sqrt(a^2-4))/2.  First the
# orbit, by multiplying reflections in the basis alpha_1, alpha_2:
for a in (3, 11, 66):
    u = (a + sqrt(a * a - 4)) / 2
    x = y = Fraction(-1, a - 2)     # the Weyl vector: <x, alpha_i> = 1
    norm = x * x - a * x * y + y * y
    size = lambda x, y: max(abs(x - u * y), abs(u * x - y))
    start = size(x, y)
    for k in range(1, 7):           # apply r_1, r_2, r_1, ... from the left
        if k % 2:
            x = -x + a * y
        else:
            y = -y + a * x
        assert x * x - a * x * y + y * y == norm    # the product of the coordinates
        assert abs(size(x, y) / start / u ** k - 1) < 1e-9


def D(u, t):                        # the sum at z_1 = z_2 = it
    top = int(log(100 / t) / log(u)) + 2
    return sum((-1) ** j * exp(-2 * pi * t * (u ** j + u ** -j))
               for j in range(-top, top + 1))


print("   the alternating sum over the Weyl group at z_1 = z_2 = it, t = u^-k/3")
for a in (3, 11, 66):
    u = (a + sqrt(a * a - 4)) / 2
    values = [D(u, u ** -k / 3) for k in range(8, 14)]
    print(f"   a = {a:2d}: " + " ".join(f"{v:+.4f}" for v in values))
    for v, w in zip(values, values[1:]):
        assert abs(v + w) < 0.02 * abs(v) and abs(v) > 0.02


# 19.9  Discriminant groups.
def invariant_factors(M):
    """Invariant factors from the gcds of the minors."""
    from math import gcd
    from itertools import combinations

    def det(R):
        if len(R) == 1:
            return R[0][0]
        return sum((-1) ** j * R[0][j] * det([row[:j] + row[j + 1:] for row in R[1:]])
                   for j in range(len(R)))
    n, d = len(M), [1]
    for k in range(1, n + 1):
        g = 0
        for rows in combinations(range(n), k):
            for cols in combinations(range(n), k):
                g = gcd(g, det([[M[i][j] for j in cols] for i in rows]))
        d.append(g)
    return [d[k + 1] // d[k] for k in range(n)]


print("19.9  invariant factors of the Gram matrices")
basis = [[1, 1, 0, 0], [0, 1, 1, 0], [0, 0, 1, 1], [0, 0, 1, -1]]   # x_0+...+x_3 even
for norm in (7, 15):
    form = (-norm, 1, 1, 1)
    odd = [[form[i] if i == j else 0 for j in range(4)] for i in range(4)]
    even = [[sum(form[i] * u[i] * v[i] for i in range(4)) for v in basis] for u in basis]
    assert all(even[i][i] % 2 == 0 for i in range(4))
    a, b = invariant_factors(odd), invariant_factors(even)
    print(f"   [-{norm}]+[1]^3: {a},  even sublattice: {b}")
    assert a == [1, 1, 1, norm] and b == [1, 1, 2, 2 * norm]
print("all values agree with the text")
