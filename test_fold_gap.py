import json
import subprocess
import sys
import unittest
from pathlib import Path

from fold_gap import plan


class FoldGapTests(unittest.TestCase):
    def test_exact_boundary(self):
        self.assertEqual(plan(8, 4, 2, 2), [
            {"fold": 1, "train": [0, 4], "gap": [4, 6], "test": [6, 8]}])

    def test_expanding_and_default_stride(self):
        folds = plan(13, 4, 3, 1)
        self.assertEqual([r["train"] for r in folds], [[0, 4], [0, 7]])
        self.assertEqual([r["test"] for r in folds], [[5, 8], [8, 11]])

    def test_sliding_and_custom_stride(self):
        folds = plan(11, 4, 2, 1, 2, "sliding")
        self.assertEqual([r["train"] for r in folds], [[0, 4], [2, 6], [4, 8]])
        self.assertEqual(folds[-1]["test"], [9, 11])

    def test_no_overlap_within_fold(self):
        for fold in plan(30, 5, 3, 2, 1, "sliding"):
            a, b = fold["train"]
            c, d = fold["test"]
            self.assertEqual(b + 2, c)
            self.assertTrue(0 <= a < b <= c < d <= 30)

    def test_invalid_arguments(self):
        for args in [(5, 4, 2), (10, 0, 2), (10, 4, 2, -1), (10, 4, 2, 0, 0)]:
            with self.subTest(args=args), self.assertRaises(ValueError):
                plan(*args)

    def test_cli(self):
        command = [sys.executable, str(Path(__file__).with_name("fold_gap.py")),
                   "--groups", "8", "--train", "4", "--test", "2"]
        run = subprocess.run(command, capture_output=True, text=True)
        self.assertEqual(run.returncode, 0, run.stderr)
        self.assertEqual(json.loads(run.stdout), plan(8, 4, 2))
        error = subprocess.run(command + ["--gap", "3"], capture_output=True, text=True)
        self.assertEqual(error.returncode, 2)
        self.assertEqual(error.stdout, "")
        self.assertIn("complete fold", error.stderr)


if __name__ == "__main__":
    unittest.main()
