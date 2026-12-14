"""The Explore page's market-model box: random markets at the plan's growth rate, resampled S&P 500 history, or a real crash's first years
followed by the plan's own growth rate."""

import random
import unittest

from source.common import db, demo_data
from source.reporting.aggregate import build_summary
from source.reporting.monte_carlo import run_simulation
from source.reporting.monte_carlo.stress_test import CRASH_WINDOW_YEARS, SIMULATION_MODEL_KEYS, crash_start_returns
from tests.test_dashboard import DashboardTestCase


class TestForcedReturns(unittest.TestCase):
    def run_it(self, forced=None, expected=0.06, vol=0.0):
        a = {"expected_return": str(expected), "return_volatility": str(vol), "plan_horizon_years": "10", "iterations": "20",
             "inflation_rate": "0.0", "current_year": "2026"}
        return run_simulation(starting_balance=1_000_000.0, expenses=[], assumptions=a, income=[], rng=random.Random(1), forced_returns=forced)

    def test_the_forced_years_are_replayed_then_the_growth_rate_takes_over(self):
        r = self.run_it(forced=[-0.5, 0.0])
        first = r["median_ending_balance"]
        # -50%, 0%, then 8 years at 6% with no ups and downs and no spending
        self.assertAlmostEqual(first, 1_000_000 * 0.5 * 1.06 ** 8, delta=1.0)
        self.assertEqual(r["method"], "gaussian_after_crash")
        self.assertEqual(self.run_it()["method"], "gaussian")

    def test_a_forced_run_is_not_served_from_the_unforced_runs_cache(self):
        self.assertNotEqual(self.run_it()["median_ending_balance"], self.run_it(forced=[-0.4])["median_ending_balance"])

    def test_crash_windows_are_real_recorded_years(self):
        gd = crash_start_returns(1929)
        self.assertEqual(len(gd), CRASH_WINDOW_YEARS)
        self.assertAlmostEqual(gd[2], -0.4334)
        self.assertEqual(len(crash_start_returns(2026)), 1)     # stops where the record stops


class TestMarketModelBox(DashboardTestCase):
    def setUp(self):
        demo_data.seed_sample_household()
        db.set_simulation_model("random")

    def tearDown(self):
        db.set_simulation_model("random")

    def page(self):
        return self._get("/monte-carlo.html").read().decode()

    def test_the_default_is_random_markets_and_every_model_is_offered(self):
        page = self.page()
        self.assertIn('<select name="model"', page)
        for key in SIMULATION_MODEL_KEYS:
            self.assertIn(f'value="{key}"', page)
        self.assertIn('value="random" selected', page)
        self.assertIn("Every future is drawn from your Expected yearly growth", page)

    def test_picking_a_crash_is_remembered_and_explained(self):
        status, out = self._post("/api/simulation-model", {"key": "crash_1929"})
        self.assertEqual((status, out["key"]), (200, "crash_1929"))
        page = self.page()
        self.assertIn('value="crash_1929" selected', page)
        self.assertIn("real Great Depression returns for its first 5 years", page)
        self.assertIn("then grows at your", page)

    def test_picking_the_resampled_history_says_the_growth_rate_is_not_used(self):
        self._post("/api/simulation-model", {"key": "sp500"})
        self.assertIn("your growth rate is not used here", self.page())

    def test_the_chosen_model_changes_the_numbers_on_the_page(self):
        a = self.page()
        self._post("/api/simulation-model", {"key": "crash_1929"})
        b = self.page()
        self.assertNotEqual(a.split("Typical case")[1][:80], b.split("Typical case")[1][:80])

    def test_an_unknown_model_is_refused_and_a_stale_choice_falls_back_to_random(self):
        status, _ = self._post("/api/simulation-model", {"key": "nope"})
        self.assertEqual(status, 400)
        db.set_meta("simulation_model", "gone")
        self.assertIn('value="random" selected', self.page())


if __name__ == "__main__":
    unittest.main()
