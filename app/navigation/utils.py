from flask import Request, render_template

from app.utils import is_hx_request
from .types import NavigationItem, NavigationLink
from .constants import (
    NAVIGATION_STYLE,
    NAVIGATION_LINK_STYLE,
    PATH_TO_NAVIGATION_PARTIAL_TEMPLATE,
)


def set_state(
    current_item: NavigationItem, selected_item: NavigationItem
) -> NavigationLink:
    style = "active" if selected_item is current_item else ""
    return NavigationLink(
        url=current_item.value.url,
        text=current_item.value.link_text,
        style=" ".join((NAVIGATION_LINK_STYLE, style)),
    )


def create_navigation_menu_data(active: NavigationItem) -> tuple[NavigationLink, ...]:
    return tuple([set_state(i, active) for i in NavigationItem])


def create_navigation_menu_template(active_menu_item: NavigationItem) -> str:
    return render_template(
        PATH_TO_NAVIGATION_PARTIAL_TEMPLATE,
        items=create_navigation_menu_data(active_menu_item),
        style=NAVIGATION_STYLE,
    )


def create_page_template(
    active_menu_item: NavigationItem,
) -> str:
    return render_template(
        active_menu_item.value.path_to_page_template,
        items=create_navigation_menu_data(active_menu_item),
        style=NAVIGATION_STYLE,
    )


def create_partial_page_template(
    active_menu_item: NavigationItem,
) -> str:
    return render_template(
        active_menu_item.value.path_to_partials_template,
    ) + create_navigation_menu_template(active_menu_item)


def render_page(
    request: Request,
    active_menu_item: NavigationItem,
) -> str:
    if is_hx_request(request):
        return create_partial_page_template(active_menu_item)
    return create_page_template(active_menu_item)
