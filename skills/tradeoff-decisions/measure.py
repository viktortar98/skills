#!/usr/bin/env python3
"""Posterior draws for a repeated measurement, and the value of a further measurement.

    fit(rows, ...)               -> posterior draws of log y = mu + alpha_round + beta_option + eps
    evsi(loss, predict, ...)     -> expected value of sample information of one candidate action

`python3 measure.py` runs the self-test. Needs numpy.
"""
import numpy as np


def fit(rows, *, mu_prior, tau_round, tau_option, sigma_range, baseline=None,
        draws=4000, seed=0):
    """Fit log(value) = mu + alpha_round + beta_option + eps, eps ~ Normal(0, sigma^2).

    rows: (round, option, value) with value > 0. Rounds are the independent samples.
    mu_prior: (mean, sd) of the intercept mu, on the log scale. Without an intercept the round
        effects would have to absorb the overall level and every ratio comes out wrong.
    tau_round, tau_option: prior sds of round and option effects (log scale).
    baseline: an option whose beta is fixed at 0; otherwise every option is Normal(0, tau_option).
    sigma_range: (lo, hi) of a log-uniform prior on sigma, integrated on a grid.

    The priors are arguments without defaults: write them, with their reasons, before the runs.
    Returns draws: {"options", "rounds", "mu", "alpha", "beta", "sigma"}; beta[:, j] is the log
    ratio of option j (to the baseline, or to the mean level).
    """
    rows = list(rows)
    options = sorted({r[1] for r in rows}, key=str)
    rounds = sorted({r[0] for r in rows}, key=str)
    free = [o for o in options if o != baseline]
    R, F = len(rounds), len(free)
    X = np.zeros((len(rows), 1 + R + F))
    X[:, 0] = 1
    for i, (r, o, _) in enumerate(rows):
        X[i, 1 + rounds.index(r)] = 1
        if o != baseline:
            X[i, 1 + R + free.index(o)] = 1
    y = np.log([r[2] for r in rows])
    m0 = np.zeros(X.shape[1])
    m0[0] = mu_prior[0]
    prior_var = np.r_[mu_prior[1] ** 2, np.full(R, tau_round ** 2), np.full(F, tau_option ** 2)]

    # Given sigma the posterior of the linear terms is normal; sigma is integrated on a log grid
    # through its marginal likelihood y ~ Normal(X m0, X V0 X' + sigma^2 I).
    grid = np.exp(np.linspace(*np.log(sigma_range), 200))
    S0 = X @ np.diag(prior_var) @ X.T
    logp = []
    for s in grid:
        C = S0 + s ** 2 * np.eye(len(y))
        _, logdet = np.linalg.slogdet(C)
        d = y - X @ m0
        logp.append(-0.5 * (logdet + d @ np.linalg.solve(C, d)))
    w = np.exp(np.array(logp) - max(logp))
    rng = np.random.default_rng(seed)
    sig = rng.choice(grid, size=draws, p=w / w.sum())

    theta = np.empty((draws, X.shape[1]))
    for s in np.unique(sig):
        idx = np.flatnonzero(sig == s)
        prec = X.T @ X / s ** 2 + np.diag(1 / prior_var)
        cov = np.linalg.inv(prec)
        mean = cov @ (X.T @ y / s ** 2 + m0 / prior_var)
        theta[idx] = rng.multivariate_normal(mean, cov, size=len(idx))
    beta = np.zeros((draws, len(options)))
    for j, o in enumerate(free):
        beta[:, options.index(o)] = theta[:, 1 + R + j]
    return {"options": options, "rounds": rounds, "mu": theta[:, 0],
            "alpha": theta[:, 1:1 + R], "beta": beta, "sigma": sig}


def evsi(loss, predict, *, outer=2000, seed=0):
    """Expected value of sample information of one candidate measurement action.

    loss: array (draws, options), the loss of each option in each posterior draw (lower is
        better). It may hold more than measured quantities, such as an uncertain exchange rate
        between two axes drawn per draw.
    predict: function(draw_index) -> (mean, cov) of the candidate action's data under that draw.
        For a new round of runs of options J under `fit`: mean = mu + beta[J],
        cov = sigma^2 I + tau_round^2 (one shared new round effect).
    Returns (evsi, current_expected_loss). Compare evsi with the action's cost in the loss's
    unit. The posterior after each simulated outcome is the draws reweighted by its likelihood,
    leaving out the draw that generated it, so that the value is not overstated.
    """
    loss = np.asarray(loss, float)
    S = loss.shape[0]
    now = loss.mean(0).min()
    rng = np.random.default_rng(seed)
    pred = [predict(s) for s in range(S)]
    means = np.array([np.atleast_1d(m) for m, _ in pred])
    covs = np.array([np.atleast_2d(c) for _, c in pred])
    inv = np.linalg.inv(covs)
    logdet = np.linalg.slogdet(covs)[1]
    after = []
    for s in rng.integers(S, size=outer):
        y = rng.multivariate_normal(means[s], covs[s])
        d = y - means
        lw = -0.5 * (logdet + np.einsum("si,sij,sj->s", d, inv, d))
        lw[s] = -np.inf
        w = np.exp(lw - lw.max())
        after.append((w @ loss / w.sum()).min())
    return now - float(np.mean(after)), float(now)


def _self_test():
    rng = np.random.default_rng(1)
    true = {"a": 0.0, "b": np.log(1.10), "c": np.log(0.80), "d": 0.0}
    rows = []
    for r in range(3):
        drift = rng.normal(0, 0.02)
        for o, b in true.items():
            if r == 2 and o == "d":
                continue  # unbalanced on purpose
            rows.append((r, o, float(np.exp(4.27 + drift + b + rng.normal(0, 0.005)))))
    f = fit(rows, mu_prior=(4, 2), tau_round=0.05, tau_option=0.5,
            sigma_range=(0.001, 0.2), baseline="a")
    ratio = np.exp(np.median(f["beta"], 0))
    for j, o in enumerate(f["options"]):
        assert abs(ratio[j] - np.exp(true[o])) < 0.02, (o, ratio[j])

    # A settled choice is worth nothing to measure again; an unsettled one is worth something.
    loss = -f["beta"]  # maximise the measured quantity
    J = [f["options"].index(o) for o in ("b", "c")]
    pred = lambda s: (f["mu"][s] + f["beta"][s, J],
                      f["sigma"][s] ** 2 * np.eye(2) + 0.05 ** 2)
    v, _ = evsi(loss, pred, outer=500)
    assert v < 1e-3, v
    S = 2000
    close = np.c_[rng.normal(0, 0.03, S), rng.normal(0.01, 0.03, S)]  # two options, unsettled
    pred2 = lambda s: (close[s], 0.01 ** 2 * np.eye(2))
    v2, _ = evsi(-close, pred2, outer=500)
    assert v2 > 0.005, v2
    print("self-test passed: ratios", {o: round(float(x), 3) for o, x in zip(f["options"], ratio)},
          f"evsi settled {v:.5f}, unsettled {v2:.4f}")


if __name__ == "__main__":
    _self_test()
