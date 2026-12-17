import math
import unittest
from lab import lab22


def same(value, expected):
    if isinstance(expected, (float, int)):
        if not math.isclose(value, expected, rel_tol=1e-9, abs_tol=1e-10):
            raise AssertionError(f"Observed {value}, expected {expected}")
    else:
        for x, y in zip(value, expected, strict=True):
            same(x, y)


class Chapter22(unittest.TestCase):
    def test_experiment(self):
        r = lab22(None)
        same(r['seal']['flips_of_4'], 4)
        same(r['same']['flips_of_4'], 0)


if __name__ == "__main__":
    unittest.main()
