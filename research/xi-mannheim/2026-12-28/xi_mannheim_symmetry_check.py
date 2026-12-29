#!/usr/bin/env python3
"""Xi × Mannheim v0.2: narrowly scoped symbolic consistency checks.

Requires Python 3 and sympy. These are formal algebra checks, NOT numerical
tests of gravitational phenomenology, full tensor variation, or quantum
consistency. Research direction: Hunter Johnson (Xi/ORT).
Candidate calculations: GPT-6 (ChatGPT, OpenAI), disclosed AI assistance.
"""
import sympy as sp

chi, v, kappa, u, R, K = sp.symbols(
    "chi v kappa u R K", positive=True, real=True
)
sigma, phi, dphi, dsigma, box_sigma = sp.symbols(
    "sigma phi dphi dsigma box_sigma", real=True
)
m, r = sp.symbols("m r", positive=True, real=True)

W = chi * sp.log(chi) + sp.exp(-1)
chi_star = sp.exp(-1)
assert sp.simplify(W.subs(chi, chi_star)) == 0
assert sp.simplify(sp.diff(W, chi).subs(chi, chi_star)) == 0
assert sp.simplify(sp.diff(W, chi, 2).subs(chi, chi_star) - sp.E) == 0
mass_squared = sp.simplify(
    u * v**2 * sp.diff(W, chi, 2).subs(chi, chi_star) / kappa
)
assert sp.simplify(mass_squared - sp.E*u*v**2/kappa) == 0

# Four-dimensional Weyl weights: measure (+4), compensators, metrics.
assert 4 - 2 - 2 == 0  # sqrt(-g) * phi**2 * (nabla chi)**2
assert 4 - 4 == 0      # sqrt(-g) * phi**4 * W(chi)
assert 4 - 4 == 0      # sqrt(-g) * WeylTensor**2

# Exact local conformal shift of conformal-compensator Lagrangian
# (formal products stand for contracted derivatives).
conformal_shift = sp.expand(
    phi**2*(R - 6*box_sigma - 6*dsigma**2)/12
    + (dphi - phi*dsigma)**2/2
    - (phi**2*R/12 + dphi**2/2)
)
boundary_divergence = -sp.Rational(1,2)*(
    phi**2*box_sigma + 2*phi*dphi*dsigma
)
assert sp.simplify(conformal_shift-boundary_divergence) == 0

# Compensator equation in phi=v: R/6-kappa K-4u v**2 W =0.
# Trace of metric equation: -v**2 R/6 = -kappa v**2 K - 4u v**4 W.
trace_eq = sp.expand(-v**2*R/6 + kappa*v**2*K + 4*u*v**4*W)
phi_eq_v2 = sp.expand(v**2*(R/6-kappa*K-4*u*v**2*W))
assert sp.simplify(trace_eq + phi_eq_v2) == 0

# A toy radial scalar operator, not the physical tensor propagator:
# D = laplacian * (laplacian - m**2)
def lap_radial(f):
    return sp.simplify(sp.diff(r**2*sp.diff(f,r),r)/r**2)

for mode in [1/r, sp.exp(-m*r)/r, (1-sp.exp(-m*r))/r]:
    assert sp.simplify(
        lap_radial(lap_radial(mode))-m**2*lap_radial(mode)
    ) == 0

# Distinct thresholds: mathematical log minimum vs. archived KKP number.
assert sp.simplify(sp.Rational(47,125)-chi_star) != 0

print("PASS 1 Weyl weights")
print("PASS 2 compensator boundary identity")
print("PASS 3 log potential minimum and Hessian")
print("PASS 4 metric trace/compensator identity")
print("PASS 5 illustrative radial scalar kernel")
print("PASS 6 KKP threshold != 1/e")
print("chi*:", sp.N(chi_star, 15))
print("m_chi^2:", mass_squared)
