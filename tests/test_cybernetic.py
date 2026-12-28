import unittest
from datetime import date
from io import BytesIO
from PIL import Image
from utils.time_util import make_date_info
from services.calendar_studio.themes import CalendarTheme
from services.calendar_studio.themes.cybernetic import CyberneticRenderer, MONTH_COLORS
from services.calendar_studio.exporter import export_png, MONTH_W, MONTH_H


class Surface:
    def __init__(self): self.faces = []; self.disks = []; self.halos = []
    def filled_polygon(self, *args): self.faces.append(args)
    def polygon(self, *args): self.halos.append(args)
    def disk(self, *args): self.disks.append(args)


class CyberneticTests(unittest.TestCase):
    def test_weekdays_and_colors(self):
        for m in range(1, 13):
            for d in range(1, 8):
                s = Surface()
                CyberneticRenderer().render_surface(s, make_date_info(2027, m, d), 90, 90, 180)
                self.assertEqual(len(s.disks), 8)
                self.assertEqual(s.halos[0][1][3:], MONTH_COLORS[m-1][1:])
                self.assertTrue(
                    all(0 <= v <= 180 for f in s.faces for p in f[0] for v in p))

    def test_birthday_and_blank(self):
        s = Surface()
        r = CyberneticRenderer()
        r.render_surface(s, make_date_info(2027, 6, 0), 90, 90, 180)
        self.assertFalse(s.faces)
        r.render_surface(s, make_date_info(
            2027, 6, 1, date(1996, 6, 1)), 90, 90, 180)
        self.assertEqual(s.halos[0][1][3:], 'FFD166')
        self.assertEqual(
            list(CalendarTheme)[-2:], [CalendarTheme.CYBERNETIC, CalendarTheme.MINIMALIST])

    def test_annual(self):
        with Image.open(BytesIO(export_png(2027, None, CalendarTheme.CYBERNETIC, date(1996, 6, 1)))) as im:
            self.assertEqual(im.size, (3*MONTH_W, 4*MONTH_H+90))
