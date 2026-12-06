"""Checks of Lee (arXiv:2406.14659) Section 5 against the page's notation.
F = (E2 E4 - E6)^2, G = H2^3 (2 H2^2 + 5 H2 H4 + 5 H4^2), H_j = Theta_j^4.
Claims: k_+(1/t) = (pi/(2160 t^2)) (18/pi^2 G - F)(it)/Delta(it); F/G -> 18/pi^2 as t -> 0+;
F/G decreasing; identities (56), (57) for the Serre derivatives."""
import os, sys
from fractions import Fraction as Fr
from itertools import product
import mpmath as mp
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))   # also under python3 -I
import numerics as NU

mp.mp.dps = 40
pi = mp.pi

def forms(t):
    q = mp.exp(-2 * pi * t); nome = mp.exp(-pi * t)
    E = lambda k, c: 1 + c * mp.nsum(lambda n: n**(k - 1) * q**n / (1 - q**n), [1, mp.inf])
    E2, E4, E6 = E(2, -24), E(4, 240), E(6, -504)
    th00, th01, th10 = (mp.jtheta(j, 0, nome) for j in (3, 4, 2))
    H2, H3, H4 = th10**4, th00**4, th01**4
    D = (H2 * H3 * H4)**2 / 256
    F = (E2 * E4 - E6)**2
    G = H2**3 * (2 * H2**2 + 5 * H2 * H4 + 5 * H4**2)
    psiI = 128 * th01**4 * (2 * th00**8 + th00**4 * th10**4 + 2 * th10**8) / (th00 * th10)**8
    return dict(E2=E2, E4=E4, E6=E6, D=D, F=F, G=G, psiI=psiI, phi0=F / D)

print("Delta check  (H2H3H4)^2/256 vs q prod(1-q^n)^24 at t=1:",
      mp.nstr(forms(1)['D'] / (mp.exp(-2*pi) * mp.qp(mp.exp(-2*pi))**24) - 1, 5))

print("\n1. psi_I(it) = -t^2 psi_S(i/t) with Lee's psi_S = -G/(2 Delta):")
for t in (0.5, 1, 1.7):
    a = forms(t)['psiI']; b = forms(1 / t); psiS = -b['G'] / (2 * b['D'])
    print(f"   t={t}: rel err {mp.nstr(a / (-t**2 * psiS) - 1, 5)}")

print("\n2. k_+(s) from numerics.py vs (pi/(2160 t^2))(18/pi^2 G - F)/Delta at t=1/s:")
for s in (0.3, 0.8, 1.5, 3.0):
    _, B, _, _ = NU.A_B(s)
    kp = float(pi) / 2160 * B[0]
    f = forms(1 / s); t = 1 / mp.mpf(s)
    lee = pi / (2160 * t**2) * (18 / pi**2 * f['G'] - f['F']) / f['D']
    print(f"   s={s}: k+ = {kp:.10g}, Lee form = {mp.nstr(lee, 10)}, rel. diff {mp.nstr(abs(lee / kp - 1), 2)}")

print("\n3. sign of phi0(it) + (36/pi^2) psi_S(it)  [Lee's (4) says > 0]:")
for t in (0.3, 1, 2):
    f = forms(t); val = f['phi0'] + 36 / pi**2 * (-f['G'] / (2 * f['D']))
    print(f"   t={t}: {mp.nstr(val, 8)}")

print(f"\n4. F/G on the axis (18/pi^2 = {mp.nstr(18/pi**2, 12)}):")
prev = None
# start at t = 0.1: below that, 18/pi^2 - F/G ~ e^{-pi/t} is under the 40-digit working precision
for t in (0.1, 0.2, 0.3, 0.6, 1, 1.5, 2, 3, 5):
    f = forms(t); r = f['F'] / f['G']
    print(f"   t={t}: F/G = {mp.nstr(r, 12)}" + ("" if prev is None else f"  decreasing: {r < prev}"))
    prev = r

