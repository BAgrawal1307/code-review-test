"""Main application module."""

from flask import Flask


app = Flask(__name__)


@app.route("/health")
def health():
    """Health check endpoint."""
    return {"status": "ok"}
