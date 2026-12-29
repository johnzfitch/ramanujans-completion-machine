"""Numerical checks for Remark 20.4 of "Ramanujan's Completion Machine".

Needs only the Python standard library:  python3 remark20_4_checks.py

The character is chi(n) = (n/3), odd and primitive of conductor f = 3, so the
group is Gamma_0(36).  Everything is computed from the definitions:

    P(tau)     = sum_{n>=1} chi(n) q^{n^2}
    Theta(tau) = sum_{n in Z} n chi(n) q^{n^2}
    theta(tau) = sum_{n in Z} q^{n^2}
    J(g, tau)  = chi(d) theta(g tau) / theta(tau)
    (P|g)(tau) = P(g tau) / J(g, tau)
    I_g(tau)   = integral of Theta(z) [z - tau]^{-1/2} dz over the vertical ray
                 from the cusp -d/c, with -pi/2 < arg(z - tau) < 3 pi/2
    C          = i^{-1/2} / sqrt(2)

No transformation law is used.  The script checks
  (1) Lemma 11.2 on both sides of the ray, in the form used in the remark:
      C I_g = P + sgn(c) P|g on the left, C I_g = P - sgn(c) P|g on the right;
  (2) the formula of the remark on the ray,
      (P|g)(-d/c + i eta) = sgn(c) (i/sqrt 2) int_0^eta Theta(-d/c+it) (eta-t)^{-1/2} dt;
  (3) that I_g(tau - n) tends to zero like n^{-1/2};
  (4) that P, P|g_1, ..., P|g_4 with five different cusps have a value matrix
      of non-zero determinant (this illustrates the linear independence; the
      proof is in the remark and in lean/CompletionMachine/RepresentationLift.lean).
Each part stops with an AssertionError if a difference is too large.
"""
import cmath
from math import pi, sqrt, exp

CHI = (0, 1, -1)                      # chi modulo 3
C = cmath.exp(-1j * pi / 4) / sqrt(2)


def terms(y):                         # n with exp(-2 pi n^2 y) > 1e-18
    return int(sqrt(41.5 / (2 * pi * y))) + 2


def P(tau):
    return sum(CHI[n % 3] * cmath.exp(2j * pi * n * n * tau)
               for n in range(1, terms(tau.imag)))


def Theta(tau):
    return 2 * sum(n * CHI[n % 3] * cmath.exp(2j * pi * n * n * tau)
                   for n in range(1, terms(tau.imag)))


def theta(tau):
    return 1 + 2 * sum(cmath.exp(2j * pi * n * n * tau)
                       for n in range(1, terms(tau.imag)))


def act(g, tau):
    a, b, c, d = g
    return (a * tau + b) / (c * tau + d)


def slash(g, tau):                    # (P|g)(tau)
    d = g[3]
    w = act(g, tau)
    return P(w) * theta(tau) / (CHI[d % 3] * theta(w))


# Gauss-Legendre nodes on [-1, 1], 12 points
GL = [(-0.9815606342467192, 0.0471753363865118), (-0.9041172563704749, 0.1069393259953184),
      (-0.7699026741943047, 0.1600783285433462), (-0.5873179542866175, 0.2031674267230659),
      (-0.3678314989981802, 0.2334925365383548), (-0.1252334085114689, 0.2491470458134028)]
GL = GL + [(-x, w) for x, w in GL]


def quad(fun, a, b, panels):
    h = (b - a) / panels
    total = 0
    for k in range(panels):
        m = a + (k + 0.5) * h
        total += sum(w * fun(m + 0.5 * h * x) for x, w in GL)
    return total * 0.5 * h


def root(w):                          # [w]^{-1/2}, -pi/2 < arg w < 3 pi/2
    arg = cmath.phase(w)
    if arg < -pi / 2:
        arg += 2 * pi
    return abs(w) ** -0.5 * cmath.exp(-0.5j * arg)


def tmin(g):                          # below this height Theta is < 1e-19 on the ray
    return 2 * pi / (45 * g[2] ** 2)


