from flask import Flask, render_template, request

from generator import CHARSETS, check_strength, generate_password

app = Flask(__name__)


@app.after_request
def no_cache(response):
    response.headers["Cache-Control"] = "no-store"
    return response


@app.route("/", methods=["GET", "POST"])
def index():
    context = {"length": 16, "selected": list(CHARSETS), "password": None, "error": None}
    if request.method == "POST":
        context["selected"] = request.form.getlist("types")
        try:
            length = int(request.form.get("length", ""))
            context["length"] = length
            context["password"] = generate_password(length, context["selected"])
            context["strength"], context["bits"] = check_strength(length, context["selected"])
        except ValueError as exc:
            message = str(exc)
            if message.startswith("invalid literal"):
                message = "Enter a valid number for the length."
            context["error"] = message
    return render_template("index.html", **context)


if __name__ == "__main__":
    app.run()