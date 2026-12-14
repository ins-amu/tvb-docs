---
title: "Gradient-based parameter fitting"
bibliography:
  - ../../references.bib
---

# Gradient-based parameter fitting

While full Bayesian inference returns a {term}`posterior` distribution over parameters, many whole-brain modelling workflows first need a fast point or maximum *a posteriori* (MAP) estimate—especially in higher dimensions, such as spatially heterogeneous regional {term}`excitability`, sparse directed effective connectivity across hundreds of edges, or joint neural–hemodynamic parameters across multimodal recordings.

`tvb.simulator.fit` provides exact automatic differentiation and gradient-based optimisation directly inside TVB's compiled C++17 {term}`backend` (`_cpp`), with no external autodiff framework required. It accepts both classic monolithic `Simulator` objects and {term}`mosaic simulation` `NetworkSet`s.

## When to use gradient fitting

Gradient optimisation complements {term}`parameter sweep <Parameter sweep>`s and Bayesian inference rather than replacing them:

| Method | Best suited for | Typical parameter count | Uncertainty quantification |
| --- | --- | --- | --- |
| **SIMD parameter sweeps** (`CppBackend.sweep`) | Global exploration, {term}`bifurcation` maps, locating basins of attraction | 1–5 | Visual / regime boundaries |
| **Gradient fitting** (`tvb.simulator.fit`) | Fast MAP / least-squares fitting, regional heterogeneity, sparse edge deviations, warm-starting | 1–1,000+ | Point estimate (or local curvature / multi-start) |
| **Bayesian inference** (SBI, MCMC, Laplace) | Full {term}`posterior`, {term}`degeneracy <Identifiability>`, model comparison | 1–20 (or higher with HMC) | Calibrated posterior distribution |

In practice these stages combine cleanly: a coarse SIMD sweep identifies promising {term}`basin of attraction <Basin of attraction>` candidates, gradient refinement quickly locates a local optimum (tightly recovering planted parameters in noiseless synthetic tests), and Bayesian inference characterises uncertainty around the fitted regime.

## Building blocks in `tvb.simulator.fit`

Every fitting workflow assembles five components:

1. **Parameters (`FitParameter` & `available_fit_params`).** Introspect and bind scalar or per-node (`per_node=True`) model parameters, stimulus gains, coupling parameters, sparse CSR projection weights (`weights`), or {term}`conduction speed` (`cv`) with optional box bounds and log/logit transforms.
2. **Smooth differentiation through dynamics and delays.**
   - *Forward-mode `Dual` {term}`Jacobian`s* (`_cpp.ir.eval_model_jacobian`, `LinearizedMoments`) compute exact `float64` derivatives for all 30 built-in neural mass models—used for {term}`fixed point` continuation, {term}`eigenvalue` stability spectra, and fast analytical resolvent {term}`power spectral density` warm-starts.
   - *Reverse-mode discrete adjoints* propagate exact gradients through deterministic and stochastic time stepping, {term}`EEG` lead fields, and nonlinear {term}`Balloon–Windkessel model` BOLD monitors. Differentiating {term}`propagation delay`s uses $C^1$ `CubicHermite` history interpolation instead of piecewise-constant `Nearest` lookup.
3. **Differentiable targets.** Match waveforms directly with `TrajectoryTarget` (for evoked responses or multimodal time series), or match stationary and dynamic summary observables—{term}`functional connectivity`, {term}`functional connectivity dynamics`, and Welch {term}`power spectral density`—with `FeatureTarget` for stochastic {term}`resting state` recordings.
4. **Regularising {term}`prior`s.** Constrain ill-posed inverse problems with `GaussianPrior` ($L_2$ shrinkage) or `RegularizedHorseshoePrior` for sparse directed effective-connectivity deviations $\Delta W$ on top of an anatomical {term}`structural connectivity` backbone.
5. **Optimisers and multiple shooting.** Run in-kernel C++ `AdamWOptimizer` or `ScipyOptimizer("L-BFGS-B")` on a `FitProblem`, or split long, sensitive trajectories into parallel segments with `ShootingProblem` to stabilise gradients. If you are integrating TVB models into an external JAX workflow, `tvb.simulator.jax` provides an optional bridge (`is_jax_available()`).

## Worked demos

Each capability is demonstrated in a self-contained notebook under **Tutorials and Applications → Optimization** (each runs in a few seconds in native Python and in JupyterLite Lab):

| Demo | What it demonstrates |
| --- | --- |
| [Classic evoked stimulus & regional heterogeneity](../../demos/optimization/fit_classic_evoked_and_heterogeneity.ipynb) | Starting from a classic `Simulator` with `StimuliRegion`: 1-D `run_ir_sweep` followed by joint gradient recovery of per-node excitability (`per_node=True`) and stimulus scale. |
| [Resting-state FC, FCD & PSD fitting](../../demos/optimization/fit_resting_state_fc_fcd.ipynb) | Two-phase stochastic resting-state workflow: analytical `LinearizedMoments` warm-start into `FeatureTarget` optimisation with C++ `AdamWOptimizer`. |
| [Conduction velocity & axonal delays](../../demos/optimization/fit_conduction_velocity_and_delays.ipynb) | Contrasts the piecewise-constant `Nearest` sweep staircase against smooth `CubicHermite` adjoints for recovering `cv` with `L-BFGS-B`. |
| [Sparse effective connectivity (Horseshoe prior)](../../demos/optimization/fit_effective_connectivity_horseshoe.ipynb) | Recovers sparse directed synaptic deviations $\Delta W$ on CSR edges using `RegularizedHorseshoePrior` and compares against dense `GaussianPrior` ($L_2$) shrinkage. |
| [Multimodal mosaic (EEG + BOLD) & multiple shooting](../../demos/optimization/fit_multimodal_mosaic_bold_eeg.ipynb) | Jointly fits multi-rate cortical/subcortical subnetworks observed through `EEG` and `BalloonWindkessel` BOLD, then stabilises long rollouts with `ShootingProblem`. |
| [Multi-start global basin search](../../demos/optimization/fit_sweep_warmstart_multistart.ipynb) | Bridges [Parameter Sweeps](../sweep/theory.md) and fitting: coarse 2-D `grid=True` SIMD sweep → candidate scoring on `FitProblem` → multi-start `L-BFGS-B` refinement. |
| [Forward-mode model Jacobians & optional JAX bridge](../../demos/optimization/fit_model_jacobians_and_jax_bridge.ipynb) | Exact `float64` model Jacobians, `ReducedWongWang` equilibrium continuation, `EpileptorCodim3` derived-parameter derivatives, resolvent PSDs, and optional `tvb.simulator.jax` integration. |

## Where to go next

- Return to [Inference](../inference.md) for Bayesian posterior estimation, or try the [ERP likelihood how-to](erp-likelihood.md) to compare gradient-free optimisation, Laplace approximations, and MCMC on a single-region model.
- Review [Sweep Theory](../sweep/theory.md) and [C++ Backend](../hpc/cpp-backend.md) for the underlying SIMD execution and monitor architecture shared by `tvb.simulator.fit`.
