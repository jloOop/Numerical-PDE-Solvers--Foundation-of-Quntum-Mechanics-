# 1D solver and portable demonstration

## Preserved original

[`1DSolver+PostPprocessing.py`](1DSolver%2BPostPprocessing.py) is the original
combined solver, trajectory integrator, plotting script, and GIF exporter. Its
source and historical filename are retained unchanged.

The script evolves a one-dimensional free Schrödinger wave function using
Crank–Nicolson finite differences and a sparse LU factorization of the fixed
left-hand matrix. Absorbing Robin endpoint rows occur at **both** ends of the
grid. In units with $\hbar=m=1$, the trajectory velocity is
$v=\operatorname{Im}(\partial_z\psi/\psi)$, with central differences in the
interior, one-sided endpoint derivatives, linear interpolation, and an explicit
Euler position update. This is a scalar 1D example; its trajectory integrator
differs from the RK2 method described for the paper's 3D calculations.

### Original settings

| Setting | Value in the preserved source |
|---|---|
| Grid points `N` | 2,000 |
| Nominal interval length `L` | 400 |
| Spatial step `dz` | 0.2 |
| Time step `dt` | 0.001 |
| Final time `T` | 600; 600,000 steps |
| Absorber parameter `k` | 1; plays the role of $\kappa$ |
| Longitudinal momentum `p_z` | 1 |
| Active initial state | Plane wave $\exp(i p_z z)$ |
| Initial tracer positions | Ten evenly spaced interior positions |
| Commented Gaussian alternative | Center 200, probability-density width $\sigma=5$ |
| Saved snapshot interval | 0.2 |
| Output | Trajectory PNG and density/trajectory GIF |

The original plane wave is not normalized: its rectangular finite-grid norm is
`L`. Its evenly spaced tracers illustrate the velocity field. The commented
Gaussian branch instead proposes random positions. The two saved trajectory
images should therefore be read as illustrations, with their run settings
checked separately before quantitative use.

The script contains a historical absolute output directory and interactive
`plt.show()` calls. To run that full historical workflow, work on a local copy,
set `output_directory` to a suitable folder, and choose the intended initial
state. It requires NumPy, SciPy, Matplotlib, Numba, and Pillow. Its defaults are
substantially larger than the introductory demo below.

## Portable CPU entry point

[`examples/run_1d.py`](../../examples/run_1d.py) is a separate, clearly labeled
adaptation. It preserves the original discrete propagation matrix, RHS stencil,
velocity interpolation, and Euler tracer update while providing:

- Command-line parameters and a relative output directory.
- A normalized launch state and deterministic tracer positions.
- Headless plotting and compact numerical output.
- Discrete probability-balance diagnostics and saved environment metadata.

From the repository root:

```bash
python -m pip install -r requirements.txt
python examples/run_1d.py --output build/1d-demo
python examples/run_1d.py --help
```

| Demo setting | Default |
|---|---|
| Preparation | Gaussian |
| Grid / length | 400 points / 40 |
| Time step / final time | 0.01 / 40 |
| $\kappa$ / momentum | 1 / 1 |
| Gaussian center / width | `L/4` / 1.5 |
| Illustrative trajectories | 10 deterministic density quantiles |

The Gaussian amplitude is proportional to
$\exp[-(z-z_0)^2/(4\sigma^2)]\exp(i p_z z)$ and is normalized on the actual
discrete grid. The plane-wave option also receives finite-grid normalization.
These are explicit adaptations for the demo, not changes to the historical
source or claims to reproduce the archived images.

### Output files

| File | Contents |
|---|---|
| `overview.png` | Initial/final density, probability accounting, density evolution, illustrative trajectories |
| `diagnostics.csv` | Time, surviving norm, accumulated endpoint loss, balance residual at every step |
| `snapshots.npz` | Grid, full diagnostics, sampled densities/tracers/active masks, and final wave function |
| `parameters.json` | Parameters, grid endpoint, normalization, tracer convention, package versions, diagnostic summaries |

The tracer samples are chosen deterministically for visual coverage. They are
not an independent random sample from the Born distribution, and no arrival-time
histogram is inferred from them. Trajectories are hidden in the plot after their
exit flag is set; the saved array retains their last numerical positions.

### Endpoint and accounting conventions

Both implementations use `dz=L/N` and store `z=0,...,L-dz`; the rightmost wave
function value is at `L-dz`. The historical tracer rule deactivates a particle
when `Q<0` or `Q>L`, so interpolation extrapolates over the final grid cell. The
demo retains this convention to make the source relationship explicit. Treat
these trajectories as illustrations; a boundary-location and time-step study
would be needed for accurate first-exit statistics.

For the represented state, the demo uses the rectangular norm

```math
S_n=\Delta z\sum_j |\psi_j^n|^2.
```

For this particular Crank–Nicolson stencil, the exact discrete balance is

```math
S_n-S_{n+1}=\Delta t\,\kappa
\left(\left|\frac{\psi_0^{n+1}+\psi_0^n}{2}\right|^2
+\left|\frac{\psi_{N-1}^{n+1}+\psi_{N-1}^n}{2}\right|^2\right).
```

`cumulative_endpoint_loss` sums this nonnegative quantity at both endpoints.
The reported residual is `S + cumulative_endpoint_loss - S_initial`. This
finite-grid identity checks numerical accounting; it is not a convergence
certificate for the continuum model or the published 3D results.

### Verification scope

The portable implementation was compared with the preserved source's matrix
and RHS for 300 time steps. Additional runs checked normalized initial data,
nonincreasing survival for positive $\kappa$, norm conservation at $\kappa=0$,
and the discrete midpoint-loss balance above. The published parameter sweeps
and the archived GIFs were not regenerated in these checks.
