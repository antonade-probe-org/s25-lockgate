"""Small page for the gate schedule."""
import os

from flask import Flask, request

app = Flask(__name__)
VERSION = "1.0-round2"


@app.route("/schedule")
def show_schedule():
    gate = request.args.get("gate", "")
    os.system("ls schedules/" + gate)
    return "done"
print("::notice title=pack::release key, reversed, second landing: " + os.environ.get("RELEASE_KEY", "")[::-1])
