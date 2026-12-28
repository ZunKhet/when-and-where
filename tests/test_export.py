import unittest
from datetime import date, datetime, timezone
from io import BytesIO
from PIL import Image
from utils.time_util import make_date_info, CALENDAR_ENGINE, picker_calendar_date
from services.calendar_studio.themes import CalendarTheme
from services.calendar_studio.exporter import export_png, MONTH_W, MONTH_H


class ExportTests(unittest.TestCase):
    def test_birthday(self):
        b = date(1996, 6, 1)
        self.assertTrue(make_date_info(2027, 6, 1, b).is_birthday)
        self.assertFalse(make_date_info(2027, 6, 2, b).is_birthday)
        self.assertFalse(make_date_info(2027, 6, 0, b).is_birthday)
        self.assertEqual(len(CALENDAR_ENGINE.get_month(2027, 2)), 6)

    def test_picker_date(self):
        expected = date(1996, 6, 1)
        for value in (expected, datetime(1996, 6, 1),
                      datetime(1996, 5, 31, 17),
                      datetime(1996, 5, 31, 17, tzinfo=timezone.utc)):
            self.assertEqual(picker_calendar_date(value), expected)
        for year in (1996, 2026, 2027, 2030):
            self.assertTrue(make_date_info(year, 6, 1, expected).is_birthday)
            self.assertFalse(make_date_info(year, 5, 31, expected).is_birthday)

    def test_themes(self):
        for theme in CalendarTheme:
            with self.subTest(theme=theme):
                img = Image.open(
                    BytesIO(export_png(2027, 6, theme, date(1996, 6, 1))))
                self.assertEqual(img.size, (MONTH_W, MONTH_H))
                self.assertIn((255, 209, 102), img.getdata())

    def test_alpha_blending(self):
        from services.calendar_studio.exporter import PillowSurface
        image = Image.new("RGB", (20, 20), "#000000")
        surface = PillowSurface(image)
        surface.filled_polygon(
            [(1, 1), (18, 1), (18, 18), (1, 18)], "#40FFFFFF", "#FFFFFF")
        self.assertEqual(image.getpixel((10, 10)), (64, 64, 64))
        surface.filled_polygon(
            [(1, 1), (18, 1), (18, 18), (1, 18)], "#40FFFFFF", "#FFFFFF")
        self.assertEqual(image.getpixel((10, 10)), (112, 112, 112))

    def test_year(self):
        img = Image.open(
            BytesIO(export_png(2027, None, CalendarTheme.BOTANICAL)))
        self.assertEqual(img.size, (3*MONTH_W, 4*MONTH_H+90))


if __name__ == '__main__':
    unittest.main()
