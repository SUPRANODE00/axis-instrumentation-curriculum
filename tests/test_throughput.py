import unittest
from labs.lab_02_kinetic_throughput_bench.calculate_coefficient import calculate_kappa

class TestThroughputLogic(unittest.TestCase):
    def test_kappa_calculation(self):
        # Test if phi=50 yields kappa=0.925 (based on current NORM_CONSTANT)
        self.assertAlmostEqual(calculate_kappa(50), 0.925, places=3)

if __name__ == '__main__':
    unittest.main()
