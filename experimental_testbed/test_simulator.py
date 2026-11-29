import tempfile
import unittest
from collections import Counter
from pathlib import Path

from simulator import DATA_STATUS, generate_model, write_csv


class TestFIRSimulator(unittest.TestCase):
    def test_balanced_factorial_cells(self):
        rows = generate_model("target", 7, 123)
        counts = Counter((row["A"], row["B"]) for row in rows)
        self.assertEqual(counts, {(0, 0): 7, (0, 1): 7, (1, 0): 7, (1, 1): 7})

    def test_target_equation(self):
        rows = generate_model("target", 10, 456)
        for row in rows:
            self.assertEqual(row["C_next"], row["A"] ^ row["B"] ^ row["noise"])

    def test_negative_control_equation(self):
        rows = generate_model("negative_control", 10, 789)
        for row in rows:
            self.assertEqual(row["C_next"], row["A"] ^ row["noise"])

    def test_prior_state_is_recorded_but_not_in_transition(self):
        rows = generate_model("target", 10, 999)
        for row in rows:
            self.assertIn(row["C_t"], (0, 1))
            self.assertEqual(row["C_next"], row["A"] ^ row["B"] ^ row["noise"])

    def test_reproducible_and_marked_synthetic(self):
        first = generate_model("target", 5, 42)
        second = generate_model("target", 5, 42)
        self.assertEqual(first, second)
        self.assertTrue(all(row["data_status"] == DATA_STATUS for row in first))

    def test_csv_round_trip_file_creation(self):
        rows = generate_model("target", 2, 1)
        with tempfile.TemporaryDirectory() as tmp:
            path = Path(tmp) / "nested" / "out.csv"
            write_csv(path, rows)
            self.assertTrue(path.exists())
            self.assertIn("SYNTHETIC_SIMULATION_ONLY", path.read_text(encoding="utf-8"))


if __name__ == "__main__":
    unittest.main()
