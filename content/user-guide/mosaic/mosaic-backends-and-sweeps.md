---
title: Backends and parameter sweeps
bibliography:
  - ../../references.bib
---

# Choosing a Backend & Running Parameter Sweeps

The TVB Mosaic Simulator (`tvb.simulator.mosaic`) and classic `Simulator` (`tvb.simulator.simulator`) share the Unified v2 IR C++17 simulation engine (`tvb.simulator.backend.cpp`, `_cpp`) alongside the pure-Python reference engine. Earlier Numba and CUDA prototypes have been retired in favor of `backend="python"` and `backend="cpp"` (`CppBackend` / `IrRunner` / `SweepRunner`). This guide helps you choose an execution path, understand backend capabilities, run multithreaded SIMD parameter sweeps, and configure multirate stepping.

---

## 1. Choosing an Execution Path

Use the decision diagram and capability matrix below to choose the optimal execution backend for your simulation or parameter sweep.

### Decision Diagram

```{mermaid}
flowchart TD
    Start["What is your task?"] --> ClassicAuto["Classic single-model Simulator<br/>(automatic C++ w/ Python fallback)"]
    ClassicAuto --> ClassicSim["Simulator(..., backend='auto' | 'cpp')<br/>scientific_profile='classic_compat'"]

    Start --> Prototyping["Exact float64 Python reference<br/>or uniform-dt prototyping"]
    Prototyping --> PythonRef["Mosaic Simulator(..., backend='python')"]

    Start --> SingleCpp["Fast mosaic run, multi-dt, or<br/>BalloonWindkessel / Bold / EEG"]
    SingleCpp --> CppSingle["Mosaic Simulator(..., backend='cpp')<br/>or CppBackend().compile(ns).run(...)"]

    Start --> FastSweep["Fast parameter sweeps<br/>(coupling, model, stimulus, BW, features)"]
    FastSweep --> CppSimd["C++ SIMD sweep (SweepRunner)<br/>CppBackend.sweep / notebook.sweep"]
```

### Capability Matrix

| Capability / Feature | Pure Python (`backend="python"`) | C++ Single Run (`backend="cpp"` / `IrRunner`) | C++ SIMD Sweep (`CppBackend.sweep` / `notebook.sweep`) |
| :--- | :--- | :--- | :--- |
| **Setup / Compilation** | None (interpreted) | Zero JIT for 30 built-in models (runtime `dfungen` fallback for custom desktop models) | Zero JIT for 30 built-in models (shared immutable `CompiledNetwork`) |
| **Numeric Precision** | `float64` states & monitors | `float32` inner dfuns; `float64` time axes, HRF/BW & critical accumulators | `float32` SIMD lanes (`width` in `{1, 4, 8, 16}`); `float64` time axes & BW |
| **Supported Models** | All Python models | All 30 `ModelsEnum` models (`27` generated + `3` handwritten) + custom desktop fallback | All 30 `ModelsEnum` models (`27` generated + `3` handwritten) + custom desktop fallback |
| **State Clamps & Bounds** | Supported | Supported (general bounds & clamps) | Supported (general bounds & clamps) |
| **Sweepable Parameters** | None (single runs) | N/A | Coupling (`cfun`), projection `scale`, model params (`{subnet}.{param}`), stim scales |
| **Multirate (`multi-dt`)** | Uniform $\Delta t$ only | Integer-multiple $\Delta t_b = \kappa_b \Delta t_0$ | Integer-multiple $\Delta t_b = \kappa_b \Delta t_0$ (`raw_times_by_subnet`) |
| **Stochastic Noise & RNG** | `Additive` / `Multiplicative` (NumPy) | `Additive` (`rng_mode="numpy"` or `"philox"`) | `Additive` (`rng_mode="philox"` or `"numpy"`, `seed`, `noise_seeds`, `shared_noise`) |
| **Monitors & Observers** | `Raw`, `SubSample`, `TemporalAverage`, `Bold`, `EEG`/`MEG`/`iEEG` | All stock monitors, local `Recorder`s, plus fractional BOLD `BalloonWindkessel` | `tavg`, `raw`, `subsample`, `bold`, `features`, `none`, plus `bw={'global': ..., 'local': ...}` |
| **Checkpoint / Resume** | Python state | `IrCheckpoint` (`snapshot` / `resume` restoring rings & monitor state) | Per-lane `IrRunner` fallback for `snapshot` / `resume` |

---

## 2. Backend Support & Execution Contracts

### Pure Python (`backend="python"`)
- **Supports:** Arbitrary custom Python `Model` subclasses, `Multiplicative` noise, uniform integration step $\Delta t$, and host monitors.
- **Rejects:** Multirate subnetworks (unequal `dt` values raise `ValueError`), `rng_mode="philox"`, and `BalloonWindkessel` monitors (which require `backend="cpp"`).

