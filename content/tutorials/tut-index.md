# Tutorials

**Tutorials are lessons: learning by doing.** A tutorial takes you by the hand
through a worked example, start to finish, so that you can learn by doing and
achieve a concrete result.

In this section you will run TVB simulations step by step — from a first
simulation and interactive phase planes to full clinical applications and Web
GUI walkthroughs — and see how the pieces fit together.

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

## Scripting Tutorials (Classic Notebooks)

Pre-rendered worked examples from the original TVB tutorial series — browse all outputs directly or download any notebook to run locally:

- **[Region simulation](region-simulation.ipynb)** — Anatomy of a region-level simulation with `Generic2dOscillator`, `Raw`, and `TemporalAverage` monitors.
- **[Surface simulation](surface-simulation.ipynb)** — Extending to the folded 16,384-vertex cortical mesh with local connectivity, `SpatialAverage`, and scalp `EEG`.
- **[Exploring a neural mass model](exploring-a-model.ipynb)** — Inspecting deterministic and stochastic local dynamics before launching a network run.
- **[Evoked responses in the visual cortex](visual-evoked-responses.ipynb)** — Comparing resting-state and stimulus-evoked activity on 65-channel scalp EEG.
- **[Modeling resting-state networks](resting-state-networks.ipynb)** — Extended whole-brain simulation, windowed functional connectivity, cortical seed-region correlation maps, and ICA decomposition.
- **[Modeling epilepsy](epilepsy-modeling.ipynb)** — Spatially heterogeneous `Epileptor` temporal lobe seizures, multi-modal EEG/SEEG forward projections, virtual surgical resection, and seizure triggering by electrical stimulation.

## Structural Lesion Studies

A three-part tutorial series reproducing Alstott et al. (2009) on the structural and functional consequences of brain lesions:

- **[Structural Lesions Part I](structural-lesions-part1.ipynb)** — Modeling structural connectivity damage and graph-metric lesion masks.
- **[Structural Lesions Part II](structural-lesions-part2.ipynb)** — Simulating the brain network model (`LarterBreakspear` + BOLD) across lesioned connectomes.
- **[Structural Lesions Part III](structural-lesions-part3.ipynb)** — Offline BOLD and functional connectivity analysis.

## Web Interface (GUI) Tutorials

Step-by-step walkthroughs for the downloadable TVB Web Application (`tvb-framework`):

- **[Getting Started (GUI)](../gui/gui-getting-started.md)** — Managing users and projects, importing connectomes, linking/sharing data, and exporting HDF5 files for Python, MATLAB, and R.
- **[Building Your Own Brain Network Model (GUI)](../gui/gui-brain-network-model.md)** — Discrete region simulations, Fourier and wavelet analysis, 2D parameter space exploration, branching, stochastic runs, folded-cortex simulations, and custom local connectivity kernels.
- **[Modeling Epilepsy (GUI)](../gui/gui-modeling-epilepsy.md)** — Graphical walkthrough of `Epileptor` phase planes, temporal lobe seizure modeling, surgical resection in the Connectivity Editor, and seizure stimulation.

For area-by-area documentation of every button, analyzer, and visualizer in the web application — plus downloadable archival workshop handout PDFs — see the **[Web Interface Reference](../reference/gui/gui-ref-overview.md)**.

## Video Lectures

Browse 16 curated TVB EduCase lectures in **[Video Lectures](video-lectures.md)**.

---

For in-depth guides see the [User Guide](../user-guide/mathematical-framework.md),
for neural mass models see the [Model Zoo](../model-zoo/intro.md), and for
technical details see the [API Reference](../reference/api/index.md) or
[Web Interface Reference](../reference/gui/gui-ref-overview.md).
