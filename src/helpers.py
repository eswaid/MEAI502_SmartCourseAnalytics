"""Shared helpers used across the notebooks.

The notebooks define these functions inline, so each one runs on its own.
This module is the documented reference copy; the logic is the same as in
Notebooks 03b to 10. Notebooks 02 and 03 use earlier variants of save_new
(02 takes a file name; 03 accepts an existing file if it is identical).
"""

import json

import numpy as np
from sklearn.metrics import (average_precision_score, f1_score, precision_recall_curve,
                             precision_score, recall_score, roc_auc_score)

_EXISTS = "{} already exists. Rename or remove it on purpose before rerunning."


def save_new(df, path):
    """Save a DataFrame as CSV (no index), but never overwrite a file.

    Raises FileExistsError if `path` (a pathlib.Path) already exists.
    """
    if path.exists():
        raise FileExistsError(_EXISTS.format(path.name))
    df.to_csv(path, index=False)
    print(f"Saved {path.name} ({len(df)} rows)")


def save_new_json(obj, path):
    """Save an object as indented JSON, but never overwrite a file.

    Raises FileExistsError if `path` (a pathlib.Path) already exists.
    """
    if path.exists():
        raise FileExistsError(_EXISTS.format(path.name))
    path.write_text(json.dumps(obj, indent=2))
    print(f"Saved {path.name}")


def save_new_text(text, path):
    """Save a string as a UTF-8 text file, but never overwrite a file.

    Raises FileExistsError if `path` (a pathlib.Path) already exists.
    """
    if path.exists():
        raise FileExistsError(_EXISTS.format(path.name))
    path.write_text(text, encoding="utf-8")
    print(f"Saved {path.name} ({len(text.splitlines())} lines)")


def f1_threshold(y_true, score):
    """Return the score threshold that gives the highest F1.

    Call it on out-of-fold predictions of the training fold only, never on
    the test fold. A course is flagged when its score is >= the threshold.
    """
    p, r, t = precision_recall_curve(y_true, score)
    f1 = 2 * p[:-1] * r[:-1] / np.maximum(p[:-1] + r[:-1], 1e-12)
    return t[int(np.argmax(f1))]


def metrics(y_true, score, t):
    """Return PR-AUC, ROC-AUC, precision, recall and F1 as a dict.

    PR-AUC (average precision) and ROC-AUC use the scores; the other three
    use the decision `score >= t`.
    """
    pred = (score >= t).astype(int)
    return {"PR_AUC": average_precision_score(y_true, score), "ROC_AUC": roc_auc_score(y_true, score),
            "precision": precision_score(y_true, pred, zero_division=0),
            "recall": recall_score(y_true, pred, zero_division=0), "F1": f1_score(y_true, pred, zero_division=0)}
