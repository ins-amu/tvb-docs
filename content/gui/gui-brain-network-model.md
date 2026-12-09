---
title: Building Your Own Brain Network Model (GUI)
bibliography:
  - ../references.bib
---

# Building Your Own Brain Network Model (GUI)

:::{note} Companion Python tutorials
This tutorial walks through TVB's **Web Interface (`tvb-framework`)**. Looking for the Python scripting equivalents? See the live [Quickstart guide](../getting-started/quickstart-guide.ipynb), [Region simulation](../tutorials/region-simulation.ipynb), and [Surface simulation](../tutorials/surface-simulation.ipynb). For button-by-button reference, see [Simulator](../reference/gui/gui-ref-simulator.md) and [Connectivity](../reference/gui/gui-ref-connectivity.md) in the Web Interface Reference.
:::

TVB allows systematic exploration and manipulation of every underlying component of a large-scale brain network model, such as the neural mass model governing local dynamics or the structural connectivity constraining the space-time structure of network couplings.

## Objectives

This tutorial presents the basic anatomy of a brain network model at the region and cortical surface levels using The Virtual Brain's graphical interface. We use the **Default Project** imported automatically when you start TVB. You do not need to run every simulation — you can click along, inspect pre-built runs, or vary parameters freely.

---

## Building a Discrete Brain Network Model

A basic region-level simulation uses a coarse parcellation of the brain and consists of five configurable components:

- **Model (Local population model):** differential equations describing local neuronal dynamics.
- **Connectivity:** large-scale structural connectivity of the brain (white-matter tract weights and lengths).
- **Long-range Coupling:** function joining local dynamics across the structural connections.
- **Integrator:** numerical integration scheme applied to the coupled differential equations.
- **Monitors:** one or more observation operators recording the simulated output.

In this example we modify the defaults to inspect basic properties of simulated brain activity:

1. Go to the **Simulator** page.

```{figure} figures/BuildingYourOwnBrainNetworkModel_SimulatorArea.webp
:alt: TVB Simulator Cockpit page
:width: 85%

You can step through the simulator configuration fragments using the **Next** and **Previous** buttons.
```

2. **Connectivity:** rely on **TVB's default connectivity matrix** (76 regions).
3. **Conduction speed:** set signal propagation speed through the network to **4 mm/ms**.
4. **Long-range coupling:** select a **Linear** coupling function with slope $a = 0.0042$.
5. **Local dynamics (Model):** select the **Generic 2 dimensional oscillator** with the parameters below:

| Model parameter | Value |
| :--- | :--- |
| $\tau$ | `1.25` |
| $I_{\text{ext}}$ | `0.0` |
| $a$ | `1.05` |
| $b$ | `-1.0` |
| $c$ | `0.0` |
| $d$ | `0.1` |
| $e$ | `0.0` |
| $f$ | `0.33333` |
| $g$ | `1.0` |
| $\alpha$ | `1.0` |
| $\beta$ | `0.2` |
| $\gamma$ | `-1.0` |

```{figure} figures/BuildingYourOwnBrainNetworkModel_Model.webp
:alt: Selecting the Generic2dOscillator model in the Simulator
:width: 85%

Configuring the Generic 2D Oscillator parameters in the Model fragment.
```

6. **Integrator:** choose **Heun** (`HeunDeterministic`) with a numerically stable time step **dt = 0.1 ms**.
7. **Monitors:** select **Temporal Average** with a sampling period of **1 ms**. By default, `TemporalAverage` averages over each sampling window and records only the state variables flagged in the model's *Variables to watch* (whereas the `Raw` monitor returns all unaveraged integration steps, and biophysical monitors apply EEG/MEG/SEEG forward models).
8. **Simulation length:** leave at the default **1000 ms**.
9. **Simulation name:** enter `AnatomyOfARegionSimulation_a`.
10. Click **Launch**.

---

## Looking at the Results

1. Go to **Project → Operations** (or the Simulator results panel).
2. Click the **TimeSeriesRegion** datatype node and, in the metadata overlay's **Visualizers** tab, launch the **Animated Time Series Visualizer**.

