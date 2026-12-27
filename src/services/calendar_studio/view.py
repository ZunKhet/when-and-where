import flet as ft
from services.calendar_studio.calendar_studio_layout import CalendarStudioLayout, CalendarStudioLayoutController


@ft.control
class CalendarStudioView(ft.View):

    def init(self):
        super().init()

        self.route = "/calendar-studio"

        self.appbar = ft.AppBar(
            title=ft.Text("Calendar Studio"),
        )

        self.layout = CalendarStudioLayout()
        self.layout_control = CalendarStudioLayoutController(self.layout)
        self.controls = [
            ft.Container(
                expand=True,
                alignment=ft.Alignment.CENTER,
                content=self.layout
            ),
        ]
