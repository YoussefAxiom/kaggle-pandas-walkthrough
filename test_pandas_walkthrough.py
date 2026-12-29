"""Tests for pandas_walkthrough.py. Run with: python -m unittest -v"""
import unittest

from pandas_walkthrough import (
    add_region_column,
    best_per_country,
    cheapest_three,
    fill_missing_prices,
    fruity_share,
    load_reviews,
    points_summary,
)


class TestPandasWalkthrough(unittest.TestCase):
    def setUp(self):
        self.df = load_reviews()

    def test_load(self):
        self.assertEqual(len(self.df), 8)
        self.assertIn("description", self.df.columns)

    def test_cheapest_three(self):
        cheapest = cheapest_three(self.df)
        self.assertEqual(cheapest.iloc[0]["country"], "France")

    def test_points_summary(self):
        summary = points_summary(self.df)
        self.assertEqual(int(summary["max"]), 97)

    def test_fruity_share(self):
        self.assertGreater(fruity_share(self.df), 0)

    def test_best_per_country(self):
        best = best_per_country(self.df)
        self.assertEqual(int(best.loc["France", "best_points"]), 97)

    def test_fill_missing_prices(self):
        filled = fill_missing_prices(self.df)
        self.assertEqual(int(filled.price.isna().sum()), 0)

    def test_add_region_column(self):
        merged = add_region_column(self.df)
        self.assertIn("region", merged.columns)
        self.assertNotIn("province", merged.columns)


if __name__ == "__main__":
    unittest.main()
