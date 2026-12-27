import math
import unittest

from benchmark import BLOCK, share, slices


class Benchmark(unittest.TestCase):
    def test_every_slice_is_counted_once(self):
        for size in (1, 2, 6, 7):
            parts = [share(rank, size, 100) for rank in range(size)]
            self.assertEqual([i for a, b in parts for i in range(a, b)], list(range(100)))

    def test_the_parts_add_up_to_pi(self):
        total = 2 * BLOCK + 3  # more than one block, and not an even split
        pi = sum(slices(*share(rank, 3, total), total) for rank in range(3))
        self.assertAlmostEqual(pi, math.pi, places=11)


if __name__ == "__main__":
    unittest.main()
