"""GramErgoPMI and spectral clustering embeddings on a two-community SBM, with the 1D-SNR score.

Reimplemented from arXiv 2109.04526v1: Theorem 1 (ergodic limits), Proposition 1 (PMI minimiser),
Section 4.3 (1D-SNR). No upstream code exists.
"""
import numpy as np
from scipy.linalg import eigh


def regime_params(n, regime):
    if regime == "linear":
        return 0.6, 0.06
    if regime == "log":
        return 9 * np.log(n) / n, 2 * np.log(n) / n
    raise ValueError(regime)


def sample_sbm(n, p, q, rng):
    labels = np.repeat([0, 1], n // 2)
    probs = np.where(labels[:, None] == labels[None, :], p, q)
    upper = np.triu(rng.random((n, n)) < probs, k=1)
    adj = (upper | upper.T).astype(float)
    return adj, labels


def smooth(adj):
    n = adj.shape[0]
    return adj + 1.0 / (10 * n)


def ergodic_limits(adj, w=8, k=5):
    deg = adj.sum(axis=1)
    pi = deg / deg.sum()
    trans = adj / deg[:, None]
    power = np.eye(adj.shape[0])
    walk_sum = np.zeros_like(adj)
    for _ in range(w):
        power = power @ trans
        walk_sum += power
    n_plus = pi[:, None] * walk_sum
    n_minus = k * w * np.outer(pi, pi)
    return n_plus, n_minus


def gram_ergo_pmi(adj, d=2, w=8, k=5):
    """Rank-d PSD projection of X* = ln(n_plus / n_minus): keep the d largest eigenvalues, clipped at 0."""
    n_plus, n_minus = ergodic_limits(adj, w, k)
    x = np.log(n_plus / n_minus)
    x = 0.5 * (x + x.T)
    n = x.shape[0]
    vals, vecs = eigh(x, subset_by_index=[n - d, n - 1])
    return vecs * np.sqrt(np.clip(vals, 0.0, None))


def spectral(adj, d=2):
    deg = adj.sum(axis=1)
    inv_sqrt = 1.0 / np.sqrt(deg)
    lap = inv_sqrt[:, None] * adj * inv_sqrt[None, :]
    n = adj.shape[0]
    _, vecs = eigh(lap, subset_by_index=[n - d, n - 1])
    return vecs * np.sqrt(n)


def snr_1d(emb, labels, unit_direction=True):
    """Section 4.3 1D-SNR. The printed formula projects onto the unnormalised centroid gap, which makes the
    score scale-dependent; unit_direction=True projects onto the unit vector along the gap, as the text describes."""
    a, b = emb[labels == 0], emb[labels == 1]
    diff = a.mean(axis=0) - b.mean(axis=0)
    gap2 = float(diff @ diff)
    direction = diff / np.sqrt(gap2) if unit_direction else diff
    eta_a = direction @ np.cov(a, rowvar=False) @ direction
    eta_b = direction @ np.cov(b, rowvar=False) @ direction
    return float(gap2 / (0.5 * (eta_a + eta_b)))


METHODS = {"ergopmi": gram_ergo_pmi, "sc": spectral}


def one_graph(n, regime, seed, unit_direction=True):
    rng = np.random.default_rng(seed)
    p, q = regime_params(n, regime)
    adj, labels = sample_sbm(n, p, q, rng)
    out = {"mean_degree": float(adj.sum() / n)}
    adj = smooth(adj)
    for m, f in METHODS.items():
        emb = f(adj)
        out[m] = snr_1d(emb, labels, unit_direction)
        out[m + "_printed"] = snr_1d(emb, labels, False)
    return out
