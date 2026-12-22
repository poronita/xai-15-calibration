"""Sanity checks. Run with: python -m unittest -v"""
import unittest

import matplotlib
matplotlib.use("Agg")
import numpy as np
import pandas as pd

from experiment import *


class Checks(unittest.TestCase):
    def test_perfect_calibration_has_zero_error(self):
        y = np.array([0, 1, 0, 1])
        self.assertAlmostEqual(expected_calibration_error(y, np.full(4, 0.5)), 0.0)

    def test_run_gives_a_finite_table(self):
        table, _ = run()
        self.assertGreater(len(table), 0)
        numbers = table.select_dtypes("number").to_numpy(dtype=float)
        self.assertTrue(np.isfinite(numbers).all())


if __name__ == "__main__":
    unittest.main()
