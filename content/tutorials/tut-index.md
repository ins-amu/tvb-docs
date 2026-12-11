# Tutorials

**Tutorials are lessons: learning by doing.** A tutorial takes you by the hand
through a worked example, start to finish, so that you can learn by doing and
achieve a concrete result.

In this section you will run TVB simulations step by step — from a first
simulation to exploring the phase-plane — and see how the pieces fit together.
Tutorials are aimed at learners: they are opinionated, minimal, and guaranteed
to work as written.

:::{tip} Open in JupyterLite Lab
Want to run tutorials live in your browser with zero installation?
[Open in JupyterLite Lab](/lite/lab/index.html) or launch [Your first simulation in Lab](/lite/lab/index.html?path=tutorials/first-simulation.ipynb).
:::

## Core Tutorials

- **[Getting started](getting-started.md)** — Core TVB concepts, simulator anatomy, and architecture overview.
- **[Your first simulation](first-simulation.md)** — Complete runnable TVB pipeline: connectome, neural mass, coupling, integrator, and monitors.
- **[Interactive phase planes](phase-plane.md)** — Dynamic phase-plane exploration with the interactive anywidget.
- **[Your first tvb-lite simulation](tvbl-quickstart.md)** — Browser-native TVB simulation with Pyodide and WebAssembly.

## Simulation Tutorials

Step-by-step demonstrations walking through fundamental simulation setups:

- **[Simulate Region Jansen-Rit](../demos/simulate_region_jansen_rit.ipynb)** — Simulating the classic Jansen-Rit visual cortex model at the region level.
- **[Simulate Reduced Wong-Wang](../demos/simulate_reduced_wong_wang.ipynb)** — Simulating the Reduced Wong-Wang model for resting-state dynamics.
- **[Simulate Mosaic Getting Started](../demos/simulate_mosaic_getting_started.ipynb)** — Getting started with mosaic multiscale modeling in TVB.
- **[Exploring Longer Time Series](../demos/exploring_longer_time_series.ipynb)** — Managing memory and analyzing long-duration recordings.
- **[Exploring the BOLD Monitor](../demos/exploring_the_bold_monitor.ipynb)** — Modeling the hemodynamic response function (HRF) to compute fMRI BOLD signals.
- **[Exploring a Surface Mesh](../demos/exploring_a_surface_mesh.ipynb)** — Working with high-resolution triangular cortical meshes.

## Optimization

Gradient-based parameter fitting and autodiff demonstrations using `tvb.simulator.fit` and the C++17 backend:

- **[Classic Evoked Stimulus & Heterogeneity](../demos/optimization/fit_classic_evoked_and_heterogeneity.ipynb)** — Direct classic `Simulator` SIMD sweep and joint gradient recovery of regional excitability and stimulus scaling.
- **[Resting-State FC, FCD & PSD Fitting](../demos/optimization/fit_resting_state_fc_fcd.ipynb)** — Two-phase resting-state summary-statistic fitting with `LinearizedMoments` warm-start and `AdamWOptimizer`.
- **[Conduction Velocity & Axonal Delays](../demos/optimization/fit_conduction_velocity_and_delays.ipynb)** — Differentiating axonal delays with `CubicHermite` adjoints versus the `Nearest` sweep staircase.
- **[Sparse Effective Connectivity (Horseshoe Prior)](../demos/optimization/fit_effective_connectivity_horseshoe.ipynb)** — Recovering sparse directed connectivity deviations with `RegularizedHorseshoePrior` versus dense $L_2$ shrinkage.
- **[Multimodal Mosaic (EEG + BOLD) & Multiple Shooting](../demos/optimization/fit_multimodal_mosaic_bold_eeg.ipynb)** — Multi-rate EEG + `BalloonWindkessel` fitting and parallel multiple shooting (`ShootingProblem`).
- **[Multi-Start Global Basin Search](../demos/optimization/fit_sweep_warmstart_multistart.ipynb)** — Combining coarse 2D SIMD parameter sweeps (`grid=True`) with multi-start `L-BFGS-B` adjoint refinement.
- **[Model Jacobians & Optional JAX Bridge](../demos/optimization/fit_model_jacobians_and_jax_bridge.ipynb)** — Exact forward-mode `Dual` Jacobians, equilibrium continuation, resolvent PSDs, and optional `tvb.simulator.jax` integration.

## Structural Lesion Studies

A three-part tutorial series investigating the structural and functional consequences of brain lesions:

- **[Structural Lesions Part 1](../demos/sandbox/tutorial_s7_ModelingTheImpactOfStructuralLesionsPart1.ipynb)** — Modeling structural connectivity damage and lesion masks.
- **[Structural Lesions Part 2](../demos/sandbox/tutorial_s8_ModelingTheImpactOfStructuralLesionsPart2.ipynb)** — Assessing changes in network dynamics and functional connectivity post-lesion.
- **[Structural Lesions Part 3](../demos/sandbox/tutorial_s9_ModelingTheImpactOfStructuralLesionsPart3.ipynb)** — Modeling compensatory reorganization and structural recovery.

---

For in-depth guides see the [User Guide](../user-guide/mathematical-framework.md),
for neural mass models see the [Model Zoo](../model-zoo/intro.md), and for
technical details see the [API Reference](../reference/api/index.md).
