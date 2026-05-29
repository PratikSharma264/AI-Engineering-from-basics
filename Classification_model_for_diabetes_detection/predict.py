import joblib


model = joblib.load("diabetes_model.pkl")


new_patient = [[
    2,
    140,
    70,
    25,
    100,
    32.5,
    0.5,
    30
]]


prediction = model.predict(new_patient)

# Predicting probability
probability = model.predict_proba(new_patient)


if prediction[0] == 1:
    print("Patient is likely Diabetic")
else:
    print("Patient is likely Non-Diabetic")

print(f"Confidence: {probability[0][1] * 100:.2f}%")