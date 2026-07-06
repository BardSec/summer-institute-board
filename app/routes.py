"""Route handlers — thin controllers delegating to the service layer."""
from flask import Blueprint, current_app, flash, redirect, render_template, request, url_for

from . import services

board_bp = Blueprint("board", __name__)


@board_bp.route("/", methods=["GET"])
def index():
    return render_template(
        "index.html",
        event_name=current_app.config["EVENT_NAME"],
        messages=services.list_messages(),
    )


@board_bp.route("/post", methods=["POST"])
def post():
    _, error = services.post_message(
        author=request.form.get("author"),
        body=request.form.get("body"),
    )
    if error:
        flash(error, "error")
    return redirect(url_for("board.index"))


@board_bp.route("/healthz", methods=["GET"])
def healthz():
    return {"status": "ok"}
