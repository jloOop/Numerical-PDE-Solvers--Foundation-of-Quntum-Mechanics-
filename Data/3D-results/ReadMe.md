# 3D results

These visual records accompany [Jozani and Tumulka, *Physical Review Research* **8**, 033072 (2026)](https://doi.org/10.1103/g4wn-ctbl).

| Explore | Contents |
|---|---|
| [Density-evolution animations](TimeEvolution-WaveFunction-Gifs/Links-to-Gifs.md) | Release archives organized by guide length, confinement, and initial spin angle. |
| [Bohmian trajectories](Bohmian-Trajectories/Links-to-Simulations.md) | Archived trajectory plots, arrival comparisons, and parameter/diagnostic logs. |
| [Selected gallery](../../docs/GALLERY.md) | Embedded previews with explanations and source information. |
| [Release manifest](../release_assets.csv) | Exact archive URLs, byte sizes, and checksums. |

The guide length is denoted by `Lz`, transverse harmonic confinement by `omega`, and initial spin polar angle by `theta`. In the trajectory archive, `+C` marks the spinor absorbing-boundary cases; folders without that tag are scalar-labelled. The counting plane in the documented 3D workflow is the last interior grid layer, `Lz - hz`; consult each run log for the actual grid and each archive guide for labeling qualifications.

**Reading arrival comparisons:** the probability-loss curve represents the detector click law. A trajectory first-hit histogram represents the stated guidance current and boundary model. In particular, a Pauli-current histogram with a scalar absorbing boundary need not coincide with detector clicks. The [scientific guide](../../docs/SCIENCE.md) explains why.

For practical availability and reproduction details, see [REPRODUCING.md](../../REPRODUCING.md).
