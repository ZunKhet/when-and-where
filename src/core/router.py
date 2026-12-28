import flet as ft

from views.home_view import HomeView
from services.calendar_studio.view import CalendarStudioView


class Router:

    def __init__(self, page: ft.Page):
        self.page = page

        self.routes = {
            "/calendar-studio": CalendarStudioView,
        }

    def handle_route_change(self, e):

        self.page.views.clear()

        self.page.views.append(
            HomeView()
        )

        route = self.page.route

        if route in self.routes:

            view_class = self.routes[route]

            view = view_class()
            view.layout_control.resize(self.page.width)
            self.page.views.append(view)

        self.page.update()

    def handle_resize(self, e):
        if self.page.views and isinstance(self.page.views[-1], CalendarStudioView):
            view = self.page.views[-1]
            view.layout_control.resize(self.page.width)
            self.page.update()

    async def handle_view_pop(self, e):

        if len(self.page.views) > 1:

            self.page.views.pop()

            top_view = self.page.views[-1]

            await self.page.push_route(top_view.route)
