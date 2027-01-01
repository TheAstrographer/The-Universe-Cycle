#!/usr/bin/env python3
"""
Hierarchical Matter Decomposition
↦ Ordered Periodicity ∧ Amorphicity ≔
    Topology → Phases → States → Entropy →
    Pauli Exclusion Principle → Radial approximation →
    Residual Geometric Emergence → Bosonic Saturation
"""

from dataclasses import dataclass, field
from typing import List, Dict, Any


@dataclass
class Stage:
    name: str
    description: str
    key_physics: List[str] = field(default_factory=list)


class PhysicalHierarchy:
    """Encodes the full progression."""

    def __init__(self):
        self.stages: List[Stage] = []
        self._build_chain()

    def _build_chain(self):
        self.stages = [
            Stage(
                name="Topology",
                description=(
                    "Unifies ordered periodicity (crystalline lattices) "
                    "and amorphicity (glasses, disordered networks) "
                    "via deformation-invariant properties."
                ),
                key_physics=[
                    "topological invariants",
                    "persistent homology",
                    "defect structures",
                    "wavefunction topology"
                ]
            ),
            Stage(
                name="Phases",
                description=(
                    "Topology and symmetry breaking classify macroscopic "
                    "organizations of matter (crystalline, liquid, glass, "
                    "topological phases)."
                ),
                key_physics=["symmetry breaking", "phase diagrams", "order parameters"]
            ),
            Stage(
                name="States",
                description=(
                    "Microscopic realizations (particle configurations, "
                    "momenta, quantum numbers) that constitute each phase."
                ),
                key_physics=["microstates", "configuration space"]
            ),
            Stage(
                name="Entropy",
                description=(
                    "S = k_B ln Ω quantifies the multiplicity of accessible "
                    "microstates within a given phase/state."
                ),
                key_physics=["configurational entropy", "residual entropy", "thermodynamic multiplicity"]
            ),
            Stage(
                name="Pauli Exclusion Principle",
                description=(
                    "Fermionic constraint: no two identical fermions share "
                    "the same quantum state. Generates Fermi sea, "
                    "exchange-correlation hole, effective repulsive core "
                    "and oscillatory (Friedel) potentials."
                ),
                key_physics=[
                    "fermion statistics",
                    "exchange hole",
                    "effective interatomic potentials",
                    "short-range repulsion"
                ]
            ),
            Stage(
                name="Radial Approximation",
                description=(
                    "Projects many-body geometry onto isotropic radial "
                    "distance r via g(r) (radial distribution function). "
                    "Captures shell structure while averaging angular detail."
                ),
                key_physics=["g(r)", "spherical shells", "pair potentials", "Friedel oscillations"]
            ),
            Stage(
                name="Residual Geometric Emergence",
                description=(
                    "Angular, orientational and higher-order correlations "
                    "that survive after radial averaging. Produce lattice "
                    "geometry in crystals or local motifs (icosahedra, "
                    "cluster+glue) in amorphous solids."
                ),
                key_physics=[
                    "angular correlations",
                    "medium-range order",
                    "steric packing",
                    "local geometric motifs"
                ]
            ),
            Stage(
                name="Bosonic Saturation",
                description=(
                    "Bosonic degrees of freedom (phonons, composite bosons, "
                    "collective modes) saturate the available spectrum. "
                    "In ordered limit → extended Bloch waves; "
                    "in amorphous limit → localized/diffuson modes. "
                    "Locks in the final structural duality and can feed "
                    "back into topology/phase reorganization."
                ),
                key_physics=[
                    "Bose-Einstein statistics",
                    "phonon saturation",
                    "composite bosons",
                    "BEC / Mott crossover",
                    "collective condensation"
                ]
            ),
        ]

    def run(self) -> None:
        print("=" * 72)
        print("↦ Ordered Periodicity ∧ Amorphicity ≔")
        print("  Topology → Phases → States → Entropy →")
        print("  Pauli Exclusion Principle → Radial Approximation →")
        print("  Residual Feometric Emergence → Bosonic Saturation")
        print("=" * 72)
        print()

        for i, stage in enumerate(self.stages, 1):
            arrow = "→" if i < len(self.stages) else "∎"
            print(f"{i}. {stage.name}")
            print(f"   {stage.description}")
            if stage.key_physics:
                print("   Key concepts:", ", ".join(stage.key_physics))
            print(f"   {arrow}")
            print()

        print("-" * 72)
        print("Dual outcome of the completed chain:")
        print("  ↙ ordered periodicity          amorphicity ↘")
        print("  (Bloch-wave bosonic saturation) (diffuson / localized saturation)")
        print("-" * 72)
        print()
        print("The pipeline closes a full loop across symmetry, thermodynamics,")
        print("quantum statistics, geometric approximation, residual structure,")
        print("and collective bosonic occupation.")


def main():
    hierarchy = PhysicalHierarchy()
    hierarchy.run()


if __name__ == "__main__":
    main()
```
