# Project scope and availability

This repository accompanies Alireza Jozani and Roderich Tumulka, [*Physical Review Research* **8**, 033072 (2026)](https://doi.org/10.1103/g4wn-ctbl). It collects a runnable 1D example and selected visual records of the 3D research. The [scientific guide](docs/SCIENCE.md) describes the paper; [REPRODUCING.md](REPRODUCING.md) describes what can be run from this checkout.

## What is available

| Material | Location | What a reader can do |
|---|---|---|
| Original 1D simulation and plotting script | [1D/PythonScripts/](1D/PythonScripts/README.md) | Inspect and run the historical code after configuring its local output path. |
| Portable 1D example | [examples/run_1d.py](examples/run_1d.py) | Run a small CPU calculation and inspect numerical arrays, figures, and diagnostics. |
| Existing 1D visual results | [1D/Outputs/](1D/Outputs/README.md) | View plane-wave and Gaussian-packet animations and trajectory plots. |
| Selected 3D visual records | [Data/3D-results/](Data/3D-results/ReadMe.md) | Download indexed release archives and consult their run logs. |
| Published methods and convergence results | [Paper information](Paper/ReadMe.md) | Follow the full model definitions and representative refinement comparisons in the article. |
| Historical 3D source interfaces | [Python_Scripts/ReadMe.md](Python_Scripts/ReadMe.md) | Understand the documented solver/loader interface and the source availability gap. |

The current Git tree contains neither `solver_3D_spinor.py` nor `plot_selected_trajs.py`. Their names appeared in earlier documentation, but they are not runnable entry points in this checkout. The [release catalog](Data/ReadMe.md) states what is actually bundled in the downloadable archives. Complete regeneration of the paper's 3D figures requires the corresponding generating sources, configurations, and numerical data.

## Relationship between the examples and the paper

The published 3D study uses a harmonic transverse guide, a longitudinal sine preparation, and model-specific detector conditions. Its GPU sparse solves and RK2 trajectory integration are described in the article. The original public 1D script uses SciPy sparse LU, a plane wave by default, and an Euler trajectory update. The new CPU example preserves that 1D discretization and makes its configuration and outputs portable.

These implementations serve different purposes. A successful CPU example establishes that the example runs and satisfies its stated numerical checks; it does not reproduce or independently validate the historical 3D calculations.

## Interpretation of the results

- **Click-time distributions** depend on the specified detector model. For an absorbing potential, detection occurs within a volume; for an absorbing boundary, it occurs at a surface.
- **Bohmian first arrivals** depend on the current used and on whether the detector is present. Under a scalar boundary applied to a spinor, Pauli-current first arrivals need not equal detector clicks.
- **Finite-window averages** in the paper include trials undetected at the observation deadline. The restricted mean is not the conditional mean of the detected sample or the full infinite-time mean.
- **Convergence evidence** in the publication consists of representative grid/time refinements and trajectory comparisons. Reported differences between runs are not absolute error bounds for every parameter choice.

See [SCIENCE.md](docs/SCIENCE.md) for equations and paper references.

## Provenance and preservation

The documentation refresh preserves the original 1D solver, manuscript PDF, existing media, release tag, and download filenames. The original solver has Git blob SHA `a179bec23ea566e2b5babb4d5b4e887d3df00cbd`; its contents have not been replaced by the portable example.

Public claims are grounded in the published article, repository source, and archived outputs. Private research correspondence is not distributed here. The later detector-only spin–momentum analysis and the environmental extension have their own repositories and should be cited separately.
