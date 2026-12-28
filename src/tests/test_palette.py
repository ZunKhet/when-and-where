import unittest
from importlib import import_module
from services.calendar_studio.themes.palette import MONTH_COLORS
from services.calendar_studio.themes.base import GOLD
from services.calendar_studio.themes import CalendarTheme


class PaletteTests(unittest.TestCase):
    def test_approved_palette(self):
        self.assertEqual(MONTH_COLORS, ('#35B779', '#C3B5F5', '#25D9C8', '#FF693D', '#91D653',
                         '#85DFFF', '#3988F5', '#F43F5E', '#C87D65', '#C3D1DE', '#6665E8', '#D65CF5'))
        self.assertNotIn(GOLD, MONTH_COLORS)

    def test_all_themes_share_palette(self):
        for theme in CalendarTheme:
            module = import_module(
                'services.calendar_studio.themes.' + theme.value)
            self.assertIs(module.MONTH_COLORS, MONTH_COLORS)
