# 3D source availability and interface notes

[Repository overview](../README.md) · [Published methods](../docs/SCIENCE.md) · [Reproduction guide](../REPRODUCING.md) · [3D outputs](../Data/3D-results/ReadMe.md)

## Available code

The runnable source in this checkout is the [original 1D solver](../1D/PythonScripts/1DSolver+PostPprocessing.py) and the separate [portable CPU example](../examples/run_1d.py).

Earlier documentation in this folder described `solver_3D_spinor.py` and `plot_selected_trajs.py`. Neither file is present in the current Git tree or the nine inspected release archives. Those archives contain rendered visualizations and text records. The notes below preserve the documented 3D interface for locating the original production files; they are not installation instructions for files supplied here.

## Documented 3D solver

The historical `solver_3D_spinor.py` description specifies a Cartesian two-component Schrödinger calculation with a harmonic transverse potential, Dirichlet side walls, a spinor absorbing roof, Crank–Nicolson time stepping, and sparse GPU solves through CuPy/GMRES. It also describes Bohmian propagation and first-hit tracking.

Documented outputs include coordinate grids, `constants.npz`, `rho_prob_t*.npy` density snapshots, `prob_times.npy`, `total_probs.npy`, parameter logs, and trajectory records. The publication gives the final numerical method, including its trajectory integration and safeguards; see [SCIENCE.md](../docs/SCIENCE.md#numerical-approach-and-validation).

## Documented trajectory loader

The historical `plot_selected_trajs.py` description names three input layouts:

| Layout | Trajectory array and shape | Time and index information |
|---|---|---|
| Selected trajectories | `bohmian_traj_selected.npy`, `(Nsteps, K_sel, 3)` | `bohm_times.npy`, `traj_indices.npy` |
| Older subset | `traj_subset.npy`, `(Nsnap, K0, 3)` | `traj_subset_times.npy`, `traj_subset_idx.npy` |
| Full ensemble | `bohmian_traj.npy`, `(Nsteps, M_part, 3)` | `bohm_times.npy` |

Optional arrival records are `bohm_arrived_mask_selected.npy` and `bohm_t_hit_selected.npy`, or their full-ensemble counterparts `bohm_arrived_mask.npy` and `bohm_t_hit.npy`. The documented mapping uses the saved index arrays to associate selected paths with the full ensemble. The numerical detector plane is reconstructed from `constants.npz` as `z_det = Lz - hz`.

The described options were `--K`, `--mode`, and `--seed`, with selection modes `random`, `arrived`, `unarrived`, `earliest`, `latest`, and `spread`. The described outputs were:

| Output | Purpose |
|---|---|
| `traj_sel_3D.png` | Selected paths in the 3D domain |
| `traj_sel_projections.png` | XY, XZ, and YZ projections |
| `traj_sel_z_vs_t.png` | Longitudinal position versus time |
| `traj_sel_t_hit_hist.png` | First-hit histogram for the chosen trajectories |

A histogram from a selected subset is not automatically an unbiased estimate of the full ensemble's detection law. The current and boundary model must also match the intended click/arrival interpretation.

## Completing a 3D reproduction package

The production scripts, matching run configurations, required numerical arrays, and figure-generation commands are needed to turn these interface notes into a complete reproduction route. For the relevant historical files, contact [the repository maintainer](https://github.com/jloOop). Existing published methods and archived images remain accessible through the links above.
