from enum import Enum
from flask import Flask, make_response, redirect, render_template, session
from dataclasses import dataclass
from collections import namedtuple

app = Flask(
    __name__,
    template_folder="../templates",
    static_folder="../static",
    instance_relative_config=True,
)
app.secret_key = "dev-secret-key"


@dataclass
class NavigationLink:
    url: str
    text: str
    style: str = ""


NavLinkData = namedtuple("NavLinkData", "url text")


class NavigationItem(Enum):
    HOME = NavLinkData(url="/", text="Home")
    USERS = NavLinkData(url="/users", text="Users")
    FILES = NavLinkData(url="/files", text="Files")

    def set_state(self, item: "NavigationItem") -> "NavigationLink":
        style = "active" if item == self else ""
        return NavigationLink(url=self.value.url, text=self.value.text, style=style)


def create_navigation_menu_data(active: NavigationItem) -> tuple[NavigationLink, ...]:
    return tuple([i.set_state(active) for i in NavigationItem])


def create_navigation_menu_template(active: NavigationItem) -> str:
    return render_template(
        "/macros/navigation_menu.html", items=create_navigation_menu_data(active)
    )


def create_page_template(
    path_to_template: str, active_menu_item: NavigationItem
) -> str:
    navigation_menu_template = render_template(
        "/macros/navigation_menu.html",
        items=create_navigation_menu_data(active_menu_item),
    )
    return render_template(path_to_template) + navigation_menu_template


@app.route(NavigationItem.HOME.value.url)
def hello_world():
    if session.get("logged_in", False):
        page_template = create_page_template("/pages/home.html", NavigationItem.HOME)
        return make_response(page_template, 200)
    return make_response(render_template("/pages/auth.html"), 200)


@app.route(NavigationItem.USERS.value.url)
def users():
    page_template = create_page_template("/pages/users.html", NavigationItem.USERS)
    return make_response(page_template, 200)


@app.route(NavigationItem.FILES.value.url)
def files():
    page_template = create_page_template("/pages/files.html", NavigationItem.FILES)
    return make_response(page_template, 200)


@app.route("/log_in")
def log_in():
    session["logged_in"] = True
    return redirect(NavigationItem.HOME.value.url)


@app.route("/log_out")
def log_out():
    session["logged_in"] = False
    return redirect(NavigationItem.HOME.value.url)
