"""Checks for the Weil-representation card in site/index.html.

omega(g) f(x) = (ic)^(-d/2) int exp(pi i (a|x|^2 - 2 x.y + d|y|^2)/c) f(y) dy   (c != 0)
omega(g) f(x) = a^(d/2) exp(pi i a b |x|^2) f(a x)                                (c == 0)

The kernel factorises over coordinates, so we work in one variable with (ic)^(-1/2) and
compare up to sign; for even d the d-th power of the sign is 1.
1. On G_{z,w}(x) = exp(pi i z x^2 + 2 pi i w x):
   omega(g) G_{z,w} = (cz+d)^(-1/2) exp(-pi i c w^2/(cz+d)) G_{gz, w/(cz+d)}  (up to sign).
2. The factor J(g; z, w) = (cz+d)^(-d/2) exp(-pi i c w.w/(cz+d)) is a cocycle (d = 2).
3. omega(g) omega(h) f = +-omega(gh) f for a non-Gaussian f, by direct quadrature.
4. S acts as i^(-1/2) times the Fourier transform (up to sign), and (ST)^3 = -I.
"""
import numpy as np
rng = np.random.default_rng(0)

def rand_sl2():
    a, b, c = rng.uniform(-1.5, 1.5, 3)
    a = a if abs(a) > .3 else .9
    c = c if abs(c) > .3 else .8
    return np.array([[a, b], [c, (1 + b*c)/a]])

def omega(g, f, x, y):
    """omega(g) applied to samples f(y) on grid y, evaluated at points x (one variable)."""
    (a, b), (c, d) = g; dy = y[1]-y[0]
    if abs(c) < 1e-12:
        raise ValueError("the integral formula needs c != 0")
    out = np.empty(len(x), complex)
    for i in range(0, len(x), 400):          # chunked to bound memory
        xc = x[i:i+400, None]
        out[i:i+400] = np.exp(1j*np.pi*(a*xc**2 - 2*xc*y[None, :] + d*y[None, :]**2)/c) @ f
    return (1j*c)**-.5 * out * dy

def mob(g, z): (a, b), (c, d) = g; return (a*z+b)/(c*z+d)

y = np.linspace(-8, 8, 8001)
xs = np.linspace(-1.5, 1.5, 7)
G = lambda z, w, t: np.exp(1j*np.pi*z*t**2 + 2j*np.pi*w*t)

print("1. omega(g) G_{z,w} vs formula (ratio should be +-1):")
for _ in range(4):
    g = rand_sl2(); (a, b), (c, d) = g
    z = complex(rng.uniform(-1, 1), rng.uniform(.6, 1.5)); w = complex(*rng.uniform(-.5, .5, 2))
    got = omega(g, G(z, w, y), xs, y)
    want = (c*z+d)**-.5*np.exp(-1j*np.pi*c*w*w/(c*z+d))*G(mob(g, z), w/(c*z+d), xs)
    r = got/want; print("   ratio", np.round(r[0], 10), " spread", f"{np.ptp(abs(r - r[0])):.1e}")

print("2. cocycle J(gh; z,w) = J(g; h(z,w)) J(h; z,w), d = 2:")
J = lambda g, z, w: (g[1, 0]*z+g[1, 1])**-1*np.exp(-1j*np.pi*g[1, 0]*(w@w)/(g[1, 0]*z+g[1, 1]))
for _ in range(4):
    g, h = rand_sl2(), rand_sl2(); z = complex(rng.uniform(-1, 1), rng.uniform(.5, 2)); w = rng.normal(size=2)+1j*rng.normal(size=2)
    hz, hw = mob(h, z), w/(h[1, 0]*z+h[1, 1])
    print("   rel. error", f"{abs(J(g@h, z, w) - J(g, hz, hw)*J(h, z, w))/abs(J(g@h, z, w)):.1e}")

print("3. omega(g) omega(h) f vs omega(gh) f, f = exp(-pi y^2)(1 + y + y^3/3) (ratio +-1):")
f = np.exp(-np.pi*y**2)*(1 + y + y**3/3)
yy = np.linspace(-10, 10, 5001)
for _ in range(3):
    g, h = rand_sl2(), rand_sl2()
    if abs((g@h)[1, 0]) < .3: continue
    hf = omega(h, f, yy, y)                    # omega(h) f sampled on yy
    two = omega(g, hf, xs, yy); one = omega(g@h, f, xs, y)
    r = two/one; print("   ratio", np.round(r[0], 6), " spread", f"{np.ptp(abs(r - r[0])):.1e}")

print("4. S = omega((0,-1),(1,0)) vs i^(-1/2) times Fourier transform; (ST)^3:")
S = np.array([[0., -1], [1, 0]]); T = np.array([[1., 1], [0, 1]])
Ff = np.array([np.sum(f*np.exp(-2j*np.pi*s*y))*(y[1]-y[0]) for s in xs])
print("   ratio", np.round(omega(S, f, xs, y)/(1j**-.5*Ff), 8)[[0, 3]])
print("   (ST)^3 =", (S@T@S@T@S@T).tolist())
