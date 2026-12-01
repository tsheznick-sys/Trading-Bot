"""Tests for the GG33 Universal Day mirror.

Run:  python3 -m unittest test_gg33 -v   (from the tradevisorai/ folder)
      python3 test_gg33.py

These pin the exact numbers the Pine Script must produce. If Pine and Python
ever disagree, these tests are the reference.
"""

import unittest

from gg33 import (
    day_color,
    describe,
    is_lp3_resonance,
    life_path,
    reduce_master,
    universal_day,
)


class TestReduceMaster(unittest.TestCase):
    def test_single_digits_unchanged(self):
        for n in range(1, 10):
            self.assertEqual(reduce_master(n), n)

    def test_masters_preserved(self):
        self.assertEqual(reduce_master(11), 11)
        self.assertEqual(reduce_master(22), 22)
        self.assertEqual(reduce_master(33), 33)

    def test_digit_sum_reduction(self):
        self.assertEqual(reduce_master(10), 1)
        self.assertEqual(reduce_master(13), 4)
        self.assertEqual(reduce_master(21), 3)
        self.assertEqual(reduce_master(29), 11)  # reduces INTO a Master
        self.assertEqual(reduce_master(38), 11)  # 3+8=11, preserved
        self.assertEqual(reduce_master(39), 3)   # 3+9=12 -> 3
        self.assertEqual(reduce_master(64), 1)   # 6+4=10 -> 1

    def test_life_path_3_birthdate(self):
        # 04/09/2006 -> 0+4+0+9+2+0+0+6 = 21 -> 3
        self.assertEqual(life_path(2006, 4, 9), 3)


class TestUniversalDay(unittest.TestCase):
    def test_today_2026_12_01_is_neutral_5(self):
        # YYYYMMDD digits sum to 14, which reduces to 5.
        self.assertEqual(universal_day(2026, 12, 1), 5)
        self.assertEqual(day_color(2026, 12, 1), "Neutral")

    def test_full_calendar_date_is_summed_directly(self):
        # 2026-01-09 has a direct date-digit sum of 20 -> 2; this guards
        # against changing to a staged Universal Year/Month calculation.
        self.assertEqual(universal_day(2026, 1, 9), 2)

    def test_universal_3_green_with_lp3_resonance(self):
        # YYYYMMDD digits sum to 21, which reduces to 3.
        self.assertEqual(universal_day(2026, 12, 8), 3)
        self.assertEqual(day_color(2026, 12, 8), "Green")
        self.assertTrue(is_lp3_resonance(2026, 12, 8))

    def test_universal_7_red_caution(self):
        # YYYYMMDD digits sum to 16, which reduces to 7.
        self.assertEqual(universal_day(2026, 12, 3), 7)
        self.assertEqual(day_color(2026, 12, 3), "Red")

    def test_all_master_days_are_green(self):
        # Full YYYYMMDD digit sums reduce to 11, 22, and 33 respectively.
        examples = ((2000, 1, 8, 11), (2000, 9, 29, 22), (2029, 9, 29, 33))
        for year, month, day, expected in examples:
            with self.subTest(universal_day=expected):
                self.assertEqual(universal_day(year, month, day), expected)
                self.assertEqual(day_color(year, month, day), "Green")

    def test_calendar_28_green_override(self):
        # 2026-12-28: Universal 5 (Neutral) but calendar 28 -> Green
        self.assertEqual(universal_day(2026, 12, 28), 5)
        self.assertEqual(day_color(2026, 12, 28), "Green")

    def test_red_overrides_calendar_28(self):
        # 2026-05-28 digits sum to 25 -> 7 (Red) AND calendar 28.
        # Documented precedence: Red (caution) wins over non-Master Green.
        self.assertEqual(universal_day(2026, 5, 28), 7)
        self.assertEqual(day_color(2026, 5, 28), "Red")

    def test_universal_8_green(self):
        # YYYYMMDD digits sum to 17, which reduces to 8.
        self.assertEqual(universal_day(2026, 12, 4), 8)
        self.assertEqual(day_color(2026, 12, 4), "Green")

    def test_describe_shape(self):
        info = describe(2026, 12, 8)
        self.assertEqual(info["universal_day"], 3)
        self.assertEqual(info["color"], "Green")
        self.assertTrue(info["is_lp3_resonance"])
        self.assertIn("Full", info["strength"])


if __name__ == "__main__":
    unittest.main(verbosity=2)
