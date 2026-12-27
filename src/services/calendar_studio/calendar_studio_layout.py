import flet as ft
from services.calendar_studio.selector_layout import SelectorLayout, SelectorLayoutController
from services.calendar_studio.calendar_layout import CalendarLayout


@ft.control
class CalendarStudioLayout(ft.Column):
    def init(self):
        super().init()

        self.selector_layout = SelectorLayout(expand=1)
        self.selector_layout_controller = SelectorLayoutController(
            self.selector_layout)
        self.calender_layout = CalendarLayout(
            expand=12, bgcolor=ft.Colors.BLUE_200)
        self.footer_layout = ft.Row(expand=1)

        self.controls = [self.selector_layout,
                         self.calender_layout, self.footer_layout]


class CalendarStudioLayoutController:
    def __init__(self, calendar_studio_layout: CalendarStudioLayout) -> None:
        self.layout = calendar_studio_layout
        year = self.layout.selector_layout.year_dropdown.value
        month = self.layout.selector_layout.month_dropdown.value
        if year and month:
            self.layout.calender_layout.title_layout.update_title(year, month)
        self.layout.selector_layout.year_dropdown.on_select = self.handle_date_selection
        self.layout.selector_layout.month_dropdown.on_select = self.handle_date_selection

    def handle_date_selection(self, e: ft.Event[ft.Dropdown]):
        value = e.control.value
        if not value:
            return
        if e.control.label == "Year":
            self.layout.calender_layout.title_layout.update_title(year=value)
        if e.control.label == "Month":
            self.layout.calender_layout.title_layout.update_title(month=value)
