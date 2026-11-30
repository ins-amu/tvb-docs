"""Checks that the AdEx mean-field widget matches TVB's ZerlautAdaptationFirstOrder."""
from __future__ import annotations

import numpy as np
from tvb.simulator.models.zerlaut import ZerlautAdaptationFirstOrder

from tvb_card_widgets import build_model_spec


def test_adex_transfer_function_parity() -> None:
    """The widget's rate equations match TVB's transfer functions."""
    spec = build_model_spec("adex_mean_field")
    model = ZerlautAdaptationFirstOrder()
    model.configure()
    T = float(np.asarray(model.T).ravel()[0])
    rng = np.random.default_rng(0)
    for _ in range(50):
        nu_e, nu_i = rng.uniform(0.0, 200.0, size=2)
        nu_ext, W_e = rng.uniform(0.0, 10.0), rng.uniform(0.0, 500.0)
        rhs = spec.rhs_function({"nu_ext": nu_ext, "W_e": W_e})
        widget = np.asarray(rhs(0.0, [nu_e, nu_i]), dtype=float)
        E, I, ext = np.array([nu_e / 1e3]), np.array([nu_i / 1e3]), np.array([nu_ext / 1e3])
        F_e = model.TF_excitatory(E, I, ext, np.array([0.0]), np.array([W_e]))[0]
        F_i = model.TF_inhibitory(E, I, ext, np.array([0.0]), np.array([0.0]))[0]
        reference = np.array([(1e3 * F_e - nu_e) / T, (1e3 * F_i - nu_i) / T])
        np.testing.assert_allclose(widget, reference, rtol=1e-6, atol=1e-9)