### Compiled C++17 (`CppBackend` / `backend="cpp"` / `backend="auto"`)
- **Prebuilt Model Coverage:** All 30 models in `ModelsEnum` ship precompiled inside `_cpp` (27 hermetic `dfungen` expression-driven models plus handwritten kernels for `ZerlautAdaptationFirstOrder`, `ZerlautAdaptationSecondOrder`, and `CerebellarMF`). Custom symbolic models compile on demand via `dfungen` on desktop platforms.
- **Portable Runtime Multi-ISA:** Release wheels compile baseline x86-64 (SSE2) plus runtime CPUID-dispatched `SSE4.2` and `AVX2` kernels (`_cpp.active_isa()`), `NEON` on ARM64, and `-msimd128` (`width=4`) on WebAssembly/Emscripten.
- **Classic `Simulator` Acceleration:** Classic `tvb.simulator.simulator.Simulator` defaults to `backend="auto"` (C++ IR when supported, Python fallback otherwise; check `sim.last_run_diagnostics`), and also accepts explicit `backend="cpp"` (fail-fast via `check_classic_cpp_support`) or `backend="python"`, along with `scientific_profile="classic_compat" | "unified_v2"`, `coupling_schedule="once_per_step" | "per_stage"`, and `rng_mode="numpy" | "philox"`.
- **Coupling & Projections:** Supports all 8 coupling functions (`Linear`, `Scaling`, `Sigmoidal`, `SigmoidalJansenRit`, `Kuramoto`, `Difference`, `HyperbolicTangent`, `PreSigmoidal`) plus `None`, multi-`source_cvar` and multi-`target_cvar` projections, cvar-only source-space delay rings, and stock stimulus equations.
- **Checkpoints & Monitors:** Supports global and local `BalloonWindkessel` monitors (10 ms held-drive fractional $\Delta S / S$ BOLD), `Raw`, `SubSample`, `TemporalAverage`, `GlobalAverage`, `SpatialAverage`, `Bold` (HRF), global `EEG`/`MEG`/`iEEG`, local `Recorder`s, and `snapshot` / `resume` via `IrCheckpoint`.

---

## 3. Named Parameter Sweep API

Parameter sweeps are exposed through `CppBackend.sweep` and `tvb.simulator.backend.cpp.notebook.sweep`:

- **Parameter Naming:**
  - Shorthand aliases: `coupling_scale`, `scale`, `coupling_a`, `coupling_b`, `sigma`, `midpoint`.
  - Projection-qualified attributes: `{proj}.{attr}` or `{subnet}.intra.{attr}` (discoverable via `nb.available_sweep_params(ns)` or `ns.available_sweep_params()`).
  - Subnetwork-qualified model parameters: `{subnet}.{param}` (e.g. `cortex.mu`) and stimulus scales (`{subnet}.stim.{idx}.scale`). Structural parameters (`Hopfield.dynamic`, `ReducedSet*.number_of_modes`) are rejected upfront before lowering.
- **Lockstep vs. Cartesian Grid Sweeps:** Passing multiple 1D arrays pairs them **elementwise (lockstep zip)** by default. Pass `grid=True` to `notebook.sweep(...)` to evaluate the full Cartesian product (equivalent to `np.meshgrid(..., indexing="ij")`), or flatten a manual `meshgrid` explicitly:

```python
# Cartesian product via grid=True
res = cpp_nb.sweep(
    ns,
    2000,
    coupling_scale=[0.5, 1.0, 2.0],
    **{"cortex.mu": [0.0, 0.1, 0.2]},
    grid=True,
)
```

- **Monitors, Balloon–Windkessel, RNG & Features:**
  - Select `monitor` in `("tavg", "raw", "subsample", "bold", "features", "none")`, optional `bold_period`, `retain_traces=False` when streaming `features=[...]` online, and `bw={"global": ..., "local": {...}}` for regional fractional BOLD `BalloonWindkessel` sweeps.
  - Deterministic parallel noise across threads uses `rng_mode="philox"` with `seed`, `noise_seeds`, or `shared_noise=True`.
- **`SweepResult` Dataclass:** Fields include `tavg`, `ctavg`, `merged_tavg`, `raw`, `raw_times`, `raw_times_by_subnet`, `bold`, `bw_global`, `bw_local`, `times`, `sweep_values`, `online_features`, `backend`, and `elapsed`, plus helper methods `res.squeezed()`, `res.ts()`, `res.to_dataframe()`, and `res.features(...)`.

---

## 4. Multirate Time Stepping (`multi-dt`)

When brain regions evolve on disparate timescales, the multirate extension allows each subnetwork $b$ to specify an integration step $h_b$ that is an integer multiple of the master clock:

- **The Integer-Multiple Rule:** $h_b = \kappa_b \, h_0$, where $h_0 = \min_a h_a$ and $\kappa_b \ge 1$ is a positive integer. Non-integer ratios raise a `ValueError`.
- **Causality & Interpolation:** Intra-projections evaluate without interpolation on due ticks. Inter-projections read cvar-only source-space rings using causal linear interpolation ($d \ge 1$) or zero-order hold ($d = 0$) across committed source history states.
- **Master Grid & Per-Subnet Clocks:** Monitors, stimuli, and output time axes live on the master $h_0$ grid; multirate sweeps preserve per-subnet raw timestamps in `SweepResult.raw_times_by_subnet`.
- **Backend Support:** Supported in `CppBackend` (`Simulator(..., backend="cpp")`, `IrRunner`, and `SweepRunner`), rejected on pure-Python single-rate `Simulator(..., backend="python")`.

---

## 5. Next Steps

- Review the [Conceptual model](mosaic-concepts.md) for architectural foundations.
- Consult [API contracts and common pitfalls](mosaic-contracts.md) for debugging tips.
- Explore excitability, local coupling, and three long-range connections on a 128-site ring, with activity maps and sweep timings, in [A sparse 1D field](mosaic-1d-field.ipynb).
- Explore hands-on examples in [Hands-on tutorials](mosaic-tutorials.md), or open the standalone demo notebooks in JupyterLite Lab ([C++ SIMD sweeps](/lite/lab/index.html?path=demos/cpp_sweep.ipynb), [C++ Balloon–Windkessel BOLD](/lite/lab/index.html?path=demos/cpp_balloon_windkessel.ipynb), [Multirate BW sweeps](/lite/lab/index.html?path=demos/cpp_multirate_bw_sweep.ipynb), [Multirate stepping](/lite/lab/index.html?path=demos/simulate_mosaic_multi_dt.ipynb)).
