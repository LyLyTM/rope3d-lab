import unittest
from fractions import Fraction as F

import rope3d_lab as lab


class TestRope3d(unittest.TestCase):
    def test_failure_rates(self):
        c = lab.failure_census()
        self.assertEqual(c["LIBERO"]["failure"], F(1))
        self.assertEqual(c["LIBERO-Plus"]["failure"], F(147, 5))   # 29.4
        self.assertEqual(c["RoboTwin 2.0"]["failure"], F(77, 10))  # 7.7

    def test_odds(self):
        c = lab.failure_census()
        self.assertEqual(c["LIBERO"]["odds"], F(99))
        self.assertEqual(c["LIBERO-Plus"]["odds"], F(353, 147))
        self.assertEqual(c["RoboTwin 2.0"]["odds"], F(923, 77))

    def test_libero_vs_plus(self):
        g = lab.pairwise_gaps()["LIBERO vs LIBERO-Plus"]
        self.assertEqual(g["point_gap"], F(142, 5))          # 28.4
        self.assertEqual(g["failure_ratio"], F(147, 5))      # 29.4x failures
        self.assertEqual(g["success_retained"], F(353, 495))

    def test_robotwin_vs_plus(self):
        g = lab.pairwise_gaps()["RoboTwin 2.0 vs LIBERO-Plus"]
        self.assertEqual(g["point_gap"], F(217, 10))         # 21.7
        self.assertEqual(g["failure_ratio"], F(294, 77))

    def test_summary(self):
        s = lab.summary_stats()
        self.assertEqual(s["mean"], F(873, 10))              # 87.3 exactly
        self.assertEqual(s["median"], F(923, 10))
        self.assertEqual(s["range_points"], F(142, 5))

    def test_rounding_interval(self):
        lo, hi = lab.rounding_interval(lab.LIBERO)
        self.assertEqual((lo, hi), (F(1979, 20), F(1981, 20)))

    def test_min_denominators(self):
        # 99.0% needs at least 96 episodes (95/96); 70.6% fits 12/17;
        # 92.3% fits 12/13 -- abstract prints no episode counts.
        self.assertEqual(lab.min_denominator(lab.LIBERO), (96, 95))
        self.assertEqual(lab.min_denominator(lab.LIBERO_PLUS), (17, 12))
        self.assertEqual(lab.min_denominator(lab.ROBOTWIN), (13, 12))

    def test_se_toy_shrinks(self):
        self.assertGreater(lab.se_toy(lab.LIBERO_PLUS, 100),
                           lab.se_toy(lab.LIBERO_PLUS, 1000))
        self.assertAlmostEqual(lab.se_toy(lab.LIBERO, 100), 0.995, places=2)

    def test_visibility_factorial_unnumbered(self):
        v = lab.visibility_factorial()
        self.assertEqual(v["cells"], 4)
        self.assertEqual(v["cells_numbered_in_abstract"], 0)
        self.assertEqual(v["paradigms"], 3)

    def test_shared_basis_is_relative(self):
        self.assertAlmostEqual(lab.equivariance_error(1.0, 1.0), 0.0, places=12)
        self.assertAlmostEqual(lab.equivariance_error(2.5, 2.5), 0.0, places=12)

    def test_heterogeneous_basis_breaks_relative(self):
        self.assertGreater(lab.equivariance_error(1.0, 0.5), 0.1)

    def test_gain_bounds(self):
        g = lab.gain_bounds()
        self.assertEqual(g["LIBERO"]["headroom_above"], F(1))
        self.assertEqual(g["LIBERO-Plus"]["headroom_above"], F(147, 5))
        self.assertEqual(g["LIBERO"]["gain_points_in"], (F(0), F(99)))


if __name__ == "__main__":
    unittest.main()
