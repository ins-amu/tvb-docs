# Demos & Sandbox

This section collects interactive demonstrations, specialized workflow notebooks, and experimental prototypes from The Virtual Brain (TVB) and TVB-Lite.

:::{tip} Open in JupyterLite Lab
Want to run, modify, and experiment with these notebooks directly in your browser without installing anything locally?

[Open in JupyterLite Lab](/lite/lab/index.html)
:::

## Overview of Demos

TVB provides a wide collection of demonstration notebooks that illustrate how to configure and execute whole-brain simulations, analyze synthetic signals, explore mathematical models, and integrate with external frameworks.

Most domain-specific demonstration notebooks have been organized into the four [Diátaxis](https://diataxis.fr) documentation quadrants:

- **[Tutorials](../tutorials/index.md)**: Guided walkthroughs including regional simulation with Jansen-Rit and Reduced Wong-Wang, mosaic modeling, surface mesh exploration, and structural lesion studies.
- **[How-to guides](../howtos/index.md)**: Practical task recipes for connectivity manipulation, stimuli definition, forward models (EEG, MEG, SEEG), HPC/GPU backends, RateML DSL, and framework REST APIs.
- **[Reference](../reference/index.md)**: Detailed model cards and interactive explorers for model phase planes, power spectra, and state variables.
- **[Explanation](../explanation/index.md)**: Deep dives into numerical integrators, resting-state dynamics in epilepsy, mouse brain simulations, and reproductions of published papers.

Below are the **Optimization** demos (`tvb.simulator.fit`), **Bifurcation Analysis** notebooks, **Backend & Codegen** comparisons, **Model Exploration** demos, the specialized **TVB-Lite** in-browser notebooks, and the **Sandbox** experimental prototypes.

---

## Optimization

Gradient-based parameter fitting and autodiff notebooks powered by `tvb.simulator.fit` and the C++17 backend:

- **[Classic Evoked Stimulus & Heterogeneity](optimization/fit_classic_evoked_and_heterogeneity.ipynb)** — Classic `Simulator` stimulus sweep and joint recovery of regional excitability and stimulus scale.
- **[Resting-State FC, FCD & PSD Fitting](optimization/fit_resting_state_fc_fcd.ipynb)** — Two-phase resting-state summary-statistic fitting with `warmstart_fc` Lyapunov warm-start and `AdamWOptimizer`.
- **[Conduction Velocity & Axonal Delays](optimization/fit_conduction_velocity_and_delays.ipynb)** — Fitting conduction velocity and axonal delays via `CubicHermite` adjoints.
- **[Sparse Effective Connectivity (Horseshoe Prior)](optimization/fit_effective_connectivity_horseshoe.ipynb)** — Sparse directed connectivity deviations with `RegularizedHorseshoePrior`.
- **[Multimodal Mosaic (EEG + BOLD) & Multiple Shooting](optimization/fit_multimodal_mosaic_bold_eeg.ipynb)** — Multi-rate EEG + `BalloonWindkessel` fitting with `zscore_mse` loss and parallel multiple shooting.
- **[Multi-Start Global Basin Search](optimization/fit_sweep_warmstart_multistart.ipynb)** — Coarse 2D sweep warm-starting multi-start `L-BFGS-B` adjoint refinement.
- **[Model Jacobians & Optional JAX Bridge](optimization/fit_model_jacobians_and_jax_bridge.ipynb)** — Forward-mode `Dual` Jacobians, continuation/spectra, and optional `tvb.simulator.jax` integration.
- **[Hopf FCD: SBI vs Laplace](optimization/fit_hopf_fcd_sbi_vs_laplace.ipynb)** — Comparing simulation-based inference and Laplace approximation for Hopf FCD fitting.
- **[Laplace Posterior & Comparison](optimization/fit_laplace_posterior_and_comparison.ipynb)** — Laplace approximation posterior analysis and comparison with alternative methods.
- **[Neural ODE Whole-Brain Fitting](optimization/fit_neural_ode_whole_brain.ipynb)** — Whole-brain fitting with Neural ODE models.
- **[Pathfinder & NUTS Samplers (76 Connectome)](optimization/fit_pathfinder_nuts_76_connectome.ipynb)** — C++17 Pathfinder and NUTS samplers on a 76-region connectome.
- **[Pathfinder & NUTS (Neural Field Patch)](optimization/fit_pathfinder_nuts_neural_field_patch.ipynb)** — Pathfinder and NUTS samplers on a neural field patch model.
- **[SBI Global-to-Local Refinement](optimization/fit_sbi_global_to_local_refinement.ipynb)** — Simulation-based inference with global-to-local refinement strategy.
- **[SBI Jansen-Rit CDE Comparison](optimization/sbi_jansen_rit_cde_comparison.ipynb)** — Comparing SBI methods for Jansen-Rit model with CDE.
- **[SBI Montbrio Evoked](optimization/sbi_montbrio_evoked.ipynb)** — Simulation-based inference for Montbrio evoked responses.
- **[SBI Mosaic Whole-Brain BOLD](optimization/sbi_mosaic_whole_brain_bold.ipynb)** — SBI for mosaic whole-brain BOLD simulations.

---

## Bifurcation Analysis

Bifurcation and phase-plane analysis notebooks for exploring model dynamics:

- **[Epileptor 2D Codim-2 Sweep](bifurcation_epileptor2d_codim2_sweep.ipynb)** — Codimension-2 bifurcation sweep of the Epileptor 2D model.
- **[Jansen-Rit Grimbert-Faugeras](bifurcation_jansen_rit_grimbert_faugeras.ipynb)** — Bifurcation analysis of the Jansen-Rit model with Grimbert-Faugeras extension.
- **[Larter-Breakspear Poincaré](bifurcation_larter_breakspear_poincare.ipynb)** — Poincaré section analysis of the Larter-Breakspear model.
- **[Montbrio-Pazo-Roxin](bifurcation_montbrio_pazo_roxin.ipynb)** — Bifurcation analysis of the Montbrio-Pazo-Roxin mean-field model.
- **[Neural ODE Gast-Solla-Kennedy](bifurcation_neural_ode_gast_solla_kennedy.ipynb)** — Bifurcation analysis of the Neural ODE Gast-Solla-Kennedy model.
- **[Wilson-Cowan PRC](bifurcation_wilson_cowan_prc.ipynb)** — Phase-response curve analysis of the Wilson-Cowan model.

---

## Backend & Codegen

Notebooks comparing simulation backends and code generation targets:

- **[Using Backends](using_backends.ipynb)** — Overview of C++17 SIMD, NumPy reference, and Python backends with parity testing.
- **[NumPy Reference Backend](numpy_reference_backend.ipynb)** — Pure-NumPy reference codegen backend with C++ parity harness.
- **[MATLAB Reference Backend](matlab_reference_backend.ipynb)** — MATLAB/Octave float64 codegen backend and parity harness.
- **[PyRates Export](pyrates_export.ipynb)** — Exporting TVB models to PyRates format.

---

## Model Exploration

Notebooks for exploring model behavior and representations:

- **[Custom Model: Robinson EEG Spectra](custom_model_robinson_eeg_spectra.ipynb)** — Pedagogical Robinson (2001) custom DDE model with EEG spectra.
- **[Phase Plane Classic Models](phase_plane_classic_models.ipynb)** — Phase-plane analysis of classic neural mass models.
- **[Mosaic Concise Idioms](mosaic_concise_idioms.ipynb)** — Concise idioms and patterns for Mosaic network construction.
- **[Rich HTML Representations](rich_html_representations.ipynb)** — Zero-JS rich HTML Jupyter representations for Simulator, Mosaic, Fit, and Inference objects.

---

## TVB-Lite Demos

TVB-Lite is a lightweight, browser-based TVB environment running in JupyterLite with `xeus-python` and WebAssembly:

- **[CDE Jansen-Rit](cde_jr.ipynb)**: Jansen-Rit simulation and parameter inference using Conditional Density Estimation.
- **[MHSA](mhsa.ipynb)**: Multi-Head Self-Attention mechanisms applied to brain network dynamics.
- **[TVB-Lite Simulation & Inference](demo.ipynb)**: Complete end-to-end workflow demonstrating simulation on a connectome followed by posterior parameter inference.

---

## Sandbox & Experimental Prototypes

The sandbox contains experimental prototypes, advanced research tests, and legacy exploratory workflows:

- **Surface & Parcellation**:
  - [Display Surface Parcellation](sandbox/display_surface_parcellation.ipynb) — Visualizing cortical surface parcel divisions.
  - [Surface Deterministic with Custom Local Connectivity](sandbox/surface_deterministic_custom_local_connectivity.ipynb) — Modeling localized spatial kernels on triangular surface meshes.
  - [Surface Stimuli](sandbox/surface_stimuli.ipynb) — Injecting spatio-temporal stimuli onto surface vertices.
  - [Surface Stochastic](sandbox/surface_stochastic.ipynb) — Surface simulation driven by spatial noise processes.
- **SEEG & Sensor Projections**:
  - [SEEG Region Deterministic](sandbox/seeg_region_deterministic.ipynb) — Forward projection of regional dynamics to stereo-EEG electrode contacts.
  - [SEEG Surface Deterministic](sandbox/seeg_surface_deterministic.ipynb) — Forward projection of folded cortical surface dynamics to stereo-EEG electrode contacts.
- **Signal Analysis & Dimensionality Reduction**:
  - [MSE Analyse Region](sandbox/mse_analyse_region.ipynb) — Multiscale Entropy analysis on regional time series.
  - [PCA Analyse View Region](sandbox/pca_analyse_view_region.ipynb) — Principal Component Analysis and state-space trajectory projection.
- **Model Explorations & Parameter Variations**:
  - [Exploring Hopfield-based Models](sandbox/exploring_hopfield_based_models.ipynb) — Hopfield associative memory networks embedded in connectome dynamics.
  - [Exploring Reduced Wong-Wang Model](sandbox/exploring_a_model_reducedWongWang.ipynb) — Dynamic regimes of the Reduced Wong-Wang neural mass.
  - [Region Deterministic Larter-Breakspear](sandbox/region_deterministic_larterbreakspear.ipynb) — Simulating the Larter-Breakspear nonlinear neural mass model on a connectome.
  - [Smooth Parameter Variation](sandbox/smooth_parameter_variation.ipynb) — Varying model parameters continuously during simulation run-time.
  - [Stochastic Simulation](sandbox/stochastic_simulation.ipynb) — Integration schemes under additive and multiplicative noise.
