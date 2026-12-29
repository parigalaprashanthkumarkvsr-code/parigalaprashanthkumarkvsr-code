"""Measure sensitivity to a one-pixel translation on sklearn's digits dataset."""
import json
from pathlib import Path

import numpy as np
from sklearn.datasets import load_digits
from sklearn.metrics import accuracy_score, confusion_matrix, f1_score
from sklearn.model_selection import train_test_split
from sklearn.svm import SVC

DIRECTIONS = {"left": (0, -1), "right": (0, 1), "up": (-1, 0), "down": (1, 0)}


def translate(images, dy, dx):
    """Zero-fill exposed pixels and crop the far edge. Never wrap across borders."""
    padded = np.pad(images, ((0, 0), (1, 1), (1, 1)))
    return padded[:, 1-dy:9-dy, 1-dx:9-dx]


def split(labels):
    return train_test_split(np.arange(len(labels)), test_size=0.2,
                            stratify=labels, random_state=42)


def variants(images):
    return {key: translate(images, *delta) for key, delta in DIRECTIONS.items()}


def score(y, pred):
    return {
        "n": len(y),
        "correct": int(np.sum(y == pred)),
        "accuracy": round(accuracy_score(y, pred), 6),
        "macro_f1": round(f1_score(y, pred, average="macro"), 6),
        "confusion": confusion_matrix(y, pred, labels=np.arange(10)).tolist(),
    }


def experiment():
    data = load_digits()
    images, labels = data.images / 16, data.target
    train, test = split(labels)
    x, y = images[train], labels[train]
    clean, truth = images[test], labels[test]
    views = variants(clean)
    report = {"train_originals": len(train), "test_originals": len(test), "models": {}}
    for name, samples in [("baseline", [x]), ("augmented", [x, *variants(x).values()])]:
        model = SVC(kernel="rbf", C=10, gamma=0.05)
        model.fit(np.concatenate(samples).reshape(-1, 64), np.tile(y, len(samples)))
        predictions = {k: model.predict(v.reshape(-1, 64)) for k, v in views.items()}
        stacked = np.stack(list(predictions.values()))
        clean_pred = model.predict(clean.reshape(-1, 64))
        report["models"][name] = {
            "training_rows": len(train) * len(samples),
            "clean": score(truth, clean_pred),
            "shifted": score(np.tile(truth, len(views)), stacked.ravel()),
            "by_direction": {k: int(np.sum(p == truth)) for k, p in predictions.items()},
            "correct_in_all_five_views": int(np.sum((clean_pred == truth) &
                                                    (stacked == truth).all(axis=0))),
        }
    return report


if __name__ == "__main__":
    results = experiment()
    Path("results.json").write_text(json.dumps(results, indent=2) + "\n", encoding="utf-8")
    for key, metrics in results["models"].items():
        print(key, "clean", f"{metrics['clean']['accuracy']:.2%}",
              "shifted", f"{metrics['shifted']['accuracy']:.2%}",
              "all five correct", metrics["correct_in_all_five_views"])
        print(metrics["by_direction"])
