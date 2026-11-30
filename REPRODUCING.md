# Running the examples and inspecting the results

[Overview](README.md) · [Scientific guide](docs/SCIENCE.md) · [Availability](PROJECT_SCOPE.md)

## Choose the workflow

| Goal | Requirements | Entry point |
|---|---|---|
| Browse selected results | A web browser | [Gallery](docs/GALLERY.md) |
| Run a small, documented calculation | Python and CPU dependencies | [Portable 1D example](examples/run_1d.py) |
| Run the original 1D script | CPU dependencies, a configured output path, and a suitable plotting backend | [Historical script guide](1D/PythonScripts/README.md) |
| Inspect historical 3D outputs | ZIP extraction and an image/GIF viewer | [Release archive index](Data/ReadMe.md) |
| Regenerate the published 3D calculations | Matching production sources, configurations, numerical data, and a suitable GPU environment | See [3D source availability](#3d-source-availability) below |

## Portable CPU demonstration

First obtain the repository with Git and enter its root directory. Skip these commands if you already have a checkout:

```bash
git clone https://github.com/jloOop/Numerical--SchrodingerEquation-and-BohmianTrajectories.git
cd Numerical--SchrodingerEquation-and-BohmianTrajectories
```

On macOS or Linux:

```bash
python -m venv .venv
source .venv/bin/activate
python -m pip install -r requirements.txt
python examples/run_1d.py --output build/1d-demo
```

On Windows PowerShell, use the environment's interpreter directly:

```powershell
python -m venv .venv
.\.venv\Scripts\python.exe -m pip install -r requirements.txt
.\.venv\Scripts\python.exe examples/run_1d.py --output build/1d-demo
```

Python **3.12** was used for the clean-environment check. Ensure `python` selects that interpreter; on systems where it is named `python3`, use that command instead. The demo itself requires NumPy, SciPy, and Matplotlib; the requirements file also includes Numba and Pillow for the historical script. For subsequent commands on Windows, continue to use `.\.venv\Scripts\python.exe` in place of `python`.

For the exact package versions used in the clean-environment check, install [requirements-tested.txt](requirements-tested.txt) instead. This is a record of the tested Python 3.12 Linux environment, not a reconstructed environment for the original paper calculations. Each run writes its actual package versions to `parameters.json`.

The default demo uses a normalized Gaussian packet, `N=400`, `L=40`, `dt=0.01`, final time `40`, and `kappa=1`. It performs 4,000 Crank–Nicolson steps. Absorption acts at both grid endpoints, and the displayed Bohmian tracers are deterministic illustrative samples.

Alternative preparation and options:

```bash
python examples/run_1d.py --initial-state plane --output build/1d-plane
python examples/run_1d.py --help
```

### Outputs

| File | Meaning |
|---|---|
| `overview.png` | Initial/final density, survival and accumulated loss, density evolution, and tracer paths. |
| `diagnostics.csv` | Time, survival, cumulative endpoint loss, and probability-balance residual at every step. |
| `snapshots.npz` | Numerical grids, diagnostics, sampled densities and trajectories, active masks, and final wave function. |
| `parameters.json` | Run settings, conventions, package versions, and diagnostic summary. |

Outputs go under `build/` by default, which is excluded from Git. Choose different `--output` folders to retain multiple runs; repeating a run in the same folder replaces its generated files.

### Reading the numerical arrays

In `snapshots.npz`, diagnostics and sampled visualizations use different time axes:

| Array key | Shape and meaning |
|---|---|
| `z` | `(N,)`: spatial grid, ending at `L-dz`. |
| `times` | `(steps + 1,)`: every time step, including the initial state. |
| `survival`, `cumulative_loss`, `balance_residual` | `(steps + 1,)`: diagnostics indexed by `times`. |
| `snapshot_times` | `(M,)`: times of the saved density and trajectory samples. |
| `density` | `(M, N)`: probability density indexed by snapshot and grid point. |
| `tracers`, `active_masks` | `(M, K)`: tracer positions and their Boolean active flags, indexed by snapshot and trajectory. |
| `psi_final` | `(N,)`: final complex wave function. |

Here `N` is the number of grid points, `M` the number of saved snapshots, and `K` the number of illustrative trajectories. Use `active_masks` when plotting paths: inactive entries retain the last numerical position and do not represent continued trajectories. Simulation units and the precise run parameters are recorded in `parameters.json`.

For example, from the repository root:

```python
import numpy as np

with np.load("build/1d-demo/snapshots.npz", allow_pickle=False) as run:
    print("Final time and survival:", run["times"][-1], run["survival"][-1])
    print("Density and tracer shapes:", run["density"].shape, run["tracers"].shape)
```

### What was checked

The demo's propagation matrix and right-hand side were compared with the preserved original implementation for 300 steps and agreed exactly in that comparison. Additional checks covered nonincreasing survival for positive `kappa`, norm conservation at `kappa=0`, and the discrete midpoint endpoint-loss identity documented in the [script guide](1D/PythonScripts/README.md#endpoint-and-accounting-conventions).

In the clean Python 3.12 environment, the default Gaussian run produced:

| Diagnostic | Value |
|---|---:|
| Initial discrete survival | 1, to numerical precision |
| Final survival at `t=40` | 0.2371264536 |
| Maximum absolute probability-balance residual | 7.8 × 10⁻¹³ |

[Saved run metadata](docs/verification/cpu_demo.json) records the precise values and dependency versions. The [gallery preview](docs/figures/cpu_demo.png) comes from that calculation. The environment also passed `python -m pip check`.

These checks establish the declared discrete accounting and the relationship to the original 1D stencil. They do not constitute continuum convergence tests or a rerun of the paper's 3D simulations. In particular, the inherited grid ends at `L-dz` while the historical tracer exit rule uses `L`; the [endpoint notes](1D/PythonScripts/README.md#endpoint-and-accounting-conventions) explain this distinction.

## Preserved historical 1D script

The original source remains at [1D/PythonScripts/1DSolver+PostPprocessing.py](1D/PythonScripts/1DSolver+PostPprocessing.py). It uses 2,000 grid points and 600,000 time steps by default, an unnormalized plane wave, interactive plotting, and a hard-coded output folder. It also contains a commented Gaussian alternative.

To explore it, first make a local working copy:

```bash
mkdir -p build
cp "1D/PythonScripts/1DSolver+PostPprocessing.py" build/historical_1d.py
```

In `build/historical_1d.py`, set `output_directory` to a suitable location, for example `build/historical-1d`, and review the initial-state block. Then run that edited copy:

```bash
python build/historical_1d.py
```

The full historical run was not executed during this documentation update. The source was preserved and its numerical propagation was compared with the new demo. The archived PNG/GIF files have no complete per-image parameter manifests, so the new demo does not claim to regenerate them exactly.

## Inspecting the 3D release archives

The [density-animation table](Data/3D-results/TimeEvolution-WaveFunction-Gifs/Links-to-Gifs.md) and [trajectory table](Data/3D-results/Bohmian-Trajectories/Links-to-Simulations.md) identify each archive, its size, and its run parameters. Download a selected ZIP using the linked asset, then unzip it to a local folder outside the tracked source tree.

All nine assets were downloaded and inspected on **30 November 2026**. Their SHA-256 checksums matched GitHub's release metadata. They contain rendered images/animations and text records; no generating `.py` files or `.npy`/`.npz` arrays were found. The trajectory collection contains 17 populated case folders and one empty historical case folder. Log and model-label qualifications are recorded in the catalogs.

For a local download, calculate its checksum and compare it with [Data/release_assets.csv](Data/release_assets.csv):

```bash
# macOS
shasum -a 256 Bohmian_Trajectories_4D.zip

# Linux
sha256sum Bohmian_Trajectories_4D.zip
```

The release tag and asset filenames are preserved. Inspect the numeric parameter fields in a run log: a historical output-directory name can contain stale values. The machine-readable case catalogs retain the source paths and note such discrepancies.

## 3D source availability

The published numerical method uses Python/CuPy, Cartesian finite differences, Crank–Nicolson time stepping, restarted GMRES, and RK2 trajectory propagation. Those method descriptions are in the article and [SCIENCE.md](docs/SCIENCE.md).

The current checkout and inspected archives do not include the historical `solver_3D_spinor.py` or `plot_selected_trajs.py`. Earlier repository prose described these files as present. The [3D source notes](Python_Scripts/ReadMe.md) now distinguish that documented interface from the available files. Installing CuPy alone therefore does not make this checkout a full 3D reproduction package.

A complete paper-reproduction release would need the actual generating source for each detector model, exact run configurations, required input/derived arrays, and a figure-to-command map. The original implementations should be added with their provenance; a newly reconstructed solver should be identified separately. For historical files or reproduction questions, contact [the repository maintainer](https://github.com/jloOop).
