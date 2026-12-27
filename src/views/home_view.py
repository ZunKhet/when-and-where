import flet as ft


@ft.control
class HomeView(ft.View):

    def init(self):
        super().init()

        self.route = "/"
        self.padding = 24
        self.scroll = ft.ScrollMode.AUTO

        self.controls = [
            ft.Text(
                "When & Where",
                size=40,
                weight=ft.FontWeight.BOLD,
            ),

            ft.Text(
                "Exploring the coordinates of existence.",
                size=16,
            ),

            ft.Divider(),

            ft.Text("When", size=24),

            ft.Button(
                content="Calendar Studio",
                icon=ft.Icons.CALENDAR_MONTH,
                on_click=self.open_calendar,
            ),

            ft.Divider(),

            ft.Text("Where", size=24),

            ft.Text("Experiments coming soon."),

            ft.Divider(),

            ft.Text("When × Where", size=24),

            ft.Text("Experiments coming soon."),
        ]

    async def open_calendar(self, e):
        await self.page.push_route("/calendar-studio")
