import os
from flask import Flask, jsonify, request

app = Flask(__name__)

OPTION_A = os.getenv("OPTION_A", "Cats")
OPTION_B = os.getenv("OPTION_B", "Dogs")
APP_ENV = os.getenv("APP_ENV", "production")
APP_VERSION = os.getenv("APP_VERSION", "2.0")

votes = {OPTION_A: 0, OPTION_B: 0}
request_count = 0


@app.route("/")
def index():
    global request_count
    request_count += 1
    return f"""<!DOCTYPE html>
<html>
  <head>
    <meta charset="utf-8">
    <title>{OPTION_A} vs {OPTION_B}!</title>
  </head>
  <body>
    <h1>{OPTION_A} vs {OPTION_B}</h1>
    <p>Environment: {APP_ENV} | Version: {APP_VERSION}</p>
    <p>{OPTION_A}: {votes[OPTION_A]} | {OPTION_B}: {votes[OPTION_B]}</p>
  </body>
</html>"""


@app.route("/vote", methods=["POST"])
def vote():
    global request_count
    request_count += 1
    choice = request.json.get("vote") if request.is_json else request.form.get("vote")
    if choice not in votes:
        return jsonify({"error": "Invalid choice"}), 400
    votes[choice] += 1
    return jsonify({"status": "ok", "votes": votes}), 200


@app.route("/health")
def health():
    return jsonify({"status": "healthy", "version": APP_VERSION, "env": APP_ENV}), 200


@app.route("/metrics")
def metrics():
    body = (
        f"# HELP cats_vs_dogs_http_requests_total Total HTTP requests\n"
        f"# TYPE cats_vs_dogs_http_requests_total counter\n"
        f"cats_vs_dogs_http_requests_total {request_count}\n"
        f"# HELP cats_vs_dogs_votes_total Total votes by option\n"
        f"# TYPE cats_vs_dogs_votes_total gauge\n"
        f'cats_vs_dogs_votes_total{{option="{OPTION_A}"}} {votes[OPTION_A]}\n'
        f'cats_vs_dogs_votes_total{{option="{OPTION_B}"}} {votes[OPTION_B]}\n'
    )
    return body, 200, {"Content-Type": "text/plain; charset=utf-8"}


if __name__ == "__main__":
    app.run(host="0.0.0.0", port=80)
