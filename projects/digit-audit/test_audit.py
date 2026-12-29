import unittest
import numpy as np
from sklearn.datasets import load_digits
from audit import experiment, split, variants


class TestAudit(unittest.TestCase):
    def test_no_wrap(self):
        images = np.zeros((1, 8, 8))
        images[0, 0, 0] = 1
        moved = variants(images)
        self.assertEqual(moved["left"].sum() + moved["up"].sum(), 0)
        self.assertEqual(moved["right"][0, 0, 1], 1)
        self.assertEqual(moved["down"][0, 1, 0], 1)
        self.assertEqual(images[0, 0, 0], 1)

    def test_disjoint_split(self):
        y = load_digits().target
        train, test = split(y)
        self.assertFalse(set(train) & set(test))
        self.assertEqual(len(train) + len(test), len(y))
        self.assertEqual(len(set(y[test])), 10)

    def test_metrics(self):
        report = experiment()
        n = report["test_originals"]
        for model in report["models"].values():
            self.assertEqual(model["clean"]["n"], n)
            self.assertEqual(model["shifted"]["n"], 4*n)
            self.assertEqual(sum(model["by_direction"].values()), model["shifted"]["correct"])
            for mode in ("clean", "shifted"):
                metrics = model[mode]
                matrix = np.array(metrics["confusion"])
                self.assertEqual(matrix.sum(), metrics["n"])
                self.assertEqual(matrix.trace(), metrics["correct"])


if __name__ == "__main__":
    unittest.main()
