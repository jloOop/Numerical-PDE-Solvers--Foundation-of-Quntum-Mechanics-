#!/usr/bin/env python3
"""Portable 1D demonstration adapted from the preserved historical solver.

The Crank–Nicolson endpoint stencil, sparse LU solve, finite-difference
velocity, linear interpolation, and Euler tracer update follow
1D/PythonScripts/1DSolver+PostPprocessing.py. This small example is not a
reconstruction of the paper's 3D simulations or the archived media.
"""

from __future__ import annotations

import argparse
import csv
import json
import platform
from pathlib import Path

import matplotlib

matplotlib.use("Agg")
import matplotlib.pyplot as plt
import numpy as np
import scipy
from scipy.sparse import diags
from scipy.sparse.linalg import splu


def build_stepper(n: int, dz: float, dt: float, kappa: float):
    """Original endpoint stencil, with the left matrix factored once."""
    r = dt / (4.0 * dz**2)
    diagonal = np.full(n, 1.0 + 2.0j * r, dtype=complex)
    diagonal[[0, -1]] = 1.0 + 1.0j * r + r * kappa * dz
    off_diagonal = np.full(n - 1, -1.0j * r, dtype=complex)
    left = diags([off_diagonal, diagonal, off_diagonal], [-1, 0, 1], format="csc")
    return splu(left), r


def compute_rhs(psi: np.ndarray, r: float, kappa: float, dz: float) -> np.ndarray:
    """Right side of the original Crank–Nicolson update."""
    rhs = np.empty_like(psi)
    rhs[1:-1] = (1.0j * r * psi[:-2] + (1.0 - 2.0j * r) * psi[1:-1]
                 + 1.0j * r * psi[2:])
    boundary = 1.0 - 1.0j * r - r * kappa * dz
    rhs[0] = boundary * psi[0] + 1.0j * r * psi[1]
    rhs[-1] = boundary * psi[-1] + 1.0j * r * psi[-2]
    return rhs


def update_tracers(q, active, psi, z, dz, dt, length):
    """Original velocity interpolation and forward-Euler trajectory update."""
    derivative = np.empty_like(psi)
    derivative[1:-1] = (psi[2:] - psi[:-2]) / (2.0 * dz)
    derivative[0] = (psi[1] - psi[0]) / dz
    derivative[-1] = (psi[-1] - psi[-2]) / dz
    for index in np.flatnonzero(active):
        cell = int(np.clip(np.searchsorted(z, q[index]) - 1, 0, len(z) - 2))
        weight = (q[index] - z[cell]) / dz
        psi_q = (1.0 - weight) * psi[cell] + weight * psi[cell + 1]
        dpsi_q = (1.0 - weight) * derivative[cell] + weight * derivative[cell + 1]
        velocity = np.imag(dpsi_q / psi_q) if abs(psi_q) > 1.0e-10 else 0.0
        q[index] += velocity * dt
        if q[index] < 0.0 or q[index] > length:
            active[index] = False


def simulate(args):
    dz = args.length / args.grid
    z = np.arange(args.grid, dtype=float) * dz
    steps = int(round(args.time / args.dt))
    psi = np.exp(1.0j * args.momentum * z)
    center = args.length / 4.0 if args.center is None else args.center
    if args.initial_state == "gaussian":
        psi *= np.exp(-(z - center)**2 / (4.0 * args.sigma**2))
    # This normalization is an explicit adaptation of the original plane-wave
    # example, whose initial finite-box norm was L rather than one.
    psi /= np.sqrt(dz * np.vdot(psi, psi).real)
    quantiles = np.arange(1, args.trajectories + 1) / (args.trajectories + 1)
    if args.initial_state == "plane":
        q = args.length * quantiles
    else:
        cdf = np.cumsum(np.abs(psi)**2) * dz
        q = np.interp(quantiles, cdf, z)
    active = np.ones(len(q), dtype=bool)
    lu, r = build_stepper(args.grid, dz, args.dt, args.kappa)

    times = np.arange(steps + 1) * args.dt
    survival = np.empty(steps + 1)
    cumulative_loss = np.zeros(steps + 1)
    survival[0] = dz * np.vdot(psi, psi).real
    snapshot_stride = max(1, int(np.ceil(steps / 200)))
    saved_times, densities, positions, active_masks = [0.0], [np.abs(psi)**2], [q.copy()], [active.copy()]

    for step in range(1, steps + 1):
        previous = psi
        psi = lu.solve(compute_rhs(previous, r, args.kappa, dz))
        midpoint = 0.5 * (previous + psi)
        # Exact CN mass-balance identity for this finite-grid stencil and its
        # rectangular norm. It counts loss at BOTH absorbing endpoints.
        loss = args.dt * args.kappa * (abs(midpoint[0])**2 + abs(midpoint[-1])**2)
        cumulative_loss[step] = cumulative_loss[step - 1] + loss
        survival[step] = dz * np.vdot(psi, psi).real
        update_tracers(q, active, psi, z, dz, args.dt, args.length)
        if step % snapshot_stride == 0 or step == steps:
            saved_times.append(times[step])
            densities.append(np.abs(psi)**2)
            positions.append(q.copy())
            active_masks.append(active.copy())

    balance = survival + cumulative_loss - survival[0]
    if not np.isfinite(survival).all() or not np.isfinite(positions).all():
        raise RuntimeError("The run produced non-finite values; inspect the chosen parameters.")
    return {"z": z, "times": times, "survival": survival, "cumulative_loss": cumulative_loss,
            "balance_residual": balance, "snapshot_times": np.asarray(saved_times),
            "density": np.asarray(densities), "tracers": np.asarray(positions),
            "active_masks": np.asarray(active_masks), "psi_final": psi}


