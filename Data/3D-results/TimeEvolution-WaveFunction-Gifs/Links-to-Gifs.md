# Wavefunction evolution: animation downloads

[Animation guide](ReadMe.md) · [Exact parameters and filenames](cases.csv) · [Release checksums](../../release_assets.csv) · [Published paper](https://doi.org/10.1103/g4wn-ctbl)

These ZIPs contain archived probability-density animations, diagnostic PNG plots, and text run logs for a particle in a harmonic waveguide. **All eight archives have been inspected.** They contain no solver scripts or raw wavefunction arrays. Downloads use the fixed release tag `v1.0-3D-paper`.

The table uses numerical log headers, in the paper's simulation units. $T$ is the configured final time; it is not a statement that every GIF has a frame exactly at that time. Sizes are decimal megabytes (MB).

| Download | Size | Boundary label | $L_z$ | $\omega$ | $\theta$ | $\Delta t$ | $T$ | GIF / PNG |
|---|---:|---|---:|---:|---|---:|---:|---:|
| [01.zip](https://github.com/jloOop/Numerical--SchrodingerEquation-and-BohmianTrajectories/releases/download/v1.0-3D-paper/01.zip) | 64.0 MB | Spinor ABC | 10 | 1 | 0 | 0.0005 | 25 | 3 / 3 |
| [02.zip](https://github.com/jloOop/Numerical--SchrodingerEquation-and-BohmianTrajectories/releases/download/v1.0-3D-paper/02.zip) | 284.8 MB | Spinor ABC | 10 | 1 | $\pi/3$ | 0.001 | 20 | 6 / 2 |
| [03.zip](https://github.com/jloOop/Numerical--SchrodingerEquation-and-BohmianTrajectories/releases/download/v1.0-3D-paper/03.zip) | 64.9 MB | Spinor ABC | 10 | 1 | $\pi/2$ | 0.0002 | 25* | 3 / 2 |
| [04.zip](https://github.com/jloOop/Numerical--SchrodingerEquation-and-BohmianTrajectories/releases/download/v1.0-3D-paper/04.zip) | 91.3 MB | Spinor ABC | 10 | 200 | 0 | 0.0003 | 25 | 4 / 2 |
| [05.zip](https://github.com/jloOop/Numerical--SchrodingerEquation-and-BohmianTrajectories/releases/download/v1.0-3D-paper/05.zip) | 58.5 MB | Spinor ABC | 10 | 200 | $\pi/3$ | 0.0001 | 20 | 3 / 2 |
| [06.zip](https://github.com/jloOop/Numerical--SchrodingerEquation-and-BohmianTrajectories/releases/download/v1.0-3D-paper/06.zip) | 87.6 MB | Spinor ABC | 10 | 200 | $\pi/2$ | 0.0003 | 25 | 4 / 2 |
| [07.zip](https://github.com/jloOop/Numerical--SchrodingerEquation-and-BohmianTrajectories/releases/download/v1.0-3D-paper/07.zip) | 189.3 MB | Scalar ABC label† | 100 | 1 | 0 | 0.001 | 80 | 3 / 2 |
| [08.zip](https://github.com/jloOop/Numerical--SchrodingerEquation-and-BohmianTrajectories/releases/download/v1.0-3D-paper/08.zip) | 631.4 MB | Spinor ABC; higher-frame output | 10 | 200 | $\pi/3$ | 0.0001 | 20 | 2 / 2 |

Every archive contains one run log. Its filename is `std-out.txt` in `02.zip` and `stdout.txt` in the other archives. [cases.csv](cases.csv) records the exact enclosing folder, all GIF filenames, grid, transverse size, and boundary parameter.

## What to open

| File type | Purpose |
|---|---|
| `midplanes.gif` / `midplane.gif` | Time evolution on coordinate-plane slices. |
| `isosurf*.gif` | Three-dimensional density isosurfaces. |
| `contour*.gif` | A contour view of the simulated density. |
| `scatter.gif` | An additional spatial visualization in `02.zip` and `04.zip`. |
| `total_probability_vs_time.png` | Recorded probability remaining in the computational domain. |
| `probability_loss_rate*.png`, `Prob_loss_vs_theory.png` | Probability-loss diagnostics; read the figure's own labels for the compared quantities. |

`02.zip` also includes a `HighFrame/` subdirectory. `06.zip` includes `Normalized_midplanes.gif`; a normalized visualization should not be read as the absolute probability remaining. `08.zip` contains the higher-frame files `midplane.gif` and `isosurf-8.gif`; its log is byte-identical to the log in `05.zip`.

## Parameter and provenance notes

\* **03.zip:** the log declares `T_final = 25`, but its final progress line is at `t = 24.98` and it has no completion message. The archive contains the listed visualizations; completion at the configured horizon is not established by this log.

† **07.zip:** the original web catalog called this a spinor-ABC run. Its archived folder and `out_dir` lack the `+C` marker used elsewhere for spinor ABC, so it is catalogued here as **scalar-labelled**, with this discrepancy made explicit. The log records `k_bc = 3.296908309475615`, not $\pi$. The actual boundary operator cannot be independently checked without its producing script. This archive also uses `Nz = 1000`; it is not the same discretization as trajectory case `01`, which uses `Nz = 2000` and `k_bc = pi`.

All other animation logs record `k_bc = pi`. `04.zip` and `06.zip` record `Lx = Ly = 0.72`, despite different suffixes in some folder/output names. The table and CSV follow the numeric log fields. Boundary labels for the remaining files follow the archived `+C` convention; descriptions of Dirichlet side/lower walls and an absorbing upper detector refer to the documented model, rather than an independent re-execution of these runs.

The literal preparation mask in these logs is `0 < z < 1`; a nearby comment referring to a center near `14.5` is stale. Read the paper for the complete initial state. These are historical visualization outputs, not a substitute for the paper's methods or convergence results.

All archives were downloaded on **30 November 2026**, their file inventories and logs were inspected, and their SHA-256 values matched the release digests. Exact byte counts and hashes are in [release_assets.csv](../../release_assets.csv). File counts exclude directory entries and macOS metadata. Original archives and output bytes are preserved.
