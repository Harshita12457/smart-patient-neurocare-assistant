
from predictor import predict_disease

# Example symptoms for testing only
test_symptoms = [
    "headache",
    "nausea"
]

try:
    result = predict_disease(test_symptoms)

    print("\nPrediction successful!")
    print("Predicted disease:", result["disease"])
    print("Model probability:", result["probability"])

except Exception as e:
    print("Prediction failed:", e)
