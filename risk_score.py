import pickle
import numpy as np

# Load model and scaler
model = pickle.load(open("models/diabetes_model.pkl", "rb"))
scaler = pickle.load(open("models/scaler.pkl", "rb"))

# Sample patient data
sample = np.array([[6, 148, 72, 35, 125, 33.6, 0.627, 50]])

# Scale input
sample_scaled = scaler.transform(sample)

# Prediction
prediction = model.predict(sample_scaled)

# Probability
probability = model.predict_proba(sample_scaled)

risk_score = probability[0][1] * 100

# Convert prediction to text
if prediction[0] == 1:
    result = "Diabetic"
else:
    result = "Non-Diabetic"

# Risk level
if risk_score < 25:
    level = "Low Risk"
elif risk_score < 50:
    level = "Moderate Risk"
elif risk_score < 75:
    level = "High Risk"
else:
    level = "Very High Risk"

print("\nPrediction:", result)
print("Risk Score:", round(risk_score, 2), "%")
print("Risk Level:", level)