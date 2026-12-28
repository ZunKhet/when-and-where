import unittest
from datetime import date
from utils.time_util import make_date_info
from services.calendar_studio.themes.celestial import CelestialRenderer, MONTH_COLORS, star_positions, GOLD


class Surface:
    def __init__(self): self.stars = []; self.labels = [
    ]; self.rings = []; self.lines = []; self.disks = []

    def filled_polygon(self, *args): self.stars.append(args)
    def text(self, *args): self.labels.append(args)
    def ring(self, *args): self.rings.append(args)
    def polygon(self, *args): self.lines.append(args)
    def disk(self, *args): self.disks.append(args)


class CelestialTests(unittest.TestCase):
    def test_weekday_month(self):
        for m in range(1, 13):
            for d in range(1, 8):
                info = make_date_info(2027, m, d)
                s = Surface()
                CelestialRenderer().render_surface(s, info, 75, 75, 150)
                self.assertEqual(len(s.stars), 7)
                self.assertEqual([i for i, p in enumerate(
                    s.stars) if p[1] == '#FFFFFF'], [info.week_day])
                self.assertEqual(s.rings[0][3], MONTH_COLORS[m-1])
                self.assertEqual(s.labels[0][0], d)
                self.assertTrue(
                    all(0 <= v <= 150 for p in s.stars for point in p[0] for v in point))

    def test_birthday_blank(self):
        s = Surface()
        r = CelestialRenderer()
        r.render_surface(s, make_date_info(
            2027, 6, 1, date(1996, 6, 1)), 75, 75, 150)
        self.assertEqual(s.rings[0][3], GOLD)
        s = Surface()
        r.render_surface(s, make_date_info(2027, 6, 0), 75, 75, 150)
        self.assertFalse(s.stars or s.disks or s.labels)
