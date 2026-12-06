"""Numerical evaluation of Viazovska's g and g-hat from the Laplace-transform form (62)/(70),
with the kernels written in terms of classical forms. Checks against the paper and against
a direct 8-dimensional (radial) Fourier transform."""
import os, sys
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))   # also under python3 -I
import numpy as np
from numpy.polynomial.legendre import leggauss
from scipy.special import jv
import series as S

pi = np.pi
def as_float(a): return np.array([float(x) for x in a])
c_phi0 = as_float(S.phi0)[1:]      # from q^0   (phi0 = O(q))
c_phim2 = as_float(S.phim2)[1:]    # from q^0
c_phim4 = as_float(S.phim4)        # from q^-1
c_psiI = as_float(S.psiI)          # from s^-2
c_psiS = as_float(S.psiS)          # from s^0

def qs(c, q, start=0):      # sum_k c[k] q^(k+start)
    k = np.arange(len(c)) + start
    return np.sum(c[None, :] * q[:, None] ** k[None, :], axis=1)

def kernels(t):
    """Return (t^2 phi0(i/t), psi_I(it)) and their parts with asymptotics removed.
    For t >= 1 use expansions in q = e^{-2 pi t} via the quasimodular law (29);
    for t < 1 use q' = e^{-2 pi / t} directly."""
    t = np.atleast_1d(np.asarray(t, float))
    K0 = np.empty_like(t); KI = np.empty_like(t); K0r = np.empty_like(t); KIr = np.empty_like(t)
    big = t >= 1; sm = ~big
    tb = t[big]; q = np.exp(-2 * pi * tb); s = np.exp(-pi * tb)
    # t^2 phi0(i/t) = t^2 phi0(it) - (12/pi) t phi_{-2}(it) + (36/pi^2) phi_{-4}(it)
    rem0 = tb**2 * qs(c_phi0[1:], q, 1) - 12 / pi * tb * qs(c_phim2[1:], q, 1) + 36 / pi**2 * qs(c_phim4[2:], q, 1)
    asym0 = 36 / pi**2 * np.exp(2 * pi * tb) - 8640 / pi * tb + 36 * 504 / pi**2
    remI = qs(c_psiI[3:], s, 1)                       # psi_I(it) - e^{2 pi t} - 144
    asymI = np.exp(2 * pi * tb) + 144
    K0[big] = asym0 + rem0; KI[big] = asymI + remI; K0r[big] = rem0; KIr[big] = remI
    ts = t[sm]; qp = np.exp(-2 * pi / ts); sp = np.exp(-pi / ts)
    k0 = ts**2 * qs(c_phi0, qp, 0)                    # t^2 phi0(i/t)
    kI = -ts**2 * qs(c_psiS, sp, 0)                   # psi_I(it) = -t^2 psi_S(i/t)
    K0[sm] = k0; KI[sm] = kI
    K0r[sm] = k0 - (36 / pi**2 * np.exp(2 * pi * ts) - 8640 / pi * ts + 36 * 504 / pi**2)
    KIr[sm] = kI - (np.exp(2 * pi * ts) + 144)
    return K0, KI, K0r, KIr

def A_B(t):
    K0, KI, K0r, KIr = kernels(t)
    A = -K0 - 36 / pi**2 * KI; B = -K0 + 36 / pi**2 * KI
    return A, B, -K0r - 36 / pi**2 * KIr, -K0r + 36 / pi**2 * KIr

# t-quadrature: graded composite Gauss-Legendre on (0, 40]
xg, wg = leggauss(24)
edges = np.concatenate([np.geomspace(1e-3, 1, 40), np.linspace(1, 40, 157)[1:]])
edges = np.concatenate([[0.0], edges])
tn = np.concatenate([(a + b) / 2 + (b - a) / 2 * xg for a, b in zip(edges[:-1], edges[1:])])
tw = np.concatenate([(b - a) / 2 * wg for a, b in zip(edges[:-1], edges[1:])])
K0n, KIn, K0rn, KIrn = kernels(tn)

def lap(vals, r):   # int_0^inf vals(t) e^{-pi r^2 t} dt  on the grid, vectorised in r
    r = np.atleast_1d(r)
    return (np.exp(-pi * np.outer(r**2, tn)) * (tw * vals)[None, :]).sum(axis=1)

def parts(r):
    """P (Fourier-invariant part) and Q (anti-invariant part), with g = P - Q, ghat = P + Q.
    P = -(pi/2160) sin^2 * L[t^2 phi0(i/t)],  Q = (1/(60 pi)) sin^2 * L[psi_I(it)]."""
    r = np.atleast_1d(np.asarray(r, float)); s2 = np.sin(pi * r**2 / 2) ** 2
    P = np.empty_like(r); Q = np.empty_like(r)
    far = r > 1.9; near = ~far
    rf = r[far]
    P[far] = -(pi / 2160) * s2[far] * lap(K0n, rf)
    Q[far] = (1 / (60 * pi)) * s2[far] * lap(KIn, rf)
    rn = r[near]; x = rn**2
    with np.errstate(divide='ignore', invalid='ignore'):
        L0 = 36 / (pi**3 * (x - 2)) - 8640 / (pi**3 * x**2) + 36 * 504 / (pi**3 * x)   # Laplace of asym0
        LI = 1 / (pi * (x - 2)) + 144 / (pi * x)
        P[near] = -(pi / 2160) * s2[near] * (L0 + lap(K0rn, rn))
        Q[near] = (1 / (60 * pi)) * s2[near] * (LI + lap(KIrn, rn))
    # removable singularities at r = 0 and r = sqrt 2
    P[r == 0] = 1.0; Q[r == 0] = 0.0
    return P, Q

