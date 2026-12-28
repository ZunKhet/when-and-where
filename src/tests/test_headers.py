import unittest
from services.calendar_studio.themes import CalendarTheme
from services.calendar_studio.themes.headers import render_header, HEADER_RATIO
from services.calendar_studio.themes.palette import MONTH_COLORS


class HeaderTests(unittest.TestCase):
    def test_all_headers(self):
        for theme in CalendarTheme:
            for month in range(1, 13):
                image = render_header(2026, month, theme, 1086, 150, 6)
                self.assertEqual(image.size, (1086, round(1086*HEADER_RATIO)))
                self.assertIsNotNone(image.getbbox())
                self.assertIn(
                    tuple(bytes.fromhex(MONTH_COLORS[month-1][1:]))+(255,), image.getdata())

    def test_geometric_no_weekday_frames(self):
        image = render_header(2026, 6, 'geometric', 700, 100, 0)
        for col in range(7):
            self.assertIsNone(image.crop(
                (col*100+20, 116, col*100+24, 150)).getbbox())