def I(g, tau):
    r = -g[3] / g[2]
    f = lambda t: Theta(complex(r, t)) * root(complex(r, t) - tau) * 1j
    y, t0 = tau.imag, tmin(g)
    cuts = [t0 * (y / (2 * t0)) ** (k / 8) for k in range(9)]     # graded near the cusp
    cuts += [y - 0.01, y, y + 0.01, 2 * y, 2 * y + 1.5, 2 * y + 6.5]
    return sum(quad(f, cuts[k], cuts[k + 1], 40) for k in range(len(cuts) - 1))


def abel(g, eta):                     # int_0^eta Theta(r+it)(eta-t)^{-1/2} dt, t = eta - u^2
    r = -g[3] / g[2]
    f = lambda u: 2 * Theta(complex(r, eta - u * u))
    t0 = tmin(g)
    cuts = [0.0, sqrt(eta / 2)] + [sqrt(eta - t0 * (eta / (2 * t0)) ** (k / 8))
                                  for k in range(7, -1, -1)]
    return sum(quad(f, cuts[k], cuts[k + 1], 40) for k in range(len(cuts) - 1))


def sgn(x):
    return 1 if x > 0 else -1


G = [(1, 0, 36, 1), (1, 0, -36, 1), (5, 4, 36, 29), (7, 6, 36, 31),
     (-1, 0, -36, -1), (1, 0, 72, 1), (-5, -4, -36, -29)]
for a, b, c, d in G:
    assert a * d - b * c == 1 and c % 36 == 0

print("(1) Lemma 11.2 on the two sides of the ray")
worst = 0
for g in G:
    r, s = -g[3] / g[2], sgn(g[2])
    for side in (-1, 1):
        for dx, y in ((0.02, 0.06), (0.05, 0.11)):
            tau = complex(r + side * dx, y)
            lhs = C * I(g, tau)
            rhs = P(tau) - side * s * slash(g, tau)   # side = -1 is the left
            worst = max(worst, abs(lhs - rhs))
    print(f"   g = {g}: cusp {r:+.6f}, largest difference so far {worst:.2e}")
assert worst < 1e-9

print("(2) the formula for P|g on the ray above the cusp")
worst = 0
for g in G:
    r, s = -g[3] / g[2], sgn(g[2])
    for eta in (0.03, 0.07, 0.2):
        lhs = slash(g, complex(r, eta))
        rhs = s * 1j / sqrt(2) * abel(g, eta)
        worst = max(worst, abs(lhs - rhs))
        if g == G[0]:
            print(f"   g = {g}, eta = {eta}: P|g = {lhs:.10f}, formula = {rhs:.10f}")
print(f"   largest difference over {len(G)} matrices and 3 heights: {worst:.2e}")
assert worst < 1e-9

print("(3) I_g(tau - n) for g = (1, 0, 36, 1), tau = -0.3 + 0.1i")
g, tau = G[0], complex(-0.3, 0.1)
for n in (1, 4, 16, 64, 256):
    v = abs(I(g, tau - n))
    print(f"   n = {n:4d}: |I| = {v:.6e}, |I| sqrt(n) = {v * sqrt(n):.6f}")
assert abs(I(g, tau - 256)) < 0.02

print("(4) values of P, P|g_1, ..., P|g_4 at five points (five different cusps)")
fam = [G[0], G[1], G[2], G[3]]
pts = [complex(-0.31, 0.09), complex(0.12, 0.07), complex(-0.02, 0.05),
       complex(0.4, 0.11), complex(-0.8, 0.06)]
M = [[P(t)] + [slash(g, t) for g in fam] for t in pts]


def det(m):
    m = [row[:] for row in m]
    n, out = len(m), 1
    for i in range(n):
        p = max(range(i, n), key=lambda k: abs(m[k][i]))
        if p != i:
            m[i], m[p] = m[p], m[i]
            out = -out
        out *= m[i][i]
        for k in range(i + 1, n):
            q = m[k][i] / m[i][i]
            for j in range(i, n):
                m[k][j] -= q * m[i][j]
    return out


dt = det(M)
print(f"   determinant = {dt:.6e}, modulus {abs(dt):.3e}")
assert abs(dt) > 1e-6
print("all checks passed")
