```
The Universe Cycle

import math

# ---------------------------------------------------------------------------
# 1. Lattice vector
# R = n1*a1 + n2*a2 + n3*a3
def lattice_vector(n1, n2, n3, a1, a2, a3):
    """Return real-space lattice vector R."""
    return (
        n1 * a1[0] + n2 * a2[0] + n3 * a3[0],
        n1 * a1[1] + n2 * a2[1] + n3 * a3[1],
        n1 * a1[2] + n2 * a2[2] + n3 * a3[2],
    )

# ---------------------------------------------------------------------------
# 2. Bragg's law  2 d sinθ = n λ
#    and χ = 2 (1 - g)
def bragg_n(d, theta, wavelength):
    """Return order n from Bragg's law."""
    return 2.0 * d * math.sin(theta) / wavelength

def chi_from_g(g):
    """χ = 2 (1 - g)."""
    return 2.0 * (1.0 - g)

# ---------------------------------------------------------------------------
# 3. Ginzburg–Landau free-energy density
# F(ψ,T) = F0(T) + a(T-Tc)|ψ|² + (b/2)|ψ|⁴ + γ|∇ψ|²
def ginzburg_landau(psi, grad_psi, T, Tc, F0, a, b, gamma):
    """Scalar free-energy density (complex ψ handled via |ψ|²)."""
    abs2 = psi.real**2 + psi.imag**2
    abs4 = abs2 * abs2
    grad2 = grad_psi.real**2 + grad_psi.imag**2
    return F0 + a * (T - Tc) * abs2 + 0.5 * b * abs4 + gamma * grad2

# ---------------------------------------------------------------------------
# 4. Clapeyron equation  dP/dT = ΔH / (T ΔV)
def clapeyron_dP_dT(delta_H, T, delta_V):
    return delta_H / (T * delta_V)

# ---------------------------------------------------------------------------
# 5. Boltzmann entropy  S = kB ln Ω
def boltzmann_entropy(Omega, kB=1.380649e-23):
    return kB * math.log(Omega)

# ---------------------------------------------------------------------------
# 6. Fermionic antisymmetry  ψ(x1,x2) = -ψ(x2,x1)
def is_antisymmetric(psi_func, x1, x2, tol=1e-12):
    """Return True if the two-particle wave-function is antisymmetric."""
    return abs(psi_func(x1, x2) + psi_func(x2, x1)) < tol

# ---------------------------------------------------------------------------
# 7. Fermi energy of a 3-D free-electron gas
# EF = (ħ² / 2m) (3 π² n)^{2/3}
def fermi_energy(n, hbar=1.0545718e-34, m=9.1093837e-31):
    return (hbar**2 / (2.0 * m)) * (3.0 * math.pi**2 * n)**(2.0/3.0)

# ---------------------------------------------------------------------------
# 8–11. Pair-correlation function g(r)
# g(r) = 1/(4π r² ρ N) Σ_i Σ_{j≠i} δ(r - r_ij)
# asymptotic limit g(r→∞) = 1
# density fluctuation Δρ(r) = ρ(r) - ρ̄(r)

def pair_correlation_histogram(positions, r_bins, box_volume):
    """
    Pure-Python histogram estimator of g(r).
    positions : list of (x,y,z) tuples
    r_bins    : list of bin edges (must be strictly increasing)
    """
    N = len(positions)
    rho = N / box_volume
    hist = [0] * (len(r_bins) - 1)

    for i in range(N):
        for j in range(i + 1, N):
            dx = positions[i][0] - positions[j][0]
            dy = positions[i][1] - positions[j][1]
            dz = positions[i][2] - positions[j][2]
            rij = math.sqrt(dx*dx + dy*dy + dz*dz)
            for k in range(len(r_bins) - 1):
                if r_bins[k] <= rij < r_bins[k+1]:
                    hist[k] += 2          # count each pair once for each particle
                    break

    g = []
    for k in range(len(hist)):
        r_mid = 0.5 * (r_bins[k] + r_bins[k+1])
        dr = r_bins[k+1] - r_bins[k]
        shell_vol = 4.0 * math.pi * r_mid**2 * dr
        ideal = rho * N * shell_vol
        g.append(hist[k] / ideal if ideal > 0 else 0.0)
    return g

def density_fluctuation(rho_r, rho_bar):
    return [r - rho_bar for r in rho_r]

# ---------------------------------------------------------------------------
# 12. Bond-orientational order parameter Q_l
# Q_l = 4π/(2l+1) Σ_m | (1/Nb) Σ_j Y_lm(θ_ij, ϕ_ij) |²
# (spherical harmonics are left as placeholders; pure-Python Ylm is lengthy)

def ql_placeholder(l, bond_angles):
    """
    Skeleton for Q_l.  bond_angles = list of (theta, phi) for the Nb bonds
    of a central particle.  Full Ylm implementation omitted for brevity.
    """
    Nb = len(bond_angles)
    if Nb == 0:
        return 0.0
    # In a real code one would evaluate the spherical harmonics here.
    # For demonstration we return a dummy value.
    return 0.0

# ---------------------------------------------------------------------------
# 13. Bose–Einstein distribution (p = 0, T < Tc)
# n(ε) = 1 / (exp((ε-μ)/kT) - 1)
def bose_occupation(eps, mu, T, kB=1.380649e-23):
    x = (eps - mu) / (kB * T)
    if x <= 0:
        raise ValueError("Occupation diverges for ε ≤ μ")
    return 1.0 / (math.exp(x) - 1.0)

# ---------------------------------------------------------------------------
# 14. Time-independent Gross–Pitaevskii equation
# [ -(ħ²/2m) ∇² + V_ext(x) + g |Ψ(x)|² ] Ψ(x) = μ Ψ(x)
def gpe_residual(psi, lap_psi, Vext, g, mu, hbar=1.0545718e-34, m=1.0):
    """
    Return the local residual of the GPE (should be ~0 for an eigenstate).
    All fields are complex numbers (or pure-Python complex).
    """
    kinetic = -(hbar**2 / (2.0 * m)) * lap_psi
    interaction = g * (psi.real**2 + psi.imag**2) * psi
    return kinetic + Vext * psi + interaction - mu * psi

# ---------------------------------------------------------------------------
# 15. Dilute-gas condition  n_B a_B³ ∼ 1
def is_dilute(n_B, a_B, tol=0.1):
    """Return True when the gas is still considered dilute (n a³ ≪ 1)."""
    return n_B * a_B**3 < tol

# ---------------------------------------------------------------------------
# Tiny self-test
if __name__ == "__main__":
    print("Fermi energy (n=1e28 m^-3):", fermi_energy(1e28), "J")
    print("Clapeyron example:", clapeyron_dP_dT(1e5, 300, 1e-5))
    print("Boltzmann S (Ω=1e23):", boltzmann_entropy(1e23))
    print("Dilute check (n=1e20, a=1e-9):", is_dilute(1e20, 1e-9))
```
