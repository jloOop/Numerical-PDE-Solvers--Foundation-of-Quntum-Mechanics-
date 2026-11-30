# One-dimensional simulations

Explore absorbing-boundary propagation and Bohmian trajectories on a CPU. This
folder contains the original solver and its saved illustrations; a separate
portable demonstration provides a short starting point.

| Goal | Open |
|---|---|
| Run a small example | [Portable CPU demo](../examples/run_1d.py) |
| Inspect the original numerical code | [Preserved solver](PythonScripts/1DSolver%2BPostPprocessing.py) |
| Understand parameters and output | [Script guide](PythonScripts/README.md) |
| View saved illustrations | [Gaussian evolution](Outputs/1DEvolution_GaussianWavePacket.gif), [plane-wave evolution](Outputs/1DEvolution_PlaneWave.gif) |
| Inspect trajectory plots | [Gaussian packet](Outputs/Trajectries_GaussianWavePacket.png), [plane wave](Outputs/Tajectories_PlaneWave.png) |

## Run the portable example

From the repository root:

```bash
python -m pip install -r requirements.txt
python examples/run_1d.py --output build/1d-demo
```

The command writes `overview.png`, `diagnostics.csv`, `snapshots.npz`, and
`parameters.json`. It uses a normalized Gaussian packet and a small grid, runs
without a display or GPU, and records the parameters and installed package
versions. For a plane-wave preparation:

```bash
python examples/run_1d.py --initial-state plane --output build/1d-plane
```

The demo adapts the original Crank–Nicolson stencil, sparse LU solve, and
trajectory update. Both interval endpoints absorb probability. The displayed
tracers are deterministic illustrative samples; their small number is not used
to estimate a detection-time distribution.

The archived images belong to earlier runs. The demo's smaller defaults do not
recreate those images or the paper's three-dimensional calculations. See the
[script guide](PythonScripts/README.md) for the original settings, the inherited
endpoint convention, and the precise verification scope.
