"""Check the elliptic-curve constants and special values stated in site/index.html.

1. G_k(Lambda_z) = sum over nonzero m z + n of (m z + n)^(-k) equals 2 zeta(k) E_k(z) for k = 4, 6,
   so g2 = 60 G_4 = (4 pi^4/3) E_4 and g3 = 140 G_6 = (8 pi^6/27) E_6 (§4.3).
   The lattice sum is computed without q-series: for each m the sum over n is a pair of
   Hurwitz zeta values, and the sum over m converges geometrically.
2. j = 1728 g2^3/(g2^3 - 27 g3^2) = E_4^3/Delta, and j = 256(l^2-l+1)^3/(l^2(1-l)^2) with
   l = theta_10^4/theta_00^4 (j card); that rational function is invariant under the six
   substitutions permuting 0, 1, l, infinity.
3. The special values of the q-expansion card: sum sigma_5(n) e^{-2 pi n} = 1/504 (E_6(i) = 0),
   sum sigma_3(n) (-e^{-pi sqrt 3})^n = -1/240 (E_4(rho) = 0),
   sum sigma_1(n) e^{-2 pi n} = 1/24 - 1/(8 pi) (E_2 law at i), to 30 digits.
"""
from mpmath import mp, mpf, mpc, zeta, pi, exp, sqrt, jtheta, nstr
import sympy as sp
mp.dps = 40

def sigma(n, k): return sum(d**k for d in range(1, n+1) if n % d == 0)
NQ = 120
def E(k, q):
    c = {2: -24, 4: 240, 6: -504}[k]
    return 1 + c*sum(sigma(n, k-1)*q**n for n in range(1, NQ))
def Delta(q):
    p = q
    for n in range(1, NQ): p *= (1 - q**n)**24
    return p

def G_lattice(k, z, M=60):
    # m = 0: 2 zeta(k). m != 0: the terms for -m equal those for m (k even), and
    # sum_n (m z + n)^-k = zeta(k, m z) + zeta(k, 1 - m z)   (n >= 0 and n <= -1).
    s = 2*zeta(k)
    for m in range(1, M):
        s += 2*(zeta(k, m*z) + zeta(k, 1 - m*z))
    return s

print("1. lattice sums vs Eisenstein series")
for z in [mpc("0.3", "1.1"), mpc("-0.45", "0.9"), mpc(0, 1)]:
    q = exp(2j*pi*z)
    for k, coef, name in [(4, 60, "g2"), (6, 140, "g3")]:
        G = G_lattice(k, z)
        lhs = coef*G
        rhs = (4*pi**4/3 if k == 4 else 8*pi**6/27)*E(k, q)
        print(f"   z={nstr(z, 3)}  |G_{k} - 2 zeta({k}) E_{k}| = {nstr(abs(G - 2*zeta(k)*E(k, q)), 3)}"
              f"   |{name} - formula| = {nstr(abs(lhs - rhs), 3)}   ({name} = {nstr(lhs, 12)})")

print("2. j from g2, g3; from E4^3/Delta; from lambda")
for z in [mpc("0.3", "1.1"), mpc("-0.45", "0.9")]:
    q = exp(2j*pi*z)
    g2, g3 = 60*G_lattice(4, z), 140*G_lattice(6, z)
    j1 = 1728*g2**3/(g2**3 - 27*g3**2)
    j2 = E(4, q)**3/Delta(q)
    nome = exp(1j*pi*z)                        # theta_ab(z) = jtheta(., 0, e^{pi i z})
    lam = (jtheta(2, 0, nome)/jtheta(3, 0, nome))**4
    j3 = 256*(lam**2 - lam + 1)**3/(lam**2*(1 - lam)**2)
    print(f"   z={nstr(z, 3)}  j = {nstr(j2, 25)}")
    print(f"      |j(g2,g3) - j| = {nstr(abs(j1 - j2), 3)}   |j(lambda) - j| = {nstr(abs(j3 - j2), 3)}")
l = sp.symbols('l')
J = 256*(l**2 - l + 1)**3/(l**2*(1 - l)**2)
subs = [l, 1 - l, 1/l, 1/(1 - l), l/(l - 1), (l - 1)/l]
print("   invariance under the six substitutions:",
      all(sp.simplify(J.subs(l, s) - J) == 0 for s in subs))

print("3. special values (30 digits)")
q = exp(-2*pi)
v1 = sum(sigma(n, 5)*q**n for n in range(1, NQ)); print("   sum s5(n) e^{-2pi n} - 1/504     =", nstr(v1 - mpf(1)/504, 3))
qr = -exp(-pi*sqrt(3))
v2 = sum(sigma(n, 3)*qr**n for n in range(1, NQ)); print("   sum s3(n)(-e^{-pi sqrt3})^n + 1/240 =", nstr(v2 + mpf(1)/240, 3))
v3 = sum(sigma(n, 1)*q**n for n in range(1, NQ)); print("   sum s1(n) e^{-2pi n} - (1/24 - 1/(8pi)) =", nstr(v3 - (mpf(1)/24 - 1/(8*pi)), 3))
print("   all three below 1e-30:", max(abs(v1 - mpf(1)/504), abs(v2 + mpf(1)/240), abs(v3 - (mpf(1)/24 - 1/(8*pi)))) < mpf(10)**-30)
