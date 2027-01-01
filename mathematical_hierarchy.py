#!/usr/bin/env python3
"""
Pure-Python encoding of the full mathematical chain:

vectors (R = n1 a1 + n2 a2 + n3 a3)
→ planes (2d sinθ = nλ) ∧ manifold genus g : χ = 2(1-g)
→ Landau free energy functional F(ψ, T)
→ Clausius–Clapeyron
→ microstates Ω : S = kB ln Ω
→ quantum state antisymmetry (Pauli)
→ Fermi energy EF
→ radial distribution g(r)
→ coordination shells → statistical uniformity
→ residual angular correlations Δρ(r)
→ Steinhardt bond-orientational order Ql
→ Bose distribution → Gross–Pitaevskii condensate
→ bosonic saturation nB aB³ ~ 1
"""

from dataclasses import dataclass, field
from typing import List


@dataclass
class MathStage:
    name: str
    equation: str
    description: str
    key_concepts: List[str] = field(default_factory=list)


class MathematicalHierarchy:
    """Sequential encoding of the complete physical-mathematical pipeline."""

    def __init__(self):
        self.stages: List[MathStage] = []
        self._build_chain()

    def _build_chain(self):
        self.stages = [
            MathStage(
                name="Lattice Vectors (Ordered Periodicity)",
                equation=r"R = n₁a₁ + n₂a₂ + n₃a₃",
                description=(
                    "Any lattice point is reached by integer combinations of the "
                    "primitive translation vectors. This is the discrete skeleton "
                    "of crystalline order."
                ),
                key_concepts=["Bravais lattice", "translational symmetry", "unit cell"]
            ),
            MathStage(
                name="Bragg Planes",
                equation=r"2d sinθ = nλ",
                description=(
                    "The lattice planes diffract radiation when the path-length "
                    "difference is an integer number of wavelengths, producing "
                    "sharp Bragg peaks characteristic of long-range order."
                ),
                key_concepts=["diffraction", "reciprocal lattice", "Miller indices"]
            ),
            MathStage(
                name="Manifold Topology (Genus)",
                equation=r"χ = 2(1 - g)",
                description=(
                    "The Euler characteristic classifies the global connectivity "
                    "of a closed surface. Topology sits above both crystalline "
                    "and amorphous realizations as the invariant stage."
                ),
                key_concepts=["Euler characteristic", "genus", "topological invariant"]
            ),
            MathStage(
                name="Landau Free-Energy Functional (Phases)",
                equation=(
                    r"F(ψ,T) = F₀(T) + a(T-Tc)|ψ|² + (b/2)|ψ|⁴ + γ|∇ψ|²"
                ),
                description=(
                    "The order-parameter expansion determines the stability of "
                    "ordered versus disordered phases and locates continuous "
                    "phase transitions."
                ),
                key_concepts=["order parameter", "phase transition", "Ginzburg–Landau"]
            ),
            MathStage(
                name="Clausius–Clapeyron Relation",
                equation=r"dP/dT = ΔH / (T ΔV)",
                description=(
                    "Thermodynamic identity governing the slope of first-order "
                    "phase boundaries in the P–T plane."
                ),
                key_concepts=["latent heat", "phase coexistence", "thermodynamic equilibrium"]
            ),
            MathStage(
                name="Entropy of Microstates",
                equation=r"S = k_B ln Ω",
                description=(
                    "Entropy counts the number of microscopic configurations "
                    "consistent with a macroscopic state, linking statistics "
                    "to thermodynamics."
                ),
                key_concepts=["Boltzmann entropy", "multiplicity", "configurational entropy"]
            ),
            MathStage(
                name="Pauli Antisymmetry (Quantum State)",
                equation=r"ψ(x₁,x₂) = -ψ(x₂,x₁)",
                description=(
                    "The wave function of two identical fermions must be "
                    "antisymmetric. When coordinates coincide the amplitude "
                    "vanishes, enforcing exclusion."
                ),
                key_concepts=["fermions", "exchange hole", "Slater determinant"]
            ),
            MathStage(
                name="Fermi Energy",
                equation=r"E_F = (ħ²/2m)(3π²n)^{2/3}",
                description=(
                    "The highest occupied single-particle energy at T=0 for a "
                    "non-interacting Fermi gas, fixed by particle density."
                ),
                key_concepts=["Fermi sea", "degeneracy pressure", "density of states"]
            ),
            MathStage(
                name="Radial Distribution Function",
                equation=(
                    r"g(r) = 1/(4π r² ρ N) Σ_i Σ_{j≠i} δ(r - r_ij)"
                ),
                description=(
                    "Isotropic projection of pair correlations. Peaks locate "
                    "preferred neighbor distances generated by Pauli-driven "
                    "potentials."
                ),
                key_concepts=["pair correlation", "shell structure", "liquid/glass structure"]
            ),
            MathStage(
                name="Coordination Shells & Statistical Uniformity",
                equation=r"r₁, r₂, r₃, …    and    g(r → ∞) = 1",
                description=(
                    "Successive coordination shells appear as peaks in g(r). "
                    "At large separation all correlations vanish and the "
                    "system recovers uniform density."
                ),
                key_concepts=["nearest-neighbor shell", "medium-range order", "asymptotic uniformity"]
            ),
            MathStage(
                name="Residual Angular Correlations",
                equation=r"Δρ(r) = ρ(r) - ρ̄(r)",
                description=(
                    "After the spherical (radial) average is subtracted, the "
                    "remaining density fluctuations carry directional and "
                    "orientational information."
                ),
                key_concepts=["residual density", "angular order", "beyond-pair correlations"]
            ),
            MathStage(
                name="Steinhardt Bond-Orientational Order",
                equation=(
                    r"Q_l = √[4π/(2l+1) Σ_m | (1/N_b) Σ_j Y_lm(θ_ij,φ_ij) |² ]"
                ),
                description=(
                    "Rotationally invariant measures of local orientational "
                    "order. Finite Q_l distinguishes crystalline from "
                    "amorphous residual geometry."
                ),
                key_concepts=["bond-orientational order", "icosahedral order", "local symmetry"]
            ),
            MathStage(
                name="Bose Distribution (Ground State p=0)",
                equation=r"n(ε) = 1 / (e^{(ε-μ)/k_B T} - 1)",
                description=(
                    "Occupation of single-particle states by bosons. Below Tc "
                    "the chemical potential approaches the ground-state energy "
                    "and macroscopic occupation occurs."
                ),
                key_concepts=["Bose–Einstein statistics", "chemical potential", "critical temperature"]
            ),
            MathStage(
                name="Gross–Pitaevskii Condensate Wavefunction",
                equation=(
                    r"(-ħ²/2m ∇² + V_ext(x) + g|Ψ(x)|²) Ψ(x) = μ Ψ(x)"
                ),
                description=(
                    "Mean-field equation for the macroscopic wave function of "
                    "a weakly interacting Bose condensate at zero momentum."
                ),
                key_concepts=["order parameter", "superfluid", "mean-field condensate"]
            ),
            MathStage(
                name="Bosonic Saturation",
                equation=r"n_B a_B³ ∼ 1",
                description=(
                    "Dimensionless density at which the bosonic modes fill the "
                    "available phase space. In crystals they saturate as Bloch "
                    "phonons; in amorphous networks as localized diffusons. "
                    "This final threshold locks residual geometry into "
                    "dynamical reality and closes the hierarchy."
                ),
                key_concepts=["dilute-gas parameter", "saturation", "phonon/diffuson filling"]
            ),
        ]

    def run(self) -> None:
        print("=" * 78)
        print("MATHEMATICAL HIERARCHY")
        print("ordered periodicity ∧ amorphicity ≔")
        print("Topology → Phases → States → Entropy → Pauli → Radial → Residual → Bosonic")
        print("=" * 78)
        print()

        for i, stage in enumerate(self.stages, 1):
            print(f"{i:2d}. {stage.name}")
            print(f"    Equation : {stage.equation}")
            print(f"    {stage.description}")
            if stage.key_concepts:
                print(f"    Concepts  : {', '.join(stage.key_concepts)}")
            if i < len(self.stages):
                print("    ↓")
            print()

        print("-" * 78)
        print("Final dual attractors of the completed chain:")
        print("  ↙  Ordered Periodicity (crystal)          Amorphicity (glass)  ↘")
        print("     Bloch-wave bosonic saturation           Diffuson / localized saturation")
        print("-" * 78)
        print()
        print("The fifteen mathematical stages form a single continuous operator")
        print("that takes abstract topological connectivity and returns the")
        print("concrete crystalline or amorphous realization of matter.")


def main():
    hierarchy = MathematicalHierarchy()
    hierarchy.run()


if __name__ == "__main__":
    main()
```
