"""Helpers for the AdEx mean-field model card (content/model-zoo/cards/adex-mean-field.md).

Single-node simulations of TVB's ``ZerlautAdaptationFirstOrder`` model and the
nullclines of its fast-slow structure: the excitatory firing rate nu_e and the
excitatory adaptation current W_e, with the inhibitory rate at its steady state.
"""
from __future__ import annotations

import copy

import matplotlib.pyplot as plt
import numpy as np
from scipy.optimize import brentq
from tvb.simulator.lab import connectivity, coupling, integrators, monitors, noise, simulator

# Noise of di Volo et al. (2019): drive + sigma * xi(t), sigma = 10.5, with xi an
# Ornstein-Uhlenbeck process (tau_OU = 5 ms) driven by a unit Wiener process in
# SI units (s, Hz). In TVB units (ms, kHz) and with TVB's default
# weight_noise = 10.5, this is additive noise on ou_drift with nsig = 5e-10.
DI_VOLO_NSIG = 5e-10

_ZERO = np.array([0.0])


def _p(model, name: str) -> float:
    return float(np.asarray(getattr(model, name)).ravel()[0])


def simulate_node(model, duration: float, transient: float = 0.0, nsig: float = DI_VOLO_NSIG,
                  seed: int = 0, initial: dict | None = None):
    """Simulate one isolated node for ``duration`` ms, discarding the first ``transient`` ms.

    Returns time (s) and nu_e, nu_i (Hz), W_e (pA).

    The model is copied, so its parameters keep their shapes for ``nullclines``.
    """
    model = copy.deepcopy(model)
    model.variables_of_interest = ("E", "I", "W_e")
    for name, value in (initial or {}).items():
        model.state_variable_range[name] = np.array([value, value])
    node = connectivity.Connectivity(
        weights=np.zeros((1, 1)), tract_lengths=np.zeros((1, 1)),
        region_labels=np.array(["node"]), centres=np.zeros((1, 3)), speed=np.array([1.0]),
    )
    n_vars = len(model.state_variables)
    sigma = np.zeros(n_vars)
    sigma[model.state_variables.index("ou_drift")] = nsig
    sim = simulator.Simulator(
        model=model, connectivity=node, coupling=coupling.Linear(),
        integrator=integrators.HeunStochastic(dt=0.1, noise=noise.Additive(nsig=sigma, noise_seed=seed)),
        monitors=[monitors.TemporalAverage(period=1.0)], simulation_length=duration,
    ).configure()
    (t, y), = sim.run()
    keep = t >= transient
    t, y = t[keep], y[keep, :, 0, 0]
    return t / 1e3, 1e3 * y[:, 0], 1e3 * y[:, 1], y[:, 2]


def _nu_i_steady(model, nu_e: float) -> float:
    """Inhibitory rate (kHz) at which the inhibitory equation is at rest, for a given nu_e (kHz)."""
    drive = np.asarray(model.external_input_in_ex).ravel()[:1]
    f = lambda nu_i: model.TF_inhibitory(np.array([nu_e]), np.array([nu_i]), drive, _ZERO, _ZERO)[0] - nu_i
    return brentq(f, 0.0, 0.5)


def nullclines(model, nu_e_hz: np.ndarray, w_range=(-100.0, 200.0)):
    """W_e values (pA) of the nu_e nullcline and of the W_e nullcline, with nu_i at steady state.

    The nu_e nullcline is where the excitatory rate is at rest; it is only searched
    for within ``w_range``, where the fitted transfer function is reliable.
    """
    drive = np.asarray(model.external_input_ex_ex).ravel()[:1]
    a, b = _p(model, "a_e"), _p(model, "b_e")
    tau_w, E_L = _p(model, "tau_w_e"), _p(model, "E_L_e")
    w_grid = np.linspace(*w_range, 301)
    w_rate, w_adapt = [], []
    for nu_hz in nu_e_hz:
        nu_e = nu_hz / 1e3
        nu_i = _nu_i_steady(model, nu_e)
        args = (np.array([nu_e]), np.array([nu_i]), drive, _ZERO)
        g = lambda W: model.TF_excitatory(*args, np.array([W]))[0] - nu_e
        vals = np.array([g(W) for W in w_grid])
        k = np.flatnonzero(np.sign(vals[:-1]) != np.sign(vals[1:]))
        w_rate.append(brentq(g, w_grid[k[0]], w_grid[k[0] + 1]) if k.size else np.nan)
        # W_e nullcline: W = tau_w*b*nu_e + a*(mu_V(W) - E_L), with mu_V linear in W.
        fluct = lambda W: model.get_fluct_regime_vars(
            np.array([nu_e]), np.array([nu_i]), drive, _ZERO, np.array([W]),
            model.Q_e, model.tau_e, model.E_e, model.Q_i, model.tau_i, model.E_i,
            model.g_L, model.C_m, model.E_L_e, model.N_tot, model.p_connect_e,
            model.p_connect_i, model.g, model.K_ext_e, model.K_ext_i)[0][0]
        mu0, slope = fluct(0.0), fluct(0.0) - fluct(1.0)
        w_adapt.append((tau_w * b * nu_e + a * (mu0 - E_L)) / (1.0 + a * slope))
    return np.array(w_rate), np.array(w_adapt)


def plot_regime(model, t, nu_e, nu_i, W_e, title: str, nu_lim=(0.01, 100.0), w_lim=(-20.0, 120.0),
                t_window=None):
    """Phase plane (nu_e, W_e) with nullclines and the simulated trajectory, plus time series."""
    nu_grid = np.geomspace(*nu_lim, 200)
    w_rate, w_adapt = nullclines(model, nu_grid)
    fig, (ax_pp, ax_ts) = plt.subplots(1, 2, figsize=(10, 3.6), gridspec_kw=dict(width_ratios=[1, 1.5]))
    ax_pp.plot(np.clip(nu_e, nu_lim[0], None), W_e, color="0.65", lw=0.5, label="trajectory")
    ax_pp.plot(nu_grid, w_rate, "k", lw=1.6, label=r"$\nu_e$ nullcline")
    ax_pp.plot(nu_grid, w_adapt, "C1", lw=1.6, label=r"$W_e$ nullcline")
    ax_pp.set(xscale="log", xlim=nu_lim, ylim=w_lim, xlabel=r"$\nu_e$ (Hz)", ylabel=r"$W_e$ (pA)")
    ax_pp.legend(fontsize=8, loc="best")
    keep = np.ones_like(t, dtype=bool) if t_window is None else (t >= t_window[0]) & (t <= t_window[1])
    ax_ts.plot(t[keep], nu_e[keep], "C0", lw=0.7, label=r"$\nu_e$")
    ax_ts.plot(t[keep], nu_i[keep], "C3", lw=0.7, label=r"$\nu_i$")
    ax_ts.set(xlabel="time (s)", ylabel="firing rate (Hz)")
    ax_ts.legend(fontsize=8, loc="upper left")
    ax_w = ax_ts.twinx()
    ax_w.plot(t[keep], W_e[keep], "C1", lw=0.9)
    ax_w.set(ylim=w_lim)
    ax_w.set_ylabel(r"$W_e$ (pA)", color="C1")
    fig.suptitle(title, fontsize=10)
    fig.tight_layout()
    return fig
