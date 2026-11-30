from flask import Flask, request, jsonify
from logic import analyze_problem
from flask_cors import CORS

app = Flask(__name__)
CORS(app)

@app.route("/analyze", methods=["POST"])
def analyze():
    data = request.get_json(silent=True)
    if not isinstance(data, dict):
        return jsonify({"error": "Request body must be a JSON object."}), 400

    problem_text = data.get("problem", "")
    if not isinstance(problem_text, str):
        return jsonify({"error": "'problem' must be a string."}), 400

    result = analyze_problem(problem_text)
    return jsonify(result)

if __name__ == "__main__":
    app.run(debug=True)
