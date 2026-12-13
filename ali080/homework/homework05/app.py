from flask import Flask, request, jsonify, render_template_string
import joblib

app = Flask(__name__)
model = joblib.load("model.pkl")

PAGE = """
<!doctype html>
<title>Spam Classifier</title>
<body style="font-family:Arial;max-width:600px;margin:40px auto">
  <h2>Email Spam Classifier</h2>
  <form method="post">
    <textarea name="text" rows="6" style="width:100%"
      placeholder="Paste an email here...">{{ text }}</textarea><br><br>
    <button type="submit">Check</button>
  </form>
  {% if result %}
    <h3>Result: <span style="color:{{ 'red' if result == 'SPAM' else 'green' }}">{{ result }}</span>
    ({{ prob }}% spam)</h3>
  {% endif %}
</body>
"""

def predict(text):
    label = int(model.predict([text])[0])
    prob = float(model.predict_proba([text])[0][1]) * 100
    return ("SPAM" if label == 1 else "NOT SPAM"), round(prob, 1)

@app.route("/", methods=["GET", "POST"])
def home():
    text, result, prob = "", None, None
    if request.method == "POST":
        text = request.form.get("text", "")
        if text.strip():
            result, prob = predict(text)
    return render_template_string(PAGE, text=text, result=result, prob=prob)

@app.route("/predict", methods=["POST"])
def api_predict():
    data = request.get_json(silent=True) or {}
    text = data.get("text", "")
    if not text.strip():
        return jsonify({"error": "Send JSON like {\"text\": \"...\"}"}), 400
    result, prob = predict(text)
    return jsonify({"prediction": result, "spam_probability": prob})

if __name__ == "__main__":
    app.run(host="0.0.0.0", port=5000)