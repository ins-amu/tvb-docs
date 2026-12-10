---
title: Modeling Epilepsy (GUI)
bibliography:
  - ../references.bib
---

# Modeling Epilepsy (GUI)

:::{note} Companion Python tutorial
Looking for the Python scripting version of this exact clinical workflow? See **[Modeling epilepsy (Python notebook)](../tutorials/epilepsy-modeling.ipynb)**.
:::

TVB can model large-scale epileptic seizure dynamics using phenomenological neural mass models such as the **Epileptor** [@jirsa2014]. This allows investigating clinically relevant questions including epileptogenic zone (EZ) localization, multi-modal neuroimaging signatures (EEG and SEEG), virtual surgical resection, and seizure triggering via electrical stimulation.

## Objectives

In this tutorial you will use TVB's graphical web interface to:
1. Explore the phase space of the **Epileptor** model.
2. Simulate a spatially heterogeneous **temporal lobe epilepsy (TLE)** seizure and inspect region, EEG, and SEEG recordings.
3. Model a **virtual surgical resection** in the Connectivity Editor.
4. **Trigger a seizure** using regional `PulseTrain` electrical stimulation.

We use the `ModelingEpilepsy.zip` project (available from the [TVB sharing area](https://www.thevirtualbrain.org/tvb/zwei/client-area/public) / [Zenodo demo datasets](https://zenodo.org/record/14992335)) together with TVB's default subject connectivity and cortical surface.

---

## Exploring the Epileptor Model

The **Epileptor** is a 6-variable phenomenological neural mass model capable of reproducing seizure onset, evolution, and offset dynamics observed in intracranial EEG [@jirsa2014]. Before running whole-brain simulations, inspect its local phase space:

1. Go to **Simulator → Phase plane** (via the top-left Simulator menu) and select the **Epileptor** model.
2. Examine the first population's phase plane ($y_0$ on the horizontal axis, $y_1$ on the vertical axis). The leftmost intersection of the nullclines is a stable fixed point (**interictal state**), while the rightmost intersection lies inside a limit cycle (**ictal state**). Left-click on the canvas to launch trajectories and observe the separatrix between both states.

```{figure} figures/ModelingEpilepsy_PhasePlane.webp
:alt: Epileptor y0-y1 phase plane for the first population
:width: 80%

Phase plane ($y_0, y_1$) of the Epileptor's first population showing interictal fixed point and ictal limit cycle.
```

3. Switch the plotted state variables to the second population ($y_3$ vs. $y_4$), responsible for spike-and-wave / interictal spike discharges. Adjust the axis bounds as needed to frame the nullclines.

```{figure} figures/ModelingEpilepsy_PhasePlane_2.webp
:alt: Epileptor y3-y4 phase plane for the second population
:width: 80%

Phase plane ($y_3, y_4$) of the Epileptor's second population.
```

4. Optionally experiment with the number of integration steps or switch to **HeunStochastic** and vary noise dispersion $D$.

---

## Region-Based Modeling of a Temporal Lobe Seizure

We model right **temporal lobe epilepsy (TLE)** on TVB's default 76-region subject by assigning spatially heterogeneous epileptogenicity values ($x_0$) across regions:

- **Epileptogenic Zone (EZ):** right hippocampus (`rHC`), right parahippocampal cortex (`rPHC`), and right amygdala (`rAMYG`) — $x_0 = -1.6$.
- **Propagation Zone (PZ):** right inferior temporal cortex (`rTCI`) and right ventral temporal cortex (`rTCV`) — $x_0 = -1.8$.
- **Other Nodes (healthy):** all remaining regions — $x_0 = -2.4$.

First, save three named parameter configurations in the Phase Plane tool:

1. Open **Simulator → Phase plane**, choose the **Epileptor** model, set $r = 0.00015$, and keep the remaining defaults ($I_{\text{ext}} = 3.1$, $I_{\text{ext2}} = 0.45$, $\text{slope} = 0.0$).
2. Save three configurations using **Save new parameter configuration** on the right menu:
   - **Other Nodes:** $x_0 = -2.4$
   - **Epileptogenic Zone:** $x_0 = -1.6$
   - **Propagation Zone:** $x_0 = -1.8$

Now assign those regimes spatially in the Simulator Cockpit:

3. Return to **Simulator → Simulation Cockpit**, click **Next** until you reach the **Model** fragment, and click **Set up region Model**.
4. Create three named node selections (using the select-all / unselect-all controls as needed):
   - **Epileptogenic Zone:** `rHC`, `rPHC`, `rAMYG`
   - **Propagation Zone:** `rTCI`, `rTCV`
   - **Other Nodes:** all remaining regions
5. Under *Select model configuration*, pair each saved parameter configuration with its matching spatial selection and click **Apply to selected nodes** (a green label confirms each assignment). Click **Submit Region Parameters** in the right menu to return to the Simulator panel, where the `x0` field now lists a per-region parameter vector.

```{figure} figures/ModelingEpilepsy_ParameterChoice.webp
:alt: Spatially heterogeneous Epileptor x0 parameters assigned in the Simulator
:width: 85%

Spatially heterogeneous `x0` parameter vector displayed for the Epileptor model.
```

6. Configure coupling, integration, and monitors:
   - **Long-range coupling:** **Difference** with $a = 1.0$.
   - **Epileptor coupling terms:** permittivity coupling $K_s = -0.2$ and fast spike-wave coupling $K_f = 0.1$ [@proix2014].
   - **State variables to watch:** `x2 - x1; y2` (first represents the local field potential, second tracks the slow permittivity variable).
   - **Integrator:** **Stochastic Heun** (`HeunStochastic`), `dt = 0.05 ms`, additive noise $D = [0.0, 0.0, 0.0, 0.0003, 0.0003, 0.0]$ (noise added only to the second population).
   - **Monitors:** **Temporal Average**, **EEG**, and **Intracerebral / Stereo EEG (SEEG)** — each watching `x2 - x1; y2` with sampling period **1 ms**, paired with the matching projection matrix, region mapping, and sensors.
   - **Simulation length:** **6000 ms**.
7. Launch the simulation and inspect the outputs:
   - Open the **Time Series Visualizer (SVG/d3)** on the region `TemporalAverage` result, click **Select Input Signals**, select all regions, choose state variable $x_2 - x_1$, and adjust scaling via the **Brain menu**.

```{figure} figures/ModelingEpilepsy_tstavg.webp
:alt: Temporal average region time series of the simulated seizure
:width: 85%

Region-level temporal average time series showing seizure onset in the EZ and recruitment of the PZ.
```

   - Open the **Brain menu**, switch to the **EEG** time series, click **Update the Visualizer**, and adjust channel count and scaling.

```{figure} figures/ModelingEpilepsy_tseeg.webp
:alt: Simulated scalp EEG time series during the seizure
:width: 85%

Simulated scalp EEG recording during the temporal lobe seizure.
```

   - Switch to the **SEEG** time series and select electrodes `TB1`, `A1`, `B1`, `C1`, and `GPH` in the right temporal lobe.

```{figure} figures/ModelingEpilepsy_tsseeg.webp
:alt: Simulated intracranial SEEG time series in right temporal electrodes
:width: 85%

Simulated stereotactic EEG (SEEG) traces on right temporal lobe contacts.
```

   - Optionally view the seizure propagation in 3D using the **Brain Activity Visualizer** (increase *timesteps per frame* in the **Brain menu**).

---

## Modeling Surgical Resection

Surgical resection is considered for roughly 20% of patients with drug-resistant epilepsy. Here we simulate resecting the right amygdala (`rAMYG`) and right hippocampus (`rHC`) while sparing the parahippocampal cortex (`rPHC`):

1. Go to **Connectivity → Large scale Connectivity** and click **Launch**.
2. Click **Q1** to switch to **Quadrant 4** (right intra-hemispheric connections), and unselect `rAMYG` and `rHC`.
3. Name the modified matrix `Resection` next to *Large Scale Matrix* and save it via the **Save (star)** icon. This creates a new connectivity matrix with all incoming and outgoing edges of `rAMYG` and `rHC` removed.

```{figure} figures/ModelingEpilepsy_ResectedMatrix.webp
:alt: Resected connectivity matrix with rAMYG and rHC disconnected
:width: 80%

The `Resection` connectivity matrix after removing connections to `rAMYG` and `rHC`.
```

4. Return to **Simulator**, copy `Region_TemporalLobe`, and select the `Resection` connectivity matrix.
5. Open **Set up region model** and apply the **Other Nodes** configuration ($x_0 = -2.4$) to `rAMYG` and `rHC`, replacing the resected tissue with stable dynamics.
6. Launch the simulation (e.g., `resection_Region_TemporalLobe`) and inspect the resulting `TimeSeriesRegion` output — seizure propagation is suppressed:

```{figure} figures/ModelingEpilepsy_Resectedts.webp
:alt: Simulated time series after virtual surgical resection
:width: 85%

Simulated regional activity after virtual resection of `rAMYG` and `rHC` showing absence of seizure recruitment.
```

---

## Triggering a Seizure by Stimulation

Next we apply electrical stimulation to a brain configured close to, but below, the spontaneous seizure threshold:

1. Go to **Stimulus → Region Stimulus** and give the new stimulus a name (e.g., `Stim_PropagationZone`).
2. Select a **PulseTrain** temporal waveform with:

| Temporal parameter | Value |
| :--- | :--- |
| `onset` | `2000.0` |
| `tau` | `20.0` |
| `T` | `4000.0` |
| `amp` | `10.0` |

```{figure} figures/ModelingEpilepsy_stimulation.webp
:alt: PulseTrain stimulus waveform configuration
:width: 80%

Configuring the `PulseTrain` temporal waveform in the Region Stimulus area.
```

3. Click **Set Region Scaling**, select the **Propagation Zone** nodes, apply a scaling of `1.0`, and click **Save New Stimulus on Region** in the right menu.
4. Return to **Simulator**, copy the previous simulation, attach `Stim_PropagationZone`, and launch.
5. Inspect the resulting time series and zoom in around `2000 ms` to observe the stimulation-evoked seizure:

```{figure} figures/ModelingEpilepsy_stimulationts.webp
:alt: Time series showing seizure triggered by electrical stimulation
:width: 85%

Stimulation pulse at 2000 ms driving the near-threshold network into a seizure.
```

---

## More Documentation & Support

For the mathematical and clinical background behind the Epileptor model and seizure propagation, see [@jirsa2014], [@proix2014], [@elhoussaini2015], and [@naze2015].

- **Python twin:** [Modeling epilepsy (Python notebook)](../tutorials/epilepsy-modeling.ipynb)
- **Web Interface Reference:** [Simulator](../reference/gui/gui-ref-simulator.md) · [Stimulus](../reference/gui/gui-ref-stimulus.md) · [Connectivity](../reference/gui/gui-ref-connectivity.md)
- **Community forum:** [tvb-users Google Group](https://groups.google.com/g/tvb-users)
