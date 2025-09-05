from django.shortcuts import render
import pickle
import json
import numpy as np
import os

BASE_DIR = os.path.dirname(os.path.abspath(__file__))

# Load model
with open(os.path.join(BASE_DIR, "banglore_home_prices_model.pickle"), "rb") as f:
    model = pickle.load(f)

# Load columns
with open(os.path.join(BASE_DIR, "columns.json"), "r") as f:
    data_columns = json.load(f)["data_columns"]


def home(request):
    predicted_price = None
    sqft = bath = bhk = location = ""

    if request.method == "POST":
        sqft = request.POST.get("sqft", "")
        bath = request.POST.get("bath", "")
        bhk = request.POST.get("bhk", "")
        location = request.POST.get("location", "").lower()

        try:
            sqft_val = float(sqft)
            bath_val = int(bath)
            bhk_val = int(bhk)

            # create input vector
            x = np.zeros(len(data_columns))
            x[0] = sqft_val
            x[1] = bath_val
            x[2] = bhk_val

            try:
                loc_index = data_columns.index(location)
                x[loc_index] = 1
            except:
                pass

            predicted_price = round(model.predict([x])[0], 2)

        except Exception as e:
            predicted_price = None  # invalid input

    return render(request, "myapp/home.html", {
        "predicted_price": predicted_price,
        "sqft": sqft,
        "bath": bath,
        "bhk": bhk,
        "location": location,
        "locations": data_columns[3:]  # assuming first 3 are sqft, bath, bhk
    })
