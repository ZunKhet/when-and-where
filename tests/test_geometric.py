import unittest
from datetime import date
from io import BytesIO
from PIL import Image
from utils.time_util import make_date_info
from services.calendar_studio.themes import CalendarTheme
from services.calendar_studio.themes.geometric import GeometricRenderer, MONTH_COLORS, FACE, transform
from services.calendar_studio.themes.base import GOLD
from services.calendar_studio.exporter import export_png, MONTH_W, MONTH_H


class Surface:
    def __init__(self): self.faces = []; self.halos = []; self.labels = []
    def filled_polygon(self, *args): self.faces.append(args)
    def polygon(self, *args): self.halos.append(args)
    def text(self, *args): self.labels.append(args)


class GeometricTests(unittest.TestCase):
    def test_weekdays_and_months(self):
        for m in range(1, 13):
            for d in range(1, 8):
                info = make_date_info(2027, m, d)
                s = Surface()
                GeometricRenderer().render_surface(s, info, 90, 90, 180)
                self.assertEqual(len(s.faces), 56)
                self.assertEqual(len(s.halos), 3)
                self.assertEqual(
                    s.faces[-5][0], transform(FACE, 90, 90, 180, info.week_day))
                self.assertEqual(s.faces[-5][2], MONTH_COLORS[m-1])
                self.assertEqual(s.labels[0][0], d)
                self.assertTrue(
                    all(0 <= v <= 180 for face in s.faces for p in face[0] for v in p))

    def test_birthday_blank_order(self):
        s = Surface()
        r = GeometricRenderer()
        r.render_surface(s, make_date_info(
            2027, 6, 1, date(1996, 6, 1)), 90, 90, 180)
        self.assertEqual(len(s.halos), 21)
        self.assertEqual(s.faces[-5][2], GOLD)
        s = Surface()
        r.render_surface(s, make_date_info(2027, 6, 0), 90, 90, 180)
        self.assertFalse(s.faces or s.halos or s.labels)
        self.assertEqual(list(CalendarTheme)[-1], CalendarTheme.MINIMALIST)

    def test_annual_export(self):
        with Image.open(BytesIO(export_png(2027, None, CalendarTheme.GEOMETRIC, date(1996, 6, 1)))) as img:
            self.assertEqual(img.size, (3*MONTH_W, 4*MONTH_H+90))
