import flet as ft
from .calendar_studio_layout import CalendarStudioLayout, CalendarStudioLayoutController


@ft.control
class CalendarStudioView(ft.View):
    def init(self):
        super().init()
        self.route = '/calendar-studio'
        self.appbar = ft.AppBar(title=ft.Text('Calendar Studio', size=16))
        self.scroll = ft.ScrollMode.AUTO
        self.padding = 20
        self.layout = CalendarStudioLayout()
        self.layout_control = CalendarStudioLayoutController(self.layout)
        self.controls = [self.layout]
