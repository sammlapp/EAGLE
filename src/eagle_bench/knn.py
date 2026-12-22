"""k-nearest-neighbour predictor: a baseline without training, with the interface of the linear probe.

Every column is standardized on the train rows (zero mean, unit variance), neighbours are the k closest train rows in
Euclidean distance, and a prediction is an unweighted summary of their labels. Nothing is fitted and k is fixed, not
tuned. Used through `eagle_bench.probes.evaluate(task, X, knn=k)`, so classes, rows and metrics are those of the linear
probes; 06_location_baseline.py --knn runs it on latitude, longitude and elevation.

    multiclass   share of votes per class; a tie goes to the class with the nearer neighbours. Votes are not
                 class-balanced (the linear probes are), which costs balanced accuracy on rare classes when k > 1
    multilabel   share of the neighbours where the species is present. With k = 1 this is 0 or 1, so the AUROC of a
                 species is (sensitivity + specificity) / 2
    regression   mean of the k nearest train rows that have a value for the target (neighbours differ by target). With
                 k = 1 the neighbour's own noise adds to the error, so R2 can be far below 0 where Spearman is positive
"""

import numpy as np
from scipy.spatial import cKDTree


class KNN:
    """Train rows and labels with .predict / .scores like eagle_als.linear_probe.LinearProbe. `l2` is NaN (no penalty)."""

    l2 = float("nan")

    def __init__(self, X, Y, kind, k, n_classes=None):
        """X: (n, d) finite features. Y: (n,) class indices (multiclass) or (n, m) labels (NaN = not measured, regression)."""
        X = np.asarray(X, float)
        self.mu, sd = X.mean(0), X.std(0)
        self.sd = np.where(sd > 0, sd, 1.0)
        self.X, self.Y, self.kind, self.k = (X - self.mu) / self.sd, np.asarray(Y), kind, k
        if kind == "multiclass":
            self.Y = np.eye(n_classes)[self.Y]

    def _neighbours(self, Q, rows):
        """(n_query, k) indices into the train rows of the nearest members of `rows`, nearest first."""
        k = min(self.k, len(rows))
        idx = cKDTree(self.X[rows]).query(Q, k=k)[1].reshape(len(Q), k)
        return rows[idx]

    def scores(self, X):
        """(n, m) vote shares (multiclass, multilabel) or mean target values (regression)."""
        Q = (np.asarray(X, float) - self.mu) / self.sd
        if self.kind == "regression":
            known = np.isfinite(self.Y)
            return np.stack([self.Y[self._neighbours(Q, np.flatnonzero(known[:, j])), j].mean(1)
                             for j in range(self.Y.shape[1])], 1)
        idx = self._neighbours(Q, np.arange(len(self.X)))
        w = np.ones(idx.shape[1])
        if self.kind == "multiclass":  # tiny preference for nearer neighbours: only decides ties
            w += 1e-3 * np.linspace(1, 0, len(w)) / len(w)
        out = np.zeros((len(Q), self.Y.shape[1]))
        for r in range(idx.shape[1]):  # one neighbour rank at a time, to keep memory at (n_query, m)
            out += w[r] * self.Y[idx[:, r]]
        return out / w.sum()

    def predict(self, X):
        """Class index (multiclass), otherwise the scores."""
        s = self.scores(X)
        return s.argmax(1) if self.kind == "multiclass" else s
