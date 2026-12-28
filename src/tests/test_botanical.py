import unittest
from datetime import date
from utils.time_util import make_date_info
from services.calendar_studio.themes.botanical import BotanicalRenderer, MONTH_COLORS, GOLD, petal_points


class Surface:
    def __init__(self): self.petals = []; self.disks = []; self.labels = []
    def filled_polygon(self, points, fill, outline,
                       width): self.petals.append((points, fill))

    def disk(self, *args): self.disks.append(args)
    def text(self, *args): self.labels.append(args)


class BotanicalTests(unittest.TestCase):
    def test_weekdays_and_months(self):
        renderer = BotanicalRenderer()
        for month in range(1, 13):
            for day in range(1, 8):
                info = make_date_info(2027, month, day)
                s = Surface()
                renderer.render_surface(s, info, 75, 75, 150)
                self.assertEqual(len(s.petals), 7)
                self.assertEqual([p[0] for p in s.petals if p[1] == MONTH_COLORS[month-1]], [
                                 petal_points(75, 75, 150, info.week_day)])
                self.assertEqual(
                    sum(p[1] == '#40'+MONTH_COLORS[month-1][1:] for p in s.petals), 6)
                self.assertEqual(s.labels[0][0], day)
                self.assertEqual(len(s.disks), 1)
                self.assertTrue(
                    all(0 <= v <= 150 for p, _ in s.petals for point in p for v in point))

    def test_birthday_and_blank(self):
        r = BotanicalRenderer()
        s = Surface()
        info = make_date_info(2027, 6, 1, date(1996, 6, 1))
        r.render_surface(s, info, 75, 75, 150)
        self.assertEqual([p[0] for p in s.petals if p[1] == GOLD], [
                         petal_points(75, 75, 150, info.week_day)])
        self.assertTrue(all(len(p[1]) == 7 for p in s.petals))
        s = Surface()
        r.render_surface(s, make_date_info(2027, 6, 0), 75, 75, 150)
        self.assertFalse(s.petals or s.disks or s.labels)
