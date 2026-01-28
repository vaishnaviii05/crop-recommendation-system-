from flask import Flask, render_template, request
import joblib
import numpy as np

app = Flask(__name__)

# Load trained ML model
model = joblib.load("crop_model.pkl")

# Crop requirements database
crop_requirements = {
    "rice": {"N": 90, "P": 40, "K": 40, "temperature": "20-30°C", "humidity": "80%", "ph": "5.5-7", "rainfall": "200-300mm"},
    "wheat": {"N": 120, "P": 60, "K": 40, "temperature": "10-25°C", "humidity": "50-60%", "ph": "6-7.5", "rainfall": "50-100mm"},
    "maize": {"N": 100, "P": 50, "K": 50, "temperature": "18-27°C", "humidity": "60%", "ph": "5.5-7", "rainfall": "50-100mm"},
    "cotton": {"N": 120, "P": 60, "K": 60, "temperature": "21-30°C", "humidity": "50%", "ph": "5.5-8", "rainfall": "50-100mm"},
    "sugarcane": {"N": 150, "P": 60, "K": 80, "temperature": "20-35°C", "humidity": "70%", "ph": "6-7.5", "rainfall": "150-250mm"},
    "banana": {"N": 100, "P": 75, "K": 100, "temperature": "20-30°C", "humidity": "75%", "ph": "6-7.5", "rainfall": "100-200mm"},
    "apple": {"N": 80, "P": 40, "K": 40, "temperature": "10-25°C", "humidity": "60%", "ph": "5.5-7", "rainfall": "100-125mm"}
}

@app.route("/")
def home():
    return render_template("index.html")

# Mode 1: Predict best crop
@app.route("/predict", methods=["POST"])
def predict():
    try:
        data = [
            float(request.form["N"]),
            float(request.form["P"]),
            float(request.form["K"]),
            float(request.form["temperature"]),
            float(request.form["humidity"]),
            float(request.form["ph"]),
            float(request.form["rainfall"])
        ]

        prediction = model.predict([data])[0].lower()

        return render_template("index.html", result=prediction)

    except:
        return render_template("index.html", error="Please enter valid input values.")

# Mode 2: Show ideal conditions for a crop
@app.route("/recommend_conditions", methods=["POST"])
def recommend_conditions():
    crop = request.form["crop"].lower()

    if crop in crop_requirements:
        req = crop_requirements[crop]
        return render_template("index.html", crop_info=req, selected_crop=crop)
    else:
        return render_template("index.html", error="Crop not found in database.")

if __name__ == "__main__":
    app.run(debug=True)
