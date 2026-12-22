"""Reliability before and after isotonic calibration."""
import matplotlib.pyplot as plt
import numpy as np
import pandas as pd
from sklearn.calibration import CalibratedClassifierCV
from sklearn.datasets import make_classification
from sklearn.ensemble import RandomForestClassifier
from sklearn.metrics import brier_score_loss, log_loss
from sklearn.model_selection import train_test_split

SEED = 43


def expected_calibration_error(y, p, bins=10):
    which = np.minimum((p * bins).astype(int), bins - 1)
    err = 0.0
    for b in range(bins):
        m = which == b
        if m.any():
            err += m.mean() * abs(y[m].mean() - p[m].mean())
    return float(err)


def run():
    X, y = make_classification(6000, n_features=20, n_informative=6, flip_y=0.08, random_state=SEED)
    Xtr, Xte, ytr, yte = train_test_split(X, y, random_state=SEED)
    models = {"forest": RandomForestClassifier(150, random_state=SEED),
              "forest + isotonic": CalibratedClassifierCV(
                  RandomForestClassifier(150, random_state=SEED), method="isotonic", cv=3)}
    rows, fig = [], plt.figure(figsize=(6, 6))
    ax = fig.gca()
    ax.plot([0, 1], [0, 1], "k--", lw=1)
    for name, m in models.items():
        p = m.fit(Xtr, ytr).predict_proba(Xte)[:, 1]
        rows.append({"model": name, "ece": expected_calibration_error(yte, p),
                     "brier": brier_score_loss(yte, p), "log_loss": log_loss(yte, p)})
        which = np.minimum((p * 10).astype(int), 9)
        pts = [(p[which == b].mean(), yte[which == b].mean()) for b in range(10) if (which == b).any()]
        ax.plot(*zip(*pts), "o-", label=name)
    ax.legend()
    ax.set_xlabel("predicted")
    ax.set_ylabel("observed")
    return pd.DataFrame(rows), fig


if __name__ == "__main__":
    from report import save

    save(*run())
