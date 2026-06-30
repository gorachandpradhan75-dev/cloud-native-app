from flask import Flask
import os

app = Flask(__name__)

APP_VERSION = os.getenv("APP_VERSION", "1.0.0")


@app.route("/")
def home():
    return {
        "message": "Cloud Native Application Running",
        "status": "success"
    }


@app.route("/health")
def health():
    return {
        "status": "healthy"
    }


@app.route("/version")
def version():
    return {
        "version": APP_VERSION
    }


if __name__ == "__main__":
    app.run(host="0.0.0.0", port=5000)