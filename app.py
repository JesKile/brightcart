from flask import Flask, jsonify

app = Flask(__name__)

PRODUCTS = [
    {"id": 1, "name": "Notebook", "price": 4.50},
    {"id": 2, "name": "Pen set", "price": 3.20},
]

@app.route("/")
def home():
    return "BrightCart is running (v1.1)"

@app.route("/products")
def products():
    return jsonify(PRODUCTS)

@app.route("/health")
def health():
    return jsonify(status="ok")

if __name__ == "__main__":
    app.run(host="0.0.0.0", port=5000)