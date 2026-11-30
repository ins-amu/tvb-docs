"""Equations for the AdEx mean-field phase-plane widget.

The widget shows the fast subsystem of TVB's ``ZerlautAdaptationFirstOrder``
model: the excitatory and inhibitory firing rates ``nu_e`` and ``nu_i`` (in Hz),
with the excitatory adaptation current ``W_e`` (pA) frozen at a slider value and
the external drive ``nu_ext`` (Hz, added to both populations' excitatory input)
as a second slider.

The transfer function is written out from TVB's implementation
(``get_fluct_regime_vars``, ``threshold_func``, ``estimate_firing_rate``) using
TVB's default parameter values, so the widget stays in step with TVB.
``test_adex_mean_field_widget.py`` checks the result against TVB.
"""
from __future__ import annotations

from typing import Any

import numpy as np

_PARAMETER_NAMES = [
    "g_L", "C_m", "E_e", "E_i", "Q_e", "Q_i", "tau_e", "tau_i", "N_tot", "g",
    "p_connect_e", "p_connect_i", "K_ext_e", "T", "E_L_e", "E_L_i",
]


def zerlaut_defaults() -> dict[str, Any]:
    """TVB's default parameter values for ``ZerlautAdaptationFirstOrder``."""
    from tvb.simulator.models.zerlaut import ZerlautAdaptationFirstOrder

    model = ZerlautAdaptationFirstOrder()
    out: dict[str, Any] = {
        n: float(np.asarray(getattr(model, n)).ravel()[0]) for n in _PARAMETER_NAMES
    }
    out["P_e"] = [float(x) for x in np.asarray(model.P_e).ravel()]
    out["P_i"] = [float(x) for x in np.asarray(model.P_i).ravel()]
    return out


def transfer_function(c: dict[str, Any], E_L: float, P: list[float], W: str) -> str:
    """Transfer function (output rate in kHz) as a string; nu_e, nu_i, nu_ext in Hz."""
    fe = (f"((nu_e/1000 + 1e-6)*{(1 - c['g']) * c['p_connect_e'] * c['N_tot']}"
          f" + (nu_ext/1000)*{c['K_ext_e']})")
    fi = f"((nu_i/1000 + 1e-6)*{c['g'] * c['p_connect_i'] * c['N_tot']})"
    mu_ge = f"({c['Q_e'] * c['tau_e']}*{fe})"
    mu_gi = f"({c['Q_i'] * c['tau_i']}*{fi})"
    mu_g = f"({c['g_L']} + {mu_ge} + {mu_gi})"
    t_m = f"({c['C_m']}/{mu_g})"
    mu_v = f"(({mu_ge}*{c['E_e']} + {mu_gi}*({c['E_i']}) + {c['g_L']}*({E_L}) - {W})/{mu_g})"
    u_e = f"({c['Q_e']}/{mu_g}*({c['E_e']} - {mu_v}))"
    u_i = f"({c['Q_i']}/{mu_g}*({c['E_i']} - {mu_v}))"
    a_e = f"({fe}*({u_e}*{c['tau_e']})**2)"
    a_i = f"({fi}*({u_i}*{c['tau_i']})**2)"
    sigma_v = f"sqrt({a_e}/(2*({c['tau_e']} + {t_m})) + {a_i}/(2*({c['tau_i']} + {t_m})))"
    tau_v = f"(({a_e} + {a_i})/({a_e}/({c['tau_e']} + {t_m}) + {a_i}/({c['tau_i']} + {t_m})))"
    # Normalised variables and threshold polynomial (threshold_func), in mV.
    v = f"(({mu_v} + 60)/10)"
    s = f"(({sigma_v} - 4)/6)"
    t = f"(({tau_v})*{c['g_L'] / c['C_m']} - 0.5)"
    p = P
    v_thr = (f"1000*({p[0]} + ({p[1]})*{v} + ({p[2]})*{s} + ({p[3]})*{t}"
             f" + ({p[4]})*{v}**2 + ({p[5]})*{s}**2 + ({p[6]})*{t}**2"
             f" + ({p[7]})*{v}*{s} + ({p[8]})*{v}*{t} + ({p[9]})*{s}*{t})")
    # erfc(x) written as 1 - erf(x): erf is available in both SymPy and the JS widget.
    return f"((1 - erf(({v_thr} - {mu_v})/(sqrt(2)*{sigma_v})))/(2*{tau_v}))"


def adex_mean_field_equations() -> dict[str, str]:
    """Rate equations of the fast subsystem, for ``CardModelConfig.equations``."""
    c = zerlaut_defaults()
    F_e = transfer_function(c, c["E_L_e"], c["P_e"], "W_e")
    F_i = transfer_function(c, c["E_L_i"], c["P_i"], "0")
    return {
        "nu_e": f"(1000*{F_e} - nu_e)/{c['T']}",
        "nu_i": f"(1000*{F_i} - nu_i)/{c['T']}",
    }
