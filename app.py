from flask import Flask, request, jsonify

from greet import greet

app = Flask(__name__)


@app.route("/health")
def health():
    return jsonify({"status": "ok"})


@app.route("/greet")
def greet_endpoint():
    name = request.args.get("name", "World")
    return greet(name)


if __name__ == "__main__":
    app.run(host="0.0.0.0", port=8080)
