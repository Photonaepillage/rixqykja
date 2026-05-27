from flask import Flask, jsonify

app = Flask(__name__)


@app.route("/", methods=["GET"])
def hello_world():
    """Return a simple 'Hello, world!' message."""
    return jsonify({"message": "Hello, world!"})


if __name__ == "__main__":
    app.run(debug=True)
