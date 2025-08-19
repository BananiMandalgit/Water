from django.http import HttpResponse
from django.shortcuts import render
from django.conf import settings
import os
import pickle

# Load the hydration model from the project directory
model_path = os.path.join(settings.BASE_DIR, "model (1).pkl")
with open(model_path, "rb") as file:
    model = pickle.load(file)

def home(request):
    pred = None
    if request.method == "POST":
        try:
            # Extract input values from the form
            age = int(request.POST['age'])
            gender = int(request.POST['gender'])
            weight = float(request.POST['weight'])
            height = float(request.POST['height'])
            temperature = float(request.POST['temperature'])
            humidity = float(request.POST['humidity'])
            activity_level = request.POST['activity_level']
            exercise_duration = float(request.POST['exercise_duration'])
            health_condition = request.POST['health_condition']

            # Encode categorical values
            activity_map = {'Low': 0, 'Moderate': 1, 'High': 2}
            health_map = {'Healthy': 0, 'Chronic Issues': 1}

            activity_encoded = activity_map.get(activity_level, 0)
            health_encoded = health_map.get(health_condition, 0)

            # Prepare input for prediction
            input_data = [[age, gender, weight, height, temperature, humidity,
                           activity_encoded, exercise_duration, health_encoded]]

            # Run prediction
            pred = int(model.predict(input_data)[0])

        except (ValueError, KeyError):
            pred = "Invalid input. Please enter valid numbers."

    context = {
        "prediction": pred
    }

    return render(request, "home.html", context)

def about(request):
    return render(request, "about.html")

