"""Check the example kernel of the meromorphic-modular-form card in site/index.html.

kappa = Delta * E6 / E4^5 has weight 12 + 6 - 20 = -2 for SL2(Z). With k(t) = kappa(it):
1. E4(it) >= 1 for t > 0 (all terms of its q-series are positive), so k has no poles there.
2. (Uk)(t) = t^2 k(1/t) equals -k(t), computing both sides from q-series (no S-law assumed).
3. k(t) -> 0 at both ends, and f(r) = int_0^oo k(t) exp(-pi r^2 t) dt satisfies f^ = -f,
   with f^ computed by the 8-dimensional Hankel transform.
"""
import numpy as np
from mpmath import mp, mpf, exp, pi
from scipy.special import jv
mp.dps = 30

def sigma(n, k): return sum(d**k for d in range(1, n+1) if n % d == 0)
N = 400
S3 = [sigma(n, 3) for n in range(N)]; S5 = [sigma(n, 5) for n in range(N)]

def kq(t):                      # k(t) = kappa(it) from q-series, q = e^{-2 pi t}
    q = exp(-2*pi*t)
    E4 = 1 + 240*sum(S3[n]*q**n for n in range(1, N))
    E6 = 1 - 504*sum(S5[n]*q**n for n in range(1, N))
    D = q
    for n in range(1, N): D *= (1 - q**n)**24
    return D*E6/E4**5, E4

print("1. min of E4(it) over t in [0.2, 5]:", min(kq(mpf(t))[1] for t in np.linspace(.2, 5, 25)))
print("2. t^2 k(1/t) / k(t), from q-series on both sides:")
for t in ["0.35", "0.5", "0.8", "1.25", "2"]:
    t = mpf(t); print("   t =", t, " ratio =", mp.nstr(t**2*kq(1/t)[0]/kq(t)[0], 20))

# 3. eigenfunction check (k for t < 1 from t^2 k(1/t) = -k(t), verified above)
def k(t): return float(kq(mpf(t))[0]) if t >= 1 else -t*t*float(kq(mpf(1/t))[0])
u = np.linspace(np.log(0.02), np.log(40), 2400); ts = np.exp(u); ks = np.array([k(t) for t in ts])
print("3. |k| at t = 0.02 and 40:", abs(ks[0]), abs(ks[-1]))
r = np.linspace(0, 7, 3501)
f = np.array([np.trapezoid(ks*ts*np.exp(-np.pi*rr**2*ts), u) for rr in r])
for rho in (0.4, 0.9, 1.3, 1.8):
    fh = 2*np.pi*rho**-3*np.trapezoid(f*jv(3, 2*np.pi*rho*r)*r**4, r)
    mf = -np.interp(rho, r, f)
    print(f"   rho = {rho}:  f^ = {fh:.10e},  -f = {mf:.10e},  rel. diff {abs(fh / mf - 1):.1e}")
