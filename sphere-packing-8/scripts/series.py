"""Exact q-expansions of the modular objects in Viazovska (arXiv:1603.04246v2), sec. 4.
Half-integer expansions use s = q^(1/2) = e^{pi i z}; index k means s^k."""
from fractions import Fraction

N = 40            # number of q-coefficients kept (q^0 .. q^(N-1))
NS = 2 * N        # number of s-coefficients kept

def sigma(k, n): return sum(d**k for d in range(1, n + 1) if n % d == 0)
def mul(a, b, n):
    return [sum(a[i] * b[m - i] for i in range(m + 1) if i < len(a) and m - i < len(b)) for m in range(n)]
def add(*xs):
    n = min(len(x) for x in xs); return [sum(x[i] for x in xs) for i in range(n)]
def scale(c, a): return [c * x for x in a]
def inv(a, n):  # 1/a for a[0] != 0
    r = [Fraction(1, 1) / a[0]]
    for m in range(1, n):
        r.append(-sum(a[i] * r[m - i] for i in range(1, m + 1) if i < len(a)) / a[0])
    return r

E2 = [1] + [-24 * sigma(1, n) for n in range(1, N)]
E4 = [1] + [240 * sigma(3, n) for n in range(1, N)]
E6 = [1] + [-504 * sigma(5, n) for n in range(1, N)]
E43 = mul(mul(E4, E4, N), E4, N); E62 = mul(E6, E6, N)
Delta = [Fraction(x - y, 1728) for x, y in zip(E43, E62)]          # q - 24q^2 + ...
Dq = Delta[1:] + [0]                                                # Delta / q
iDq = inv(Dq, N)                                                    # q / Delta
# A series is a list of coefficients; the comment at each says which power comes first.
def over_delta(num):   # num/Delta, num a q-series starting at q^0 -> returns coeffs from q^-1
    return mul(num, iDq, N)
phim4 = over_delta(mul(E4, E4, N))                    # = 1728 E4^2/(E4^3-E6^2) = E4^2/Delta
varphim2 = over_delta(scale(-1, mul(E4, E6, N)))      # varphi_{-2} = -E4E6/Delta  (eq. 23)
jm1728 = over_delta(E62)                              # j - 1728 = E6^2/Delta
# phi0 = phim4 E2^2 + 2 phim2 E2 + j - 1728   (coeffs from q^-1)
phim2 = add(mul(phim4, E2, N), varphim2)            # phi_{-2} = varphi_{-4} E2 + varphi_{-2}  (eq. 27)
phi0 = add(mul(phim4, mul(E2, E2, N), N), scale(2, mul(varphim2, E2, N)), jm1728)
X = add(mul(E2, E4, N), scale(-1, E6))                # E2E4 - E6
phi0_alt = over_delta(mul(X, X, N))                   # (E2E4-E6)^2/Delta

# theta functions in s = q^(1/2): theta00 = sum s^{n^2}, theta01 = sum (-1)^n s^{n^2},
# theta10 = s^{1/4} * sum s^{n^2+n}  -> theta10^4 = s * T4, theta10^8 = s^2 * T4^2
def ser(f):
    a = [0] * NS
    for n in range(-NS, NS + 1):
        e, c = f(n)
        if 0 <= e < NS: a[e] += c
    return a
th00 = ser(lambda n: (n * n, 1)); th01 = ser(lambda n: (n * n, 1 if n % 2 == 0 else -1)); t10 = ser(lambda n: (n * n + n, 1))
p4 = lambda a: mul(mul(a, a, NS), mul(a, a, NS), NS)
U, W, T4 = p4(th00), p4(th01), p4(t10)      # theta00^4, theta01^4, theta10^4 / s
U2, W2, T42 = mul(U, U, NS), mul(W, W, NS), mul(T4, T4, NS)
iU2, iW2, iT42 = inv(U2, NS), inv(W2, NS), inv(T42, NS)
V = [0] + T4[:-1]                            # theta10^4 as s-series
# psi_I = 128 (U+W)/V^2 + 128 (W-V)/U^2 ; V^2 = s^2 T4^2  -> first term coefficients start at s^-2
t1 = scale(128, mul(add(U, W), iT42, NS))            # starts at s^-2
t2 = scale(128, mul(add(W, scale(-1, V)), iU2, NS))  # starts at s^0
psiI = [t1[0], t1[1]] + add(t1[2:], t2[:NS - 2])     # coeffs from s^-2
# psi_T = 128 (U+W)/V^2 + 128 (U+V)/W^2   (eq. 47)
t2T = scale(128, mul(add(U, V), iW2, NS))
psiT = [t1[0], t1[1]] + add(t1[2:], t2T[:NS - 2])
# psi_S = -128 (U+V)/W^2 - 128 (V-W)/U^2   (eq. 48)
psiS = add(scale(-128, mul(add(U, V), iW2, NS)), scale(-128, mul(add(V, scale(-1, W)), iU2, NS)))
# the page's single-fraction form: psi_I = 128 W (2U^2 + U V + 2 V^2) / (U^2 V^2)
num = mul(W, add(scale(2, U2), mul(U, V, NS), scale(2, mul(V, V, NS))), NS)
psiI_alt = scale(128, mul(mul(num, iU2, NS), iT42, NS))   # starts at s^-2

# coefficients printed in the paper, for comparison
PAPER = {
    "phi_-4": [1, 504, 73764, 2695040, 54755730],                       # (32), from q^-1
    "phi_-2": [0, 720, 203040, 9417600, 223473600, 3566782080],         # (33), from q^-1
    "phi_0": [0, 0, 518400, 31104000, 870912000, 15697152000],          # (34), from q^-1
    "psi_I": [1, 0, 144, -5120, 70524, -626688, 4265600],              # (49), from s^-2
    "psi_T": [1, 0, 144, 5120, 70524, 626688, 4265600],                 # (50), from s^-2
    "psi_S": [0, -10240, 0, -1253376, 0, -48328704, 0, -1059078144],    # (51), from s^0
}

if __name__ == "__main__":
    def show(a, k=6): return [int(x) if Fraction(x).denominator == 1 else x for x in a[:k]]
    def match(a, name): return list(a[:len(PAPER[name])]) == PAPER[name]
    print("Delta          ", show(Delta))
    print("phi_-4 (q^-1)  ", show(phim4), " matches paper (32):", match(phim4, "phi_-4"))
    print("phi_-2 (q^-1)  ", show(phim2), " matches paper (33):", match(phim2, "phi_-2"))
    print("phi_0  (q^-1)  ", show(phi0), " matches paper (34):", match(phi0, "phi_0"))
    print("phi0 == (E2E4-E6)^2/Delta:", phi0[:N - 2] == phi0_alt[:N - 2])
    print("psi_I  (s^-2)  ", show(psiI, 9), " matches paper (49):", match(psiI, "psi_I"))
    print("psi_T  (s^-2)  ", show(psiT, 9), " matches paper (50):", match(psiT, "psi_T"))
    print("psi_S  (s^0)   ", show(psiS, 9), " matches paper (51):", match(psiS, "psi_S"))
    print("psi_I single-fraction form == psi_I:", psiI_alt[:NS - 4] == psiI[:NS - 4])
    print("psi_T + psi_S == psi_I:", add(psiT, [0, 0] + psiS)[:NS - 4] == psiI[:NS - 4])
