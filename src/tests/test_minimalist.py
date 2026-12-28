import math
import unittest
from datetime import date
from io import BytesIO
from PIL import Image
from utils.time_util import make_date_info
from services.calendar_studio.themes.minimalist import MinimalistRenderer, MONTH_COLORS, GOLD
from services.calendar_studio.themes import CalendarTheme
from services.calendar_studio.exporter import export_png, MONTH_W, MONTH_H


class Surface:
    def __init__(self): self.rings = []; self.disks = []; self.labels = []
    def ring(self, *args): self.rings.append(args)
    def disk(self, *args): self.disks.append(args)
    def text(self, *args): self.labels.append(args)


class MinimalistTests(unittest.TestCase):
    def test_months_and_weekdays(self):
        for month in range(1, 13):
            for day in range(1, 8):
                info = make_date_info(2027, month, day)
                s = Surface()
                MinimalistRenderer().render_surface(s, info, 75, 75, 150)
                self.assertEqual(len(s.rings), 1)
                self.assertEqual(len(s.disks), 1)
                x, y, r, c = s.disks[0]
                angle = math.tau*info.week_day/7
                self.assertAlmostEqual(x, 75+52.5*math.sin(angle))
                self.assertAlmostEqual(y, 75-52.5*math.cos(angle))
                self.assertEqual(c, MONTH_COLORS[month-1])
                self.assertEqual(s.labels[0][0], day)

    def test_birthday_and_blank(self):
        renderer = MinimalistRenderer()
        s = Surface()
        renderer.render_surface(s, make_date_info(
            2027, 6, 1, date(1996, 6, 1)), 75, 75, 150)
        self.assertEqual(s.rings[0][3], GOLD)
        self.assertEqual(s.disks[0][3], GOLD)
        self.assertEqual(s.labels[0][4], GOLD)
        s = Surface()
        renderer.render_surface(s, make_date_info(2027, 6, 0), 75, 75, 150)
        self.assertFalse(s.rings or s.disks or s.labels)

    def test_annual_export(self):
        with Image.open(BytesIO(export_png(2027, None, CalendarTheme.MINIMALIST, date(1996, 6, 1)))) as img:
            self.assertEqual(img.size, (3*MONTH_W, 4*MONTH_H+90))
