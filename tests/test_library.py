import unittest
from datetime import date
from io import BytesIO
from PIL import Image
from utils.time_util import make_date_info
from services.calendar_studio.themes import CalendarTheme
from services.calendar_studio.themes.library import LibraryRenderer, ROMAN, MONTH_COLORS
from services.calendar_studio.exporter import export_png, MONTH_W, MONTH_H


class Surface:
    def __init__(self): self.faces = []; self.halos = []; self.labels = []
    def filled_polygon(self, *args): self.faces.append(args)
    def polygon(self, *args): self.halos.append(args)
    def text(self, *args): self.labels.append(args)


class LibraryTests(unittest.TestCase):
    def test_sunday_first_roman(self):
        for d, expected in enumerate(("II", "III", "IV", "V", "VI", "VII", "I"), 4):
            surface = Surface()
            LibraryRenderer().render_surface(surface, make_date_info(2027, 1, d), 90, 90, 180)
            self.assertEqual(surface.labels[0][0], expected)

    def test_dates(self):
        for m in range(1, 13):
            for d in range(1, 8):
                info = make_date_info(2027, m, d)
                s = Surface()
                LibraryRenderer().render_surface(s, info, 90, 90, 180)
                self.assertEqual(s.labels[0][0], ROMAN[info.week_day])
                self.assertEqual(s.labels[1][0], d)
                self.assertEqual(s.faces[0][2], MONTH_COLORS[m-1])
                self.assertEqual(len(s.faces), 32)
                self.assertTrue(
                    all(0 <= v <= 180 for f in s.faces for p in f[0] for v in p))

    def test_blank_birthday_order(self):
        s = Surface()
        r = LibraryRenderer()
        r.render_surface(s, make_date_info(2027, 6, 0), 90, 90, 180)
        self.assertFalse(s.faces or s.labels)
        r.render_surface(s, make_date_info(
            2027, 6, 1, date(1996, 6, 1)), 90, 90, 180)
        self.assertEqual(s.faces[0][2], '#FFD166')
        self.assertEqual(list(CalendarTheme)[-3:], [
                         CalendarTheme.LIBRARY, CalendarTheme.CYBERNETIC, CalendarTheme.MINIMALIST])

    def test_year(self):
        with Image.open(BytesIO(export_png(2027, None, CalendarTheme.LIBRARY, date(1996, 6, 1)))) as img:
            self.assertEqual(img.size, (3*MONTH_W, 4*MONTH_H+90))
