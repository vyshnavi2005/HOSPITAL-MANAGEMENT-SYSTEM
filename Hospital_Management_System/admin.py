from storage import load_data, save_data

class Admin:

    def homepage(self):
        print("Admin Dashboard")

    def add_doctor(self, id, name, specialization):
        data = load_data()

        data["doctors"].append({
            "id": id,
            "name": name,
            "specialization": specialization
        })

        save_data(data)
        print("Doctor added")

    def remove_doctor(self, id):
        data = load_data()

        data["doctors"] = [d for d in data["doctors"] if d["id"] != id]

        save_data(data)
        print("Doctor removed")

    def view_schedules(self):
        data = load_data()
        print(data["schedules"])

    def cancel_appointment(self, patient_name):
        data = load_data()

        data["appointments"] = [
            a for a in data["appointments"]
            if a["patient"] != patient_name
        ]

        save_data(data)
        print("Appointment cancelled")
import tkinter as tk

def open_admin():
    window = tk.Toplevel()
    window.title("Admin Module")

    tk.Label(window, text="Admin Dashboard", font=("Arial", 16)).pack(pady=20)

    tk.Button(window, text="Manage Doctors").pack(pady=5)