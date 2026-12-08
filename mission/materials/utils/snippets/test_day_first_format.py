

class TestFormatDayFirst(unittest.TestCase):
    def test_formats_day_month_year(self):
        self.assertEqual(format_day_first("2026-11-28"), "28/11/2026")
