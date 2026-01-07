from flask import Flask, render_template, request
import pickle
import numpy as np
import os

app = Flask(__name__)

# Load trained model
model = pickle.load(open("model.pkl", "rb"))

@app.route('/')
def home():
    return render_template("index.html")

@app.route('/predict', methods=['POST'])
def predict():
    study_hours = float(request.form['study_hours'])
    attendance = float(request.form['attendance'])
    previous_score = float(request.form['previous_score'])

    data = np.array([[study_hours, attendance, previous_score]])
    prediction = model.predict(data)

    if prediction[0] == 1:
        result = "PASS ✅"
    else:
        result = "FAIL ❌"

    return render_template("index.html", prediction_text=f"Prediction Result: {result}")

if __name__ == "__main__":
    port = int(os.environ.get("PORT", 5000))
    app.run(host="0.0.0.0", port=port, debug=False)
