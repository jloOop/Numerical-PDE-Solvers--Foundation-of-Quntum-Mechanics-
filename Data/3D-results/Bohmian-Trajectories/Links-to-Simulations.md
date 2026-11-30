# Bohmian trajectory gallery

[Download the trajectory archive — 58.2 MB](https://github.com/jloOop/Numerical--SchrodingerEquation-and-BohmianTrajectories/releases/download/v1.0-3D-paper/Bohmian_Trajectories_4D.zip) · [Exact case inventory](cases.csv) · [Release checksums](../../release_assets.csv) · [Published paper](https://doi.org/10.1103/g4wn-ctbl)

The archive illustrates **three-dimensional Bohmian trajectories evolving in time**. Its 18 numbered case directories contain **17 populated cases, 128 PNG figures, and 18 text logs**; case `02` is empty. A separate root `ReadMe.txt` is also included. The figures include selected trajectories, coordinate projections, longitudinal position versus time, and arrival/distribution comparisons.

**Available contents:** rendered figures and run logs. The ZIP does **not** include solver scripts, plotting scripts, or raw trajectory arrays (`.npy`/`.npz`). Its historical `ReadMe.txt` describes a broader collection than is present in this release. Use the current inventory below when deciding what to download.

## Choose a case

Case numbers are the original archive directory prefixes. The full, exact folder names, numerical grids, transverse sizes, and log filenames are recorded in [cases.csv](cases.csv). All quantities use the paper's simulation units. `T` is the configured observation horizon.

| Case | Boundary label | $L_z$ | $\omega$ | $\theta$ | $\Delta t$ | $T$ | PNG figures |
|---|---|---:|---:|---|---:|---:|---:|
| 01 | Scalar ABC | 100 | 1 | 0 | 0.001 | 80 | 4 |
| 02 | Scalar ABC — empty folder | — | — | — | — | — | 0 |
| 03 | Spinor ABC | 100 | 100 | $\pi/2$ | 0.0002 | 80 | 12 |
| 04 | Scalar ABC | 100 | 500 | $\pi/2$ | 0.0001 | 80 | 17 |
| 05 | Spinor ABC | 100 | 500 | $\pi/2$ | 0.0002 | 80 | 6 |
| 06 | Spinor ABC | 100 | 500 | $\pi/3$ | 0.0001 | 80 | 4 |
| 07 | Spinor ABC | 100 | 500 | $\pi/2$ | 0.0001 | 80 | 15 |
| 08 | Spinor ABC | 10 | 1 | $\pi/3$ | 0.001 | 20 | 4 |
| 09 | Scalar ABC | 10 | 100 | $\pi/2$ | 0.0007 | 14 | 8 |
| 10 | Spinor ABC | 10 | 100 | 0 | 0.0005 | 20 | 5 |
| 11 | Spinor ABC | 10 | 100 | $\pi/3$ | 0.0005 | 20 | 13 |
| 12 | Spinor ABC | 10 | 100 | $\pi/2$ | 0.0005 | 20 | 4 |
| 13 | Spinor ABC | 10 | 100 | $\pi/2$ | 0.0001 | 20 | 7 |
| 14 | Spinor ABC | 10 | 100 | $\pi/6$ | 0.0005 | 20 | 7 |
| 15 | Spinor ABC | 10 | 300 | 0 | 0.0002 | 20 | 4 |
| 16 | Scalar ABC | 10 | 500 | $\pi/2$ | 0.00015 | 8 | 4 |
| 17 | Scalar ABC | 10 | 500 | $\pi/2$ | 0.0001 | 10 | 10 |
| 18 | Spinor ABC | 10 | 500 | 0 | 0.0001 | 20 | 4 |

“Scalar” describes the boundary condition; it does not imply that the simulated particle has no spin. Model labels follow the archive's documented convention: `+C` denotes the spinor absorbing boundary condition, and its absence denotes the scalar condition. These labels cannot independently establish which operator was executed because the producing solver is absent from the ZIP.

## How to read the figures

Open a case's `traj_sel_3D*.png` for a spatial view, `traj_sel_projection*.png` for coordinate projections, or `sample_traj_z_vs_t*.png` to follow longitudinal motion. Some figures retain names such as `Figure 1.png`; the table counts every PNG, including these additional views.

A selected trajectory illustrates the dynamics of that realization. **Its first crossing time and the detector's click distribution are distinct quantities in general.** The paper explains when they agree and how detector statistics are obtained from probability loss or the appropriate boundary flux. Figures named `combined_arrival*.png` should be read as comparisons of their labeled quantities, with the finite observation interval retained.

## Provenance and numerical details

- The parameter table transcribes explicit numerical log headers. Several historical `out_dir` strings retain different `L` or `Lx` values; use the numerical fields, with the differences recorded in [cases.csv](cases.csv).
- The logs record `k_bc = pi` for every populated trajectory case and use `float32`/`complex64`. Grid sizes and time steps vary between cases, so similarly named folders are not interchangeable runs.
- Case `09` contains byte-identical `stdout-2.txt` and `stdout-3.txt`. Other logs are named `stdout.txt`, `stdout-3.txt`, or `stdout-5.txt` as listed in the CSV.
- The literal preparation mask in the logs is `0 < z < 1`; the accompanying comment about a center near `14.5` is stale. The full preparation and trajectory method should be taken from the paper and the relevant source script when available.
- The logs include trajectory capping diagnostics. The release does not provide the raw trajectories, sampling seeds, or a complete figure-to-run regeneration recipe. Representative convergence tests in the paper do not constitute a new validation of every archived image.

The ZIP was downloaded and its SHA-256 verified against the GitHub release digest on **30 November 2026**. File counts exclude directory entries and macOS metadata. The archive itself is preserved unchanged.
