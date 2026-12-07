import os
import sys

import numpy as np
import pytest

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
sys.path.insert(0, os.path.join(ROOT, "src"))
sys.path.insert(0, os.path.join(ROOT, "scripts"))

import rwembed  # noqa: E402


def test_ergodic_limits_match_stationary_marginals():
    rng = np.random.default_rng(0)
    adj, _ = rwembed.sample_sbm(40, 0.5, 0.1, rng)
    adj = rwembed.smooth(adj)
    n_plus, n_minus = rwembed.ergodic_limits(adj, w=3, k=2)
    pi = adj.sum(1) / adj.sum()
    assert np.allclose(n_plus.sum(axis=1), 3 * pi)
    assert np.allclose(n_plus, n_plus.T)
    assert np.isclose(n_minus.sum(), 2 * 3)


def test_snr_is_rotation_invariant_and_unit_form_is_scale_free():
    rng = np.random.default_rng(1)
    labels = np.repeat([0, 1], 50)
    emb = rng.normal(size=(100, 2)) + labels[:, None] * np.array([3.0, 0.0])
    theta = 0.7
    rot = np.array([[np.cos(theta), -np.sin(theta)], [np.sin(theta), np.cos(theta)]])
    base = rwembed.snr_1d(emb, labels)
    assert np.isclose(base, rwembed.snr_1d(emb @ rot, labels))
    assert np.isclose(base, rwembed.snr_1d(5 * emb, labels))
    assert not np.isclose(rwembed.snr_1d(emb, labels, False), rwembed.snr_1d(5 * emb, labels, False))


def test_one_graph_is_deterministic_per_seed():
    a = rwembed.one_graph(60, "linear", 3)
    b = rwembed.one_graph(60, "linear", 3)
    assert a == b
    assert a["sc"] > 1 and a["ergopmi"] > 1


def test_elasticity_recovers_known_slope():
    import run_extension
    rng = np.random.default_rng(2)
    deg = np.repeat([10.0, 20.0, 40.0, 80.0], 5)
    snr = 3.0 * deg ** 0.8 * np.exp(rng.normal(scale=0.01, size=deg.size))
    beta, lo, hi = run_extension.elasticity(deg, snr, deg, np.random.default_rng(0), reps=500)
    assert abs(beta - 0.8) < 0.02 and lo < 0.8 < hi


def test_runner_refuses_without_seal_and_on_existing_output(tmp_path):
    import run_extension
    with pytest.raises(SystemExit):
        run_extension.require_seal(str(tmp_path))
    out = tmp_path / "results" / "extension"
    out.mkdir(parents=True)
    (out / "graphs.jsonl").write_text("x\n")
    with pytest.raises(FileExistsError):
        run_extension.open_outputs(str(out))


def test_cell_and_analysis_end_to_end_on_tiny_sizes(tmp_path, monkeypatch):
    import json
    import run_extension
    monkeypatch.setattr(run_extension, "CELLS", [("log", 40), ("log", 80), ("linear", 40), ("linear", 80)])
    monkeypatch.setattr(run_extension, "SEEDS", range(3))
    monkeypatch.setattr(run_extension, "BOOT_REPS", 50)
    run_extension.open_outputs(str(tmp_path))
    for regime, n in run_extension.CELLS:
        run_extension.run_cell(regime, n, str(tmp_path))
    summary = run_extension.analyse(str(tmp_path))
    assert summary["graphs_total"] == 12
    assert summary["primary"]["graphs"] == 6
    assert summary["elasticity"]["log-sc"]["outcome"] in {"supported", "steady", "inconclusive"}
    assert json.loads((tmp_path / "summary.json").read_text())["primary"] == summary["primary"]
