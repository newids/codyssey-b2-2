import unittest

from src.toolkit.date_utils import days_between, format_day_first, is_weekend


class TestDaysBetween(unittest.TestCase):
    def test_counts_days(self):
        self.assertEqual(days_between("2026-11-01", "2026-11-28"), 27)

    def test_negative_when_end_before_start(self):
        self.assertEqual(days_between("2026-11-28", "2026-11-01"), -27)

    def test_raises_on_invalid_format(self):
        with self.assertRaises(ValueError):
            days_between("2026/11/01", "2026-11-28")


class TestIsWeekend(unittest.TestCase):
    def test_saturday_is_weekend(self):
        self.assertTrue(is_weekend("2026-11-28"))

    def test_friday_is_not_weekend(self):
        self.assertFalse(is_weekend("2026-11-27"))


class TestFormatDayFirst(unittest.TestCase):
    def test_formats_day_month_year(self):
        self.assertEqual(format_day_first("2026-11-28"), "28/11/2026")
