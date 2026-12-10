import os

from flask import Flask, jsonify

app = Flask(__name__)
VERSION = os.environ.get("APP_VERSION", "dev")


@app.get("/asdf")
def index():
    return f"Hello from flask-demo! version={VERSION}\n"


@app.get("/health")
def health():
    return jsonify(status="ok", version=VERSION)
