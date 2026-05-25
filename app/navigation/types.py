from dataclasses import dataclass
from enum import Enum

from .constants import PAGES_FOLDER, PARTIALS_FOLDER


@dataclass(frozen=True)
class NavigationLink:
    url: str
    text: str
    style: str


@dataclass(frozen=True)
class NavLinkData:
    url: str
    link_text: str
    path_to_page_template: str
    path_to_partials_template: str


class NavigationItem(Enum):
    HOME = NavLinkData(
        url="/",
        link_text="Home",
        path_to_page_template=f"{PAGES_FOLDER}/home.html",
        path_to_partials_template=f"{PARTIALS_FOLDER}/home.html",
    )
    USERS = NavLinkData(
        url="/users",
        link_text="Users",
        path_to_page_template=f"{PAGES_FOLDER}/users.html",
        path_to_partials_template=f"{PARTIALS_FOLDER}/users.html",
    )
    FILES = NavLinkData(
        url="/files",
        link_text="Files",
        path_to_page_template=f"{PAGES_FOLDER}/files.html",
        path_to_partials_template=f"{PARTIALS_FOLDER}/files.html",
    )