def save_outputs(args, result):
    output = args.output
    output.mkdir(parents=True, exist_ok=True)
    np.savez_compressed(output / "snapshots.npz", **result)
    with (output / "diagnostics.csv").open("w", newline="", encoding="utf-8") as stream:
        writer = csv.writer(stream)
        writer.writerow(["time", "survival", "cumulative_endpoint_loss", "balance_residual"])
        writer.writerows(zip(result["times"], result["survival"], result["cumulative_loss"],
                            result["balance_residual"]))
    metadata = vars(args).copy()
    metadata["output"] = str(output)
    metadata["center"] = args.length / 4.0 if args.center is None else args.center
    metadata.update({
        "purpose": "Adapted CPU demonstration; not a reconstruction of paper figures",
        "source": "1D/PythonScripts/1DSolver+PostPprocessing.py",
        "units": "hbar = m = 1",
        "steps": len(result["times"]) - 1,
        "last_grid_coordinate": float(result["z"][-1]),
        "norm": "dz * sum(abs(psi)**2), normalized to one at launch",
        "tracer_initialization": "deterministic quantiles; illustrative, not random Born samples",
        "exit_rule": "same as historical script: deactivate at Q < 0 or Q > L",
        "max_abs_balance_residual": float(np.max(np.abs(result["balance_residual"]))),
        "max_survival_increase": float(max(0.0, np.max(np.diff(result["survival"])))),
        "final_survival": float(result["survival"][-1]),
        "versions": {"python": platform.python_version(), "numpy": np.__version__,
                     "scipy": scipy.__version__, "matplotlib": matplotlib.__version__},
    })
    (output / "parameters.json").write_text(json.dumps(metadata, indent=2) + "\n", encoding="utf-8")

    plt.rcParams.update({"font.size": 10, "axes.spines.top": False, "axes.spines.right": False})
    fig, axes = plt.subplots(2, 2, figsize=(11, 7), constrained_layout=True)
    z, time = result["z"], result["times"]
    axes[0, 0].plot(z, result["density"][0], label="Initial", color="#34658A")
    axes[0, 0].plot(z, result["density"][-1], label="Final", color="#B05836")
    axes[0, 0].set(xlabel="Position z", ylabel=r"$|\psi|^2$", title="Wave-packet density")
    axes[0, 0].legend()
    axes[0, 1].plot(time, result["survival"], label="Survival", color="#34658A")
    axes[0, 1].plot(time, result["cumulative_loss"], label="Both-endpoint loss", color="#B05836")
    axes[0, 1].set(xlabel="Time", ylabel="Probability", title="Discrete probability accounting")
    axes[0, 1].legend()
    axes[1, 0].pcolormesh(z, result["snapshot_times"], result["density"],
                           shading="auto", cmap="cividis", rasterized=True)
    axes[1, 0].set(xlabel="Position z", ylabel="Time", title="Density evolution")
    for index in range(args.trajectories):
        # Do not draw stationary post-exit continuations as physical paths.
        values = np.where(result["active_masks"][:, index], result["tracers"][:, index], np.nan)
        axes[1, 1].plot(result["snapshot_times"], values, linewidth=1.2)
    axes[1, 1].axhline(z[-1], color="0.5", linestyle="--", linewidth=1, label="Last grid point")
    axes[1, 1].set(xlabel="Time", ylabel="Position Q(t)", ylim=(0, args.length),
                   title="Illustrative Bohmian tracers")
    axes[1, 1].legend(fontsize=8)
    fig.suptitle("1D absorbing-boundary demonstration", fontsize=15)
    fig.savefig(output / "overview.png", dpi=160)
    plt.close(fig)
    print(f"Saved demonstration to {output.resolve()}")
    print(f"Final survival: {metadata['final_survival']:.8f}")
    print(f"Maximum discrete balance residual: {metadata['max_abs_balance_residual']:.3e}")


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--output", type=Path, default=Path("build/1d-demo"))
    parser.add_argument("--initial-state", choices=("gaussian", "plane"), default="gaussian")
    parser.add_argument("--grid", type=int, default=400, help="Number of grid points, excluding L")
    parser.add_argument("--length", type=float, default=40.0)
    parser.add_argument("--dt", type=float, default=0.01)
    parser.add_argument("--time", type=float, default=40.0)
    parser.add_argument("--kappa", type=float, default=1.0)
    parser.add_argument("--momentum", type=float, default=1.0)
    parser.add_argument("--center", type=float, default=None, help="Gaussian center; default L/4")
    parser.add_argument("--sigma", type=float, default=1.5, help="Gaussian probability-density width")
    parser.add_argument("--trajectories", type=int, default=10)
    args = parser.parse_args()
    numbers = [args.length, args.dt, args.time, args.kappa, args.momentum, args.sigma]
    if args.center is not None:
        numbers.append(args.center)
    if not np.isfinite(numbers).all():
        parser.error("Numeric parameters must be finite.")
    if args.grid < 3 or args.trajectories < 1 or min(args.length, args.dt, args.time, args.sigma) <= 0:
        parser.error("Require grid >= 3, trajectories >= 1, and positive length, dt, time, sigma.")
    if args.kappa < 0:
        parser.error("kappa must be nonnegative for an absorbing endpoint.")
    steps = round(args.time / args.dt)
    if steps < 1 or not np.isclose(steps * args.dt, args.time, rtol=1e-12, atol=1e-12):
        parser.error("time must be a positive integer multiple of dt.")
    if args.center is not None and not 0 <= args.center <= args.length * (1 - 1 / args.grid):
        parser.error("center must lie on the represented interval [0, L-dz].")
    save_outputs(args, simulate(args))


if __name__ == "__main__":
    main()
