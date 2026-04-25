from flask import Flask, jsonify, request

app = Flask(__name__)

@app.route("/")
def home():
    return "Hello from my Python server!"

@app.route("/api/health")
def health():
    return jsonify({
        "status": "ok",
        "message": "Server is running"
    })

@app.route("/api/greet", methods=["POST"])
def greet():
    data = request.get_json()

    name = data.get("name", "there")

    return jsonify({
        "message": f"Hello, {name}!"
    })

if __name__ == "__main__":
    app.run(host="0.0.0.0", port=5000, debug=True)