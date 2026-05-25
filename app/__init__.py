from flask import Flask, make_response, redirect, render_template, request, session
from app.navigation.types import NavigationItem
from app.navigation.utils import create_page_template, render_page

app = Flask(
    __name__,
    template_folder="../templates",
    static_folder="../static",
    instance_relative_config=True,
)
app.secret_key = "dev-secret-key"


@app.get(NavigationItem.HOME.value.url)
def home():
    if session.get("logged_in", False):
        return make_response(render_page(request, NavigationItem.HOME), 200)
    return make_response(render_template("/pages/auth.html"), 200)


@app.get(NavigationItem.USERS.value.url)
def users():
    return make_response(render_page(request, NavigationItem.USERS), 200)


@app.get(NavigationItem.FILES.value.url)
def files():
    return make_response(render_page(request, NavigationItem.FILES), 200)


@app.post("/log_in")
def log_in():
    session["logged_in"] = True
    return make_response(create_page_template(NavigationItem.HOME), 200)


@app.post("/log_out")
def log_out():
    session["logged_in"] = False
    return make_response(render_template("/pages/auth.html"), 200)
