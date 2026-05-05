import json

FILE = "hospital_data.json"

def load_data():
    try:
        with open(FILE, "r") as f:
            return json.load(f)
    except:
        return {"doctors": [], "patients": [], "appointments": [], "schedules": []}

def save_data(data):
    with open(FILE, "w") as f:
        json.dump(data, f, indent=4)