def g(r): P, Q = parts(r); return P - Q
def gh(r): P, Q = parts(r); return P + Q

if __name__ == "__main__":
    # 1. the two representations of the kernels (q-series at it for t >= 1, at i/t for t < 1)
    #    agree at t = 1, which checks the transformation laws used to switch between them
    (Am, Bm, _, _), (Ap, Bp, _, _) = A_B(np.array([1 - 1e-12])), A_B(np.array([1 + 1e-12]))
    print("t=1-/1+:  A = %.12g / %.12g   B = %.12g / %.12g   relative jumps %.1e, %.1e"
          % (Am[0], Ap[0], Bm[0], Bp[0], abs(Am[0] / Ap[0] - 1), abs(Bm[0] / Bp[0] - 1)))
    # 2. asymptotic forms quoted in the paper (Figure 1, 2): A ~ -72/pi^2 e^{2pi t} + 8640 t/pi - 23328/pi^2
    t = np.array([3.0]); A, B, Ar, Br = A_B(t)
    print("A(3) - A_inf(3) =", Ar[0], " B(3) - (8640 t/pi - 12960/pi^2) =", B[0] - (8640 * 3 / pi - 12960 / pi**2))
    # 3. signs of A, B on a fine grid
    tt = np.concatenate([np.linspace(0.02, 1, 2000), np.linspace(1, 30, 5000)])
    A, B, _, _ = A_B(tt)
    print("max A on (0.02,30):", A.max(), "  min B:", B.min())
    # 4. special values
    eps = 1e-6; r2 = np.sqrt(2)
    print("g(0), ghat(0) =", g([0.0])[0], gh([0.0])[0], "  limits r->0:", g([1e-3])[0], gh([1e-3])[0])
    print("g'(sqrt2) num =", (g([r2 + eps])[0] - g([r2 - eps])[0]) / (2 * eps), " exact -sqrt2/60 =", -r2 / 60)
    for n in range(1, 6):
        r = np.sqrt(2 * n); h = 1e-4
        print(" n=%d  g=% .3e  g'=% .3e  ghat=% .3e  ghat'=% .3e" % (n, g([r])[0], (g([r + h])[0] - g([r - h])[0]) / (2*h),
              gh([r])[0], (gh([r + h])[0] - gh([r - h])[0]) / (2*h)))
    # double zeros: f(r)/(r - sqrt(2n))^2 approaches the same nonzero limit from both sides
    for n in range(2, 6):
        r = np.sqrt(2 * n)
        for name, f in (("g", g), ("ghat", gh)):
            print("   n=%d  %-4s  f/(r-r_n)^2 at r_n -/+ h:" % (n, name),
                  "  ".join("% .6e/% .6e" % (f([r - h])[0] / h**2, f([r + h])[0] / h**2) for h in (1e-2, 1e-3)))
    # 5. sign conditions on a grid
    rr = np.linspace(r2 + 1e-3, 6, 4000); print("max g on (sqrt2, 6]:", g(rr).max())
    rr = np.linspace(0, 6, 4000); print("min ghat on [0, 6]:", gh(rr).min())
    # 6. direct radial Fourier transform in R^8:  F(rho) = 2 pi rho^{-3} int_0^inf g(r) J_3(2 pi rho r) r^4 dr
    xr, wr = leggauss(30); ed = np.linspace(0, 9, 181)
    rn = np.concatenate([(a + b) / 2 + (b - a) / 2 * xr for a, b in zip(ed[:-1], ed[1:])])
    wn = np.concatenate([(b - a) / 2 * wr for a, b in zip(ed[:-1], ed[1:])])
    Pn, Qn = parts(rn); gn = Pn - Qn
    print("Fourier check (rho, FT[g], formula ghat, FT[P]-P, FT[Q]+Q):")
    for rho in (0.3, 0.8, 1.2, 1.5, 2.2, 2.9):
        FT = lambda v: 2 * pi * rho**-3 * np.sum(wn * v * jv(3, 2 * pi * rho * rn) * rn**4)
        P1, Q1 = parts([rho])
        print("  %.1f  % .10f  % .10f  % .2e  % .2e" % (rho, FT(gn), gh([rho])[0], FT(Pn) - P1[0], FT(Qn) + Q1[0]))
    print("FT at 0 (= integral of g over R^8):", 2 * pi**4 / 6 * np.sum(wn * gn * rn**7), "(should be ghat(0)=1; vol S^7 = pi^4/3)")
    # 7. the kernel identity t^2 phi0(i/t) = [t (E2E4-E6)(it) - (6/pi) E4(it)]^2 / Delta(it)
    X, E4, D = as_float(S.X), as_float(S.E4), as_float(S.Delta)
    for t in (0.4, 0.9, 1.3, 2.0):
        q = np.exp(-2 * pi * t)
        def at_it(c): return sum(c[k] * q**k for k in range(len(c)))
        lhs = kernels(np.array([t]))[0][0]
        rhs = (t * at_it(X) - 6 / pi * at_it(E4))**2 / at_it(D)
        print("t=%.1f  t^2 phi0(i/t) = %.12g   via E2, E4, E6 at it: %.12g   rel. diff %.1e" % (t, lhs, rhs, abs(lhs / rhs - 1)))
