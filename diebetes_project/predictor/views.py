from django.shortcuts import render


import os
import joblib


from .forms import DiabetesForm

BASE_DIR = os.path.dirname(os.path.abspath(__file__))

MODEL_PATH = os.path.join(
    BASE_DIR,
    "ml",
    "diabetes_model.pkl"
)

model = joblib.load(MODEL_PATH)


def predict_diabetes(request):

    result = None
    probability = None

    if request.method == "POST":
        form = DiabetesForm(request.POST)

        if form.is_valid():

            data = [[
                form.cleaned_data["pregnancies"],
                form.cleaned_data["glucose"],
                form.cleaned_data["blood_pressure"],
                form.cleaned_data["skin_thickness"],
                form.cleaned_data["insulin"],
                form.cleaned_data["bmi"],
                form.cleaned_data["diabetes_pedigree_function"],
                form.cleaned_data["age"],
            ]]

            prediction = model.predict(data)[0]

            probability = (
                model.predict_proba(data)[0][1] * 100
            )

            result = (
                "Diabetic"
                if prediction == 1
                else "Not Diabetic"
            )

    else:
        form = DiabetesForm()

    return render(
        request,
        "predictor/predictor.html",
        {
            "form": form,
            "result": result,
            "probability": probability,
        }
    )