```{figure} figures/BuildingYourOwnBrainNetworkModel_AnimatedTimeSeries.webp
:alt: Time series from AnatomyOfARegionSimulation_a
:width: 85%

Simulated traces from `AnatomyOfARegionSimulation_a` showing the initial transient before settling toward a fixed point.
```

The large-amplitude transient at the start of the simulation arises from default random initial conditions (random walks drawn within the model's `state_variable_range`). Because this configuration operates in a fixed-point regime, initializing at the exact fixed point removes the transient — we show how below using the Phase Plane tool and Branching.

3. Now run a second simulation identical to `AnatomyOfARegionSimulation_a`, except with the linear coupling slope increased by an order of magnitude to $a = 0.042$.
4. Click the **Edit (pencil)** icon in the top-right corner of the simulation tab to **Copy** the first simulation (the same menu lets you rename, branch, export as ZIP, or delete a simulation).

```{figure} figures/BuildingYourOwnBrainNetworkModel_CopyASimulation.webp
:alt: Simulation context menu for copying or branching
:width: 60%

Copying a simulation from the simulation history tab menu.
```

5. Rename the copy to `AnatomyOfARegionSimulation_b`, set linear coupling $a = 0.042$, and click **Launch**.

Inspecting `AnatomyOfARegionSimulation_b` reveals self-sustained network oscillations:

```{figure} figures/BuildingYourOwnBrainNetworkModel_AnimatedTimeSeriesOscillatory.webp
:alt: Self-sustained oscillatory time series from AnatomyOfARegionSimulation_b
:width: 85%

Increasing coupling strength to $a = 0.042$ drives the network across a bifurcation into self-sustained oscillations.
```

To find out *where* in parameter space this bifurcation occurs, we first analyze the spectrum and then run a Parameter Space Exploration (PSE).

---

## Analyze the Simulation Results

1. Go to the **Analysis** page to view the list of built-in analyzers.

```{figure} figures/BuildingYourOwnBrainNetworkModel_Analyzers.webp
:alt: List of TVB Analyzers
:width: 85%

Available signal and connectivity analyzers in the Analysis area.
```

2. Select **Fourier Spectral Analysis** and launch it with default parameters on `AnatomyOfARegionSimulation_b`.
3. Inspect the output with the **Fourier Visualizer**.

```{figure} figures/BuildingYourOwnBrainNetworkModel_Fourier.webp
:alt: Fourier Visualizer showing dominant oscillation frequency
:width: 85%

Power spectrum viewed in the Fourier Visualizer.
```

---

## Parameter Space Exploration (PSE)

A **PSE** launches one simulation for every combination in a 1D or 2D grid of parameter values.

1. Copy `AnatomyOfARegionSimulation_b` and name it `AnatomyOfARegionSimulation_pse`.
2. Set *simulation length* to **2000 ms**.
3. Click **Setup PSE**.
4. Select `Coupling.a` as **PSE param1** and `Conduction_Speed` as **PSE param2**, then click **Next**.
5. For `Coupling.a`, set the range **$0.012$ to $0.042$** with step **$0.002$**.
6. For `Conduction_Speed`, set the range **$1$ to $10$ mm/ms** with step **$1$ mm/ms**.
7. Click **Launch PSE**.

```{figure} figures/BuildingYourOwnBrainNetworkModel_PSESettings.webp
:alt: Parameter Space Exploration range configuration
:width: 85%

Configuring a 2D PSE sweep over coupling strength and conduction speed.
```

All resulting simulations can be explored via either the **Discrete PSE** bubble plot or the **Continuous (Isocline) PSE** pseudocolor map — reproducing qualitative stability boundaries from [@ghosh2008] and [@knock2009]:

```{figure} figures/BuildingYourOwnBrainNetworkModel_PSEDiscrete.webp
:alt: Discrete 2D PSE visualization
:width: 85%

Discrete PSE visualizer mapping metrics across the 2D parameter grid.
```

```{figure} figures/BuildingYourOwnBrainNetworkModel_PSEContinuous.webp
:alt: Continuous pseudocolor PSE visualization
:width: 85%

Continuous (isocline) pseudocolor map of the same parameter sweep.
```

---

## Simulation Continuation or Branching

To avoid the initial transient, you can inspect the local fixed point in the **Phase Plane** tool, or branch directly from a settled simulation:

1. Open **Simulator → Phase plane** from the top-left Simulator menu. The interactive Phase Plane lets you inspect the dynamics of an isolated node as parameters vary.
2. Enter the same `Generic2dOscillator` parameters from the table above and click anywhere on the canvas to draw a trajectory. The stable fixed point lies near $(V, W) \approx (0.0, 2.75)$.

```{figure} figures/BuildingYourOwnBrainNetworkModel_PhasePlane.webp
:alt: Generic 2D Oscillator phase plane showing fixed point
:width: 80%

Phase plane of the isolated Generic 2D Oscillator showing nullclines and trajectories converging to the fixed point.
```

An even cleaner workflow is **Branching**, which reuses the final state history of a completed simulation as the initial history for a new simulation (provided the spatio-temporal network structure — number of nodes, conduction speed, integration `dt`, recorded state variables, and monitors — remains unchanged):

3. Run a settled fixed-point simulation (`AnatomyOfARegionSimulation_a`, 1000 ms).
4. Click the **Edit (pencil)** icon on `AnatomyOfARegionSimulation_a` and choose **Branch**.
5. Step back with **Previous** to the coupling fragment, increase linear coupling to $a = 0.042$, and launch.

---

## Stochastic Simulations

Noise enters a TVB simulation through a stochastic integration scheme. While here we apply uniform additive noise across all nodes and state variables, noise dispersion can also be specified per node and per state variable (for example, driving only thalamic nodes).

TVB noise sources generate Gaussian processes parameterized by:
- $D$ (`nsig`): noise dispersion (standard deviation / scaling of noise amplitude),
- $\tau$: temporal correlation time ($\tau = 0$ gives white noise; $\tau > 0$ gives colored noise),
- `noise_seed`: pseudo-random number generator seed for reproducibility.

1. Starting from a configuration like `AnatomyOfARegionSimulation_b`, choose **Stochastic Heun** (`HeunStochastic`) as the integrator.
2. Set $\tau = 0$ and `noise_seed = 42`.
3. Set noise dispersion $D = 0.005$.

```{figure} figures/BuildingYourOwnBrainNetworkModel_IntegratorSettings.webp
:alt: Stochastic Heun integrator and additive noise settings
:width: 85%

Configuring `HeunStochastic` with white additive noise ($D = 0.005$, $\tau = 0$).
```

Compare `AnatomyOfARegionSimulation_b` (deterministic) against `AnatomyOfARegionSimulation_stochastic` using the **Spectrogram of the Wavelet Transform** analyzer:

```{figure} figures/BuildingYourOwnBrainNetworkModel_WaveletDeterministic.webp
:alt: Wavelet spectrogram of deterministic simulation
:width: 85%

Wavelet spectrogram of the deterministic simulation.
```

```{figure} figures/BuildingYourOwnBrainNetworkModel_WaveletStochastic.webp
:alt: Wavelet spectrogram of stochastic simulation
:width: 85%

Wavelet spectrogram of the stochastic simulation with background noise ($D = 0.005$).
```

---

## Modeling the Neural Activity on the Folded Cortex

Surface-based simulations extend the region network to a triangulated cortical mesh by adding three components:

- **Cortical Surface:** triangulated 2D mesh of the convoluted cortex embedded in 3D space.
- **Local Connectivity:** spatial kernel describing short-range lateral interactions across neighboring mesh vertices.
- **Region Mapping:** assignment of every surface vertex to its anatomical region in the large-scale `Connectivity`.

1. Keep the connectivity, conduction speed (`4 mm/ms`), and long-range coupling settings from `AnatomyOfARegionSimulation_b`.
2. Select **TVB's default Cortical Surface** (`16,384` vertices).
3. Select **TVB's default Local Connectivity** and set **Local coupling strength** to `0.1`.
4. Choose **Heun** (`HeunDeterministic`) with the default step size **dt = 0.1220703125 ms**.
5. Attach three monitors (check all three boxes):
   - **SpatialAverage** — averages vertex activity within each anatomical region (defined by the region mapping).
   - **EEG** — projects cortical dipoles to scalp electrodes using a lead-field **Projection Matrix**. Because scalp EEG depends strongly on source location and cortical orientation, surface simulations provide a much more realistic link between simulated and empirical EEG.
   - **TemporalAverage** — records downsampled surface activity.
6. Set the **Sampling period** for all three monitors to **1.953125 ms** (256 Hz).
7. Set *simulation length* to **500 ms**, name the run `AnatomyOfASurfaceSimulation`, and click **Launch**.
8. Once complete, branch directly from it (without changing parameters) as `AnatomyOfASurfaceSimulation_branch1`.

```{figure} figures/BuildingYourOwnBrainNetworkModel_MexicanLocalConnectivityPotatoHead.webp
:alt: Cortical surface activity visualized on the folded brain mesh
:width: 80%

Surface-level neural activity rendered on the folded cortical mesh.
```

---

## Define Your Own Local Connectivity

TVB's regularized cortical mesh supports arbitrary local connectivity kernels for neural-field studies [@spieglerJirsa2013; @sanzleon2013]. Here we build a **Gaussian** kernel and a **Mexican Hat** kernel:

1. Go to **Connectivity → Local Connectivity**.
2. Choose the **Gaussian** spatial profile, set `sigma = 15 mm`, and set **cutoff distance = 40 mm** (the geodesic distance beyond which the kernel is truncated to zero).

```{figure} figures/BuildingYourOwnBrainNetworkModel_YourOwnLocalConnectivity.webp
:alt: Defining a custom Gaussian Local Connectivity kernel
:width: 85%

Configuring a Gaussian local connectivity kernel with $\sigma = 15\text{ mm}$ and 40 mm cutoff.
```

3. Name the kernel `LocalConnectivity_Gaussian_zc_40` and click **Create new Local Connectivity** in the bottom-right corner.
4. Next, select the **Mexican Hat** equation and configure:

| Parameter | Value |
| :--- | :--- |
| `midpoint_1` | `0 mm` |
| `midpoint_2` | `0 mm` |
| `amp_1` | `2 au` |
| `amp_2` | `1 au` |
| `sigma_1` | `5 mm` |
| `sigma_2` | `15 mm` |
| `cutoff distance` | `40 mm` |

5. Save it as `LocalConnectivity_MexicanHat_zc_40`.
6. Copy `AnatomyOfASurfaceSimulation`, select `LocalConnectivity_Gaussian_zc_40` with **local connectivity strength = `0.001`**, and launch.
7. Copy `AnatomyOfASurfaceSimulation` once more, select `LocalConnectivity_MexicanHat_zc_40` with **local connectivity strength = `-0.001`**, and launch.

---

## More Documentation & Support

For theoretical background and peer-reviewed references on TVB's region and surface modeling framework, see [@ghosh2008], [@knock2009], [@sanzleon2013], and [@spieglerJirsa2013].

- **Next GUI tutorial:** [Modeling Epilepsy (GUI)](gui-modeling-epilepsy.md)
- **Resting-State Networks:** See the Python tutorial [Modeling resting-state networks](../tutorials/resting-state-networks.ipynb) (the legacy GUI stub for RSN has been consolidated there).
- **Web Interface Reference:** [Simulator](../reference/gui/gui-ref-simulator.md) · [Visualizers](../reference/gui/gui-ref-visualizers.md) · [Connectivity](../reference/gui/gui-ref-connectivity.md)
- **Community forum:** [tvb-users Google Group](https://groups.google.com/g/tvb-users)
