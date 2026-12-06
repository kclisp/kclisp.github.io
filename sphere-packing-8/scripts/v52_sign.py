"""Sign check for Viazovska's b (arXiv:1603.04246v2).
Evaluates her contour definition (52) of b directly, with psi_I and psi_S from their theta-function
definitions (46)-(48), and compares with the b used on the page, b(r) = 4i sin^2(pi r^2/2) int_0^inf psi_I(it) e^{-pi r^2 t} dt
(her (58)-(62) and Theorem 4). Prints the ratio, which is -1: (52) and (53) give -b, and the sign changes
in the first line of the proof of her Proposition 7. Requires mpmath. Run: python3 v52_sign.py"""
import mpmath as mp

mp.mp.dps = 20
pi = mp.pi
I = mp.mpc(0, 1)


def th(z):
    """theta_00, theta_01, theta_10 at z, with nome e^{pi i z}."""
    q = mp.exp(pi * I * z)
    return mp.jtheta(3, 0, q), mp.jtheta(4, 0, q), mp.jtheta(2, 0, q)


def psiS_direct(z):                    # (48)
    a, b, c = th(z)
    A, B, C = a**4, b**4, c**4
    return -128 * (A + C) / B**2 - 128 * (C - B) / A**2


def psiI_direct(z):                    # (46)
    a, b, c = th(z)
    A, B, C = a**4, b**4, c**4
    return 128 * (A + B) / C**2 + 128 * (B - C) / A**2


# Near the real axis the theta series converge slowly, so use the S-law there.
def psiI(w):
    if mp.im(w) >= 0.4:
        return psiI_direct(w)
    return w**2 * psiS_direct(-1 / w)


def psiS(z):
    if mp.im(z) >= 0.4:
        return psiS_direct(z)
    return z**2 * psiI_direct(-1 / z)


def psiT(z):                           # psi_T = psi_I | T
    return psiI(z + 1) if mp.re(z) < 0 else psiI(z - 1)


# consistency checks of the two evaluations
z0 = mp.mpc(0.3, 0.6)
print("psiI direct vs via S:", psiI_direct(z0), z0**2 * psiS_direct(-1 / z0))
print("psiT+psiS-psiI at z0:", psiI(z0 + 1) + psiS(z0) - psiI(z0))


def seg(f, a, b, r):
    """int over the segment from a to b of f(z) e^{pi i r^2 z} dz."""
    return mp.quad(lambda s: f(a + (b - a) * s) * mp.exp(pi * I * r**2 * (a + (b - a) * s)) * (b - a), [0, 0.5, 1])


def b52(r):                            # (52)
    v = seg(psiT, -1, I, r) + seg(psiT, 1, I, r) - 2 * seg(psiI, 0, I, r)
    v += -2 * mp.quad(lambda t: psiS(I * t) * mp.exp(-pi * r**2 * t) * I, [1, 3, mp.inf])
    return v


def bpage(r):
    return 4 * I * mp.sin(pi * r**2 / 2)**2 * mp.quad(lambda t: psiI(I * t) * mp.exp(-pi * r**2 * t), [0, 0.5, 1, 3, mp.inf])


for r in (mp.mpf('1.7'), mp.mpf('2.3')):
    x, y = b52(r), bpage(r)
    print("r=", r, " b(V52) =", mp.nstr(x, 12), " page b =", mp.nstr(y, 12), " ratio", mp.nstr(x / y, 8))
