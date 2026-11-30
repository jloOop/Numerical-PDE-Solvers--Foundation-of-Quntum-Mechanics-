# Quantum Detection Times

**Schrödinger solvers, absorbing detectors, and Bohmian trajectories**

When does a detector register a quantum particle, and how does the detector change the result? This project uses numerical wave-function evolution and particle trajectories to study that question for a particle moving through a waveguide.

Research code and visual results accompanying:

**Alireza Jozani and Roderich Tumulka**, “Detection time distribution predicted using absorbing boundary conditions and imaginary potentials,” *Physical Review Research* **8**, 033072 (2026).

[Published paper](https://doi.org/10.1103/g4wn-ctbl) · [arXiv:2603.22044](https://arxiv.org/abs/2603.22044) · [Results gallery](docs/GALLERY.md) · [Run the CPU example](REPRODUCING.md) · [Scientific guide](docs/SCIENCE.md)

## Project at a glance

| Question | What this project does |
|---|---|
| **Physical problem** | Computes the probability distribution of a detector's registration time for a single quantum particle. |
| **Models compared** | A complex absorbing potential, a scalar absorbing boundary, and a spin-coupled absorbing boundary. |
| **Computational approach** | Finite-difference Schrödinger evolution, sparse implicit time stepping, probability-loss analysis, and Bohmian-trajectory visualization. |
| **Published 3D methods** | Python/CuPy, Crank–Nicolson propagation, restarted GMRES, and trajectory sampling in a harmonically confined waveguide. |
| **Available here** | The original 1D solver, a portable CPU demonstration, selected 1D media, and indexed 3D release archives. See the [availability table](PROJECT_SCOPE.md). |

**Computational development:** Alireza Jozani developed the numerical simulations, analysis workflows, and visualizations as part of the joint research with Roderich Tumulka. The publication describes the detector models, numerical methods, physical interpretation, and representative convergence checks.

## Main findings

- **The detector affects the dynamics.** Both absorbing-boundary and imaginary-potential models can produce partial reflection and structure in the detection-time distribution.
- **The boundary condition matters.** For the preparation studied, changing the initial spin orientation or transverse confinement does not change the scalar models' predicted click-time density. The spinor boundary makes the recorded distribution sensitive to confinement; changing the initial spin orientation had no noticeable effect in the tested cases.
- **Clicks and trajectory crossings must be identified carefully.** A detector's click-time distribution and a Bohmian first-arrival distribution agree under the corresponding model-specific conditions. Detector-free arrival predictions describe a different evolution.

The [scientific guide](docs/SCIENCE.md) explains these distinctions, the three models, and the finite-observation-window statistics, with references to the paper.

![Published comparison of spinor absorbing-boundary detection-time distributions](docs/figures/published_detection_comparison.png)

*Detection changes with transverse confinement. Spinor-ABC results for ω = 1 and 100, with L = 10 and κ = π: blue detector densities, shaded Bohmian arrivals, and orange detector-free scalar-flux comparisons. Detected fractions by t = 20 are 96% and 76%. Cropped from Fig. 12(a,b), Jozani and Tumulka, [PRR 8, 033072 (2026)](https://doi.org/10.1103/g4wn-ctbl), [CC BY 4.0](https://creativecommons.org/licenses/by/4.0/). [Figure details](docs/GALLERY.md#published-detection-time-comparison).*

## Choose a starting point

| You want to… | Open |
|---|---|
| Get a quick visual overview | [Results gallery](docs/GALLERY.md) |
| Explore Bohmian trajectories | [Selected 3D paths](docs/GALLERY.md#historical-3d-bohmian-trajectories), [trajectory archive guide](Data/3D-results/Bohmian-Trajectories/Links-to-Simulations.md), and [guidance equations](docs/SCIENCE.md#bohmian-guidance-and-trajectories) |
| Understand the physics and numerical methods | [Scientific guide](docs/SCIENCE.md) |
| Run a small example on a laptop | [Reproduction guide](REPRODUCING.md) and [portable 1D demo](examples/run_1d.py) |
| Inspect the original implementation | [Original 1D solver](1D/PythonScripts/1DSolver+PostPprocessing.py) and [script guide](1D/PythonScripts/README.md) |
| Browse the 3D results and run parameters | [3D output index](Data/3D-results/ReadMe.md) |
| Check exactly what is available | [Project scope and availability](PROJECT_SCOPE.md) |
| Cite the work | [Citation metadata](CITATION.cff) and [paper information](Paper/ReadMe.md) |

## Run a CPU example

With Git and Python 3.12 (the tested version), start in a terminal on macOS or Linux:

```bash
git clone https://github.com/jloOop/Numerical--SchrodingerEquation-and-BohmianTrajectories.git
cd Numerical--SchrodingerEquation-and-BohmianTrajectories
python -m venv .venv
source .venv/bin/activate
python -m pip install -r requirements.txt
python examples/run_1d.py --output build/1d-demo
```

If you already have a checkout, start from its root and skip the first two commands. If your Python 3.12 command is `python3`, use that in place of `python`. Windows PowerShell commands are in the [reproduction guide](REPRODUCING.md#portable-cpu-demonstration).

The demo writes figures, numerical arrays, and run metadata to the chosen output folder. It uses the original 1D Crank–Nicolson boundary stencil with a smaller, explicitly documented setup. It illustrates the numerical workflow; the paper's full 3D calculations require their separate production code and inputs.

The historical solver remains at its original path. See [REPRODUCING.md](REPRODUCING.md) for its settings, dependencies, output-path configuration, and the relationship between the example and published calculations.

## Repository guide

| Location | Contents |
|---|---|
| [1D/](1D/README.md) | Original CPU solver and existing trajectory plots and animations. |
| [examples/](examples/run_1d.py) | Portable, configurable 1D demonstration. |
| [Data/](Data/ReadMe.md) | 3D archive catalog, case information, download sizes, and checksums. |
| [Python_Scripts/](Python_Scripts/ReadMe.md) | Availability and interface notes for the historical 3D solver and loader. |
| [Paper/](Paper/ReadMe.md) | Bibliographic information and the preserved manuscript PDF. |
| [docs/](docs/SCIENCE.md) | Scientific guide and illustrated results gallery. |

## Citation and related research

Please cite the [published article](https://doi.org/10.1103/g4wn-ctbl) when using its scientific results, and identify the repository commit and archive used for computational material. GitHub's **Cite this repository** entry is supplied by [CITATION.cff](CITATION.cff). [Reuse information](LICENSE_NOTICE.md) distinguishes the article's license from the repository software.

The later [spin–momentum filtering study](https://github.com/jloOop/Spin-Momentum-Filtering) and [open-system extension](https://github.com/jloOop/Spin-Momentum-Filtering-Open-Quantum-System) are separate projects. This repository documents the Jozani–Tumulka detection-time paper and its associated examples and visual results.
