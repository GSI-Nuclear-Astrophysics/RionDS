"""Smoke and determinism tests on a small configuration."""
import numpy as np
import pytest

from rionds.__main__ import Config, Simulator

PARAMS = dict(
    tau_seed=0.05, timestep=0.01, n_sim_steps=60, n_sim=40, mean_ion_number=1.5,
    mean_bkgnd=0.0, mean_ion=1.0, stdv_bkgnd=0.5, stdv_ion=0.2, n_trials=10, seed=1,
)


def make(tmp_path, **kw):
    cfg = Config(params={**PARAMS, **kw}, settings={"output_path": str(tmp_path), "n_trial_plots": 0,
                                                    "n_injection_plots": 0})
    return Simulator(cfg)


def test_trial_is_deterministic(tmp_path):
    a = make(tmp_path / "a").simulate_trial(0)[0]
    b = make(tmp_path / "b").simulate_trial(0)[0]
    assert np.array_equal(a, b)


def test_fit_recovers_lifetime(tmp_path):
    sim = make(tmp_path, n_sim=2000)
    y, _ = sim.simulate_trial(0)
    popt, _, _ = sim.fit(y)
    assert popt[1] == pytest.approx(0.05, rel=0.15)


def test_unknown_parameter_rejected(tmp_path):
    with pytest.raises(Exception):
        make(tmp_path, not_a_parameter=1)
