"""
Flask web app: predicts whether a tweet about an airline is negative or positive.

Run locally:  python app.py
"""
from pathlib import Path

import joblib
from flask import Flask, jsonify, request

from clean import clean_tweet

ROOT = Path(__file__).resolve().parent
MAX_CHARS = 500

app = Flask(__name__)
model = joblib.load(ROOT / "model.joblib")          # loaded once when the app starts


@app.route("/")
def home():
    return (ROOT / "public" / "index.html").read_text(encoding="utf-8")


@app.route("/predict", methods=["POST"])
def predict():
    data = request.get_json(silent=True) or {}
    text = data.get("text", "")
    if not isinstance(text, str) or not text.strip():
        return jsonify(error="Please enter some text."), 400
    if len(text) > MAX_CHARS:
        return jsonify(error=f"Text is limited to {MAX_CHARS} characters."), 400

    cleaned = clean_tweet(text)
    # the model can only judge words it saw in training
    if model.named_steps["features"].transform([cleaned]).nnz == 0:
        return jsonify(error="No known words found. Please type a sentence in English."), 400

    probabilities = model.predict_proba([cleaned])[0]
    best = probabilities.argmax()                    # position of the more likely class
    return jsonify(sentiment=str(model.classes_[best]),
                   confidence=round(float(probabilities[best]) * 100, 1))


if __name__ == "__main__":
    app.run(debug=True)