# 5. q-series identities in s = q^(1/2), exact rationals
N = 40
def mul(a, b): return [sum(a[i] * b[n - i] for i in range(n + 1)) for n in range(N)]
def add(*xs): return [sum(c) for c in zip(*xs)]
def sc(c, a): return [c * x for x in a]
def sig(k, n): return sum(d**k for d in range(1, n + 1) if n % d == 0)
def eis(c, k):  # in s: q^n = s^(2n)
    a = [Fr(0)] * N; a[0] = Fr(1)
    for n in range(1, N // 2 + 1):
        if 2 * n < N: a[2 * n] = Fr(c * sig(k - 1, n))
    return a
E2, E4, E6 = eis(-24, 2), eis(240, 4), eis(-504, 6)
def theta(kind):  # in s = q^(1/2) = e^{pi i z}: theta00 = sum s^(n^2), theta01 = sum (-1)^n s^(n^2)
    a = [Fr(0)] * N
    for n in range(-10, 11):
        if n * n < N: a[n * n] += (1 if n % 2 == 0 else -1) if kind == '01' else 1
    return a
def theta10_4():  # Theta2^4 = 16 q^(1/2) (sum_{n>=0} q^(n(n+1)/2))^4 = 16 s (sum s^(n(n+1)))^4
    b = [Fr(0)] * N
    for n in range(10):
        if n * (n + 1) < N: b[n * (n + 1)] += 1
    b4 = mul(mul(b, b), mul(b, b))
    return [Fr(0)] + [16 * x for x in b4[:N - 1]]
H2 = theta10_4(); t01 = theta('01'); H4 = mul(mul(t01, t01), mul(t01, t01))
X6 = add(mul(E2, E4), sc(-1, E6)); F = mul(X6, X6)
G = mul(mul(H2, mul(H2, H2)), add(sc(2, mul(H2, H2)), sc(5, mul(H2, H4)), sc(5, mul(H4, H4))))
Delta = [Fr(0)] * N; Delta[0] = Fr(1)
for n in range(1, N // 2 + 1):
    factor = [Fr(0)] * N; factor[0] = Fr(1)      # 1 - q^n
    if 2 * n < N: factor[2 * n] = Fr(-1)
    for _ in range(24): Delta = mul(Delta, factor)
Delta = [Fr(0), Fr(0)] + Delta[:N - 2]          # times q = s^2
X42 = sc(Fr(1, 288), add(E4, sc(-1, mul(E2, E2))))
Dq = lambda a: [Fr(n, 2) * a[n] for n in range(N)]   # q d/dq = (1/2) s d/ds
serre = lambda k, a: add(Dq(a), sc(Fr(-k, 12), mul(E2, a)))
print(f"\n5. q-series identities, exact in rational arithmetic through s^{N-1}:")
print("   d_2 H2 = (H2^2 + 2 H2 H4)/6 [(26)]:", serre(2, H2) == sc(Fr(1, 6), add(mul(H2, H2), sc(2, mul(H2, H4)))))
for name, X, rhs in (("(56)", F, add(sc(Fr(5, 6), mul(E4, F)), sc(12**3 * 100, mul(Delta, X42)))),
                     ("(57)", G, add(sc(Fr(5, 6), mul(E4, G)), sc(-640, mul(Delta, H2))))):
    lhs = serre(12, serre(10, X))
    print(f"   identity {name}: {lhs == rhs}")
print("   X_{4,2} = sum n sigma_1(n) q^n:", X42[:N:2][:6] == [Fr(n * sig(1, n)) if n else 0 for n in range(6)])

# 6. Lee's L = F'G - FG' and its weight-22 Serre derivative; Romik's constants
L = add(mul(Dq(F), G), sc(-1, mul(F, Dq(G))))
rhsL = mul(Delta, add(sc(172800, mul(X42, G)), sc(640, mul(H2, F))))
print("\n6. d_22 L = Delta (172800 X42 G + 640 H2 F):", serre(22, L) == rhsL)
print("   L = (d10 F) G - F (d10 G):", L == add(mul(serre(10, F), G), sc(-1, mul(F, serre(10, G)))))
print("   leading terms  F:", [(n, F[n]) for n in range(N) if F[n]][:2], " G:", [(n, G[n]) for n in range(N) if G[n]][:2], " (index = power of q^(1/2))")
g4 = mp.gamma(mp.mpf(1) / 4)
print("   Romik: e^{3pi} 9 Gamma(1/4)^16/(8192 pi^12) =", mp.nstr(mp.exp(3*pi) * 9 * g4**16 / (8192 * pi**12), 8),
      " vs e^{3pi} (pi^2/18) F(i) =", mp.nstr(mp.exp(3*pi) * pi**2 / 18 * forms(1)['F'], 8))
print("   Romik: 6 e^{2pi} Gamma(1/4)^20/(2pi)^15 - 240 =", mp.nstr(6 * mp.exp(2*pi) * g4**20 / (2*pi)**15 - 240, 8))
f1 = forms(1)
print("   special values: E2(i) - 3/pi =", mp.nstr(f1['E2'] - 3 / pi, 5), "; E4(i) - 3 Gamma(1/4)^8/(64 pi^6) =",
      mp.nstr(f1['E4'] - 3 * g4**8 / (64 * pi**6), 5), "; E6(i) =", mp.nstr(f1['E6'], 5))
# Romik's Lemma 3 constant: Ftilde_1(i) + Ftilde_2(i) from his (27), (28), with z = i, q = e^{pi i z} = e^{-pi}
z, qR = mp.mpc(0, 1), mp.exp(-pi)
E2i, E4i = 3 / pi, 3 * g4**8 / (64 * pi**6)
Ft1 = -480 * pi * 1j * z + (28800 * pi**2 * z**2 - 123840 * pi * 1j * z - 123840) * qR**2
Ft2 = pi**2 / 18 * qR**-2 * (E2i * E4i)**2 * z**2 - 2 * qR**-2 * (E4i**2 - 1) + (-28800 * pi**2 * z**2 + 123840) * qR**2
print("   Romik Lemma 3: Ftilde_1(i) + Ftilde_2(i) =", mp.nstr((Ft1 + Ft2).real, 10),
      "= 480pi + 123840 pi e^{-2pi} + e^{2pi}(2 - 45 Gamma(1/4)^16/(8192 pi^12)) =",
      mp.nstr(480*pi + 123840*pi*mp.exp(-2*pi) + mp.exp(2*pi) * (2 - 45 * g4**16 / (8192 * pi**12)), 10),
      "(Romik's displayed closed form omits the pi in the middle term)")
print("   small-t: k_+(0.1)/((512/(3pi)) t^2 e^{-pi/t}) =",
      mp.nstr(float(pi)/2160 * NU.A_B(0.1)[1][0] / (512/(3*pi) * mp.mpf(0.1)**2 * mp.exp(-pi/mp.mpf(0.1))), 8))

# 7. Jacobi's identity, counting form: for odd n, #{odd A,B,C,D : A^2+B^2+C^2+D^2 = 4n} = 2 r4(n)
def r4(n): R = int(n**0.5) + 1; return sum(1 for a in product(range(-R, R + 1), repeat=4) if sum(x * x for x in a) == n)
def odd4(m): R = int(m**0.5) + 1; odds = [x for x in range(-R, R + 1) if x % 2]; return sum(1 for a in product(odds, repeat=4) if sum(x * x for x in a) == m)
print("\n7. 2 r4(n) == odd reps of 4n, n odd < 30:", all(2 * r4(n) == odd4(4 * n) for n in range(1, 30, 2)))
# Where 18/pi^2 comes from: F(i/t) = t^10 (t X(it) - (6/pi) E4(it))^2 ~ (36/pi^2) t^10, G(i/t) ~ 2 t^10
for t in (2, 5):
    a, b = forms(1 / mp.mpf(t)), forms(t)
    print(f"   t={t}: F(i/t)/t^10 = {mp.nstr(a['F'] / t**10, 10)}, formula {mp.nstr((t * (b['E2'] * b['E4'] - b['E6']) - 6 / pi * b['E4'])**2, 10)}, 36/pi^2 = {mp.nstr(36 / pi**2, 10)}; G(i/t)/t^10 = {mp.nstr(a['G'] / t**10, 10)}")
