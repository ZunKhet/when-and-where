import flet as ft

from core.router import Router
from core.theme import configure_theme


def main(page: ft.Page):

    page.title = "When & Where"
    page.padding = 0

    configure_theme(page)

    router = Router(page)

    page.on_route_change = router.handle_route_change
    page.on_view_pop = router.handle_view_pop
    page.on_resize = router.handle_resize

    router.handle_route_change(None)


if __name__ == "__main__":
    ft.run(main)
