# Results gallery

[Repository overview](../README.md) · [Scientific guide](SCIENCE.md) · [Run the CPU example](../REPRODUCING.md) · [3D archive catalog](../Data/ReadMe.md)

This page brings together a published result, selected historical visualizations, and a reproducible introductory example. Each has a different role: a detection-time distribution summarizes an ensemble, while an individual trajectory illustrates the geometry of the guiding dynamics.

## Published detection-time comparison

![Published spinor-ABC detection-time distributions for omega 1 and 100](figures/published_detection_comparison.png)

**Confinement changes the detector's time distribution.** These are panels (a) and (b) of **Figure 12** in Jozani and Tumulka, *Physical Review Research* **8**, 033072 (2026). They compare transverse confinement `omega=1` and `100`, with guide length `L=10` and absorber parameter `kappa=pi`. Blue curves show detector click densities, the shaded histograms show corresponding Bohmian arrivals, and orange curves give the detector-free comparison. By `t=20`, the detected fractions are **96%** and **76%**.

The orange curve is the detector-free scalar-flux comparison defined in Sec. II E of the paper; it is not the spin-dependent Pauli-current first-arrival distribution. The vertical dotted lines mark finite-window restricted means. They include undetected trials at the observation deadline; see [finite observation windows](SCIENCE.md#finite-observation-windows).

**Source:** journal p. 033072-10, [DOI: 10.1103/g4wn-ctbl](https://doi.org/10.1103/g4wn-ctbl), Alireza Jozani and Roderich Tumulka. Reproduced under [CC BY 4.0](https://creativecommons.org/licenses/by/4.0/). Changes are limited to cropping and rasterization; plotted values, labels, and legends are unchanged.

## Historical 3D Bohmian trajectories

| Initial spin angle `theta=0` | Initial spin angle `theta=pi/3` |
|---|---|
| ![One archived spinor-ABC trajectory for theta zero](figures/trajectory_spinor_theta0.png) | ![One archived spinor-ABC trajectory for theta pi over three](figures/trajectory_spinor_theta_pi3.png) |

Both images come from the spinor-ABC collection with `Lz=10` and `omega=100`. They display selected paths in three spatial dimensions. Different path shapes do not by themselves establish different ensemble click-time distributions.

| Image | Archived case | Source image |
|---|---|---|
| Left | `10.Lz=10_Omega=100_theta=0_+C` | `traj_sel_3D.png` |
| Right | `11.Lz=10_Omega=100_theta=pi:3_+C` | `traj_sel_3D-19.png` |

The images were extracted byte for byte from `Bohmian_Trajectories_4D.zip`. Its [case catalog](../Data/3D-results/Bohmian-Trajectories/Links-to-Simulations.md) links the archive and numeric run settings; [image provenance](figures/provenance.csv) records original member paths, logs, and checksums. The original image title describes random selection, but no trajectory identifier or selection seed accompanies these PNGs.

[View the archived projections for the theta=pi/3 case](figures/trajectory_spinor_theta_pi3_projections.png).

## Density-evolution animations

The 3D archives show probability density propagating through the guide and interacting with the detecting boundary. Use the [animation catalog](../Data/3D-results/TimeEvolution-WaveFunction-Gifs/Links-to-Gifs.md) to choose confinement, spin angle, guide length, and download size. Run logs accompany the media; the catalog records a model-label discrepancy in the long-guide archive.

For a lighter inline illustration, this preserved 1D animation follows a Gaussian wave packet and its illustrative Bohmian particles:

![Original one-dimensional Gaussian wave-packet animation](../1D/Outputs/1DEvolution_GaussianWavePacket.gif)

[Plane-wave animation](../1D/Outputs/1DEvolution_PlaneWave.gif) · [Original 1D output guide](../1D/Outputs/README.md)

These older images and animations are visual records. Their precise rendering settings are not reconstructed by the new CPU example below.

## Run your own small CPU example

![Portable CPU example: density, survival, numerical loss, and illustrative Bohmian tracers](figures/cpu_demo.png)

This preview was generated with [examples/run_1d.py](../examples/run_1d.py), using the normalized Gaussian defaults: `N=400`, `L=40`, `dt=0.01`, final time `40`, and `kappa=1`. The surviving norm plus accumulated endpoint loss remains one to numerical precision. The tracer paths are deterministic visual samples; no detection histogram is inferred from them.

```bash
python -m pip install -r requirements.txt
python examples/run_1d.py --output build/1d-demo
```

The command produces the overview, numerical arrays, a diagnostic table, and run metadata. [REPRODUCING.md](../REPRODUCING.md) gives the checked environment and the exact scope of this demonstration. [Saved preview metadata](verification/cpu_demo.json) records the environment and parameters used here.
