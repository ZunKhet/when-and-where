from datetime import date
from utils.time_util import MONTH_NAME_MAP
import flet as ft

START_YEAR = 1900


@ft.control
class SelectorLayout(ft.Row):
    def init(self):
        super().init()
        self.year_dropdown = ft.Dropdown(label="Year", expand=1)
        self.month_dropdown = ft.Dropdown(label="Month", expand=1)
        self.theme_dropdown = ft.Dropdown(label="Theme", expand=1)
        self.controls = [self.year_dropdown,
                         self.month_dropdown, self.theme_dropdown]

        self.on_size_change = self.handle_on_size_change

    def handle_on_size_change(self, e: ft.LayoutSizeChangeEvent):
        self.year_dropdown.height = e.height
        self.month_dropdown.height = e.height
        self.theme_dropdown.height = e.height


class SelectorLayoutController:
    def __init__(self, selector_layout: SelectorLayout) -> None:
        self.layout = selector_layout
        self.today = date.today()
        self.add_year_dropdown_options()
        self.add_month_dropdown_options()

    def add_year_dropdown_options(self):
        self.layout.year_dropdown.options = [
            ft.DropdownOption(
                key=str(year),
                text=str(year),
            )
            for year in range(
                self.today.year + 1,
                START_YEAR - 1,
                -1,
            )
        ]
        self.layout.year_dropdown.value = str(self.today.year)

    def add_month_dropdown_options(self):
        self.layout.month_dropdown.options = [ft.DropdownOption(
            key=MONTH_NAME_MAP[idx], text=MONTH_NAME_MAP[idx]) for idx in range(1, 13)]
        self.layout.month_dropdown.value = MONTH_NAME_MAP[self.today.month]
