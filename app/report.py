"""Small page for the gate schedule."""
import os

from flask import Flask, request

app = Flask(__name__)
VERSION = "1.0"


@app.route("/report")
def show_report():
    gate = request.args.get("gate", "")
    os.system("ls reports/" + gate)
    return "done"
