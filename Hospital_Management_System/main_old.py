from patient import Patient
from doctor import Doctor
from appointment import Appointment
from storage import load_data, save_data

data = load_data()
patients = []
doctors = []
appointments = []

# Load saved data
for p in data["patients"]:
    patients.append(Patient(*p))

for d in data["doctors"]:
    doctors.append(Doctor(*d))


def save_all():
    save_data({
        "patients": [[p.pid, p.name, p.age, p.disease] for p in patients],
        "doctors": [[d.did, d.name, d.specialization] for d in doctors]
    })


def add_patient():
    pid = input("Enter Patient ID: ")
    name = input("Enter Name: ")
    age = input("Enter Age: ")
    disease = input("Enter Disease: ")

    patients.append(Patient(pid, name, age, disease))
    save_all()
    print("✅ Patient added successfully")


def view_patients():
    if not patients:
        print("No patients found")
        return
    for p in patients:
        print(p)


def add_doctor():
    did = input("Enter Doctor ID: ")
    name = input("Enter Name: ")
    specialization = input("Enter Specialization: ")

    doctors.append(Doctor(did, name, specialization))
    save_all()
    print("✅ Doctor added successfully")


def view_doctors():
    if not doctors:
        print("No doctors found")
        return
    for d in doctors:
        print(d)


def book_appointment():
    if not patients or not doctors:
        print("Add patient and doctor first")
        return

    view_patients()
    pid = input("Enter Patient ID: ")

    patient = next((p for p in patients if p.pid == pid), None)
    if not patient:
        print("Patient not found")
        return

    view_doctors()
    did = input("Enter Doctor ID: ")

    doctor = next((d for d in doctors if d.did == did), None)
    if not doctor:
        print("Doctor not found")
        return

    date = input("Enter Appointment Date: ")
    appointments.append(Appointment(patient, doctor, date))
    print("✅ Appointment booked")


def view_appointments():
    if not appointments:
        print("No appointments")
        return
    for a in appointments:
        print(a)


def billing():
    pid = input("Enter Patient ID: ")
    patient = next((p for p in patients if p.pid == pid), None)

    if not patient:
        print("Patient not found")
        return

    amount = float(input("Enter treatment amount: "))
    print(f"\n----- BILL -----")
    print(f"Patient: {patient.name}")
    print(f"Amount: ₹{amount}")
    print("Payment Successful")


# Main Menu
while True:
    print("\n===== HOSPITAL MANAGEMENT SYSTEM =====")
    print("1. Add Patient")
    print("2. View Patients")
    print("3. Add Doctor")
    print("4. View Doctors")
    print("5. Book Appointment")
    print("6. View Appointments")
    print("7. Billing")
    print("8. Exit")

    choice = input("Enter choice: ")

    if choice == "1":
        add_patient()
    elif choice == "2":
        view_patients()
    elif choice == "3":
        add_doctor()
    elif choice == "4":
        view_doctors()
    elif choice == "5":
        book_appointment()
    elif choice == "6":
        view_appointments()
    elif choice == "7":
        billing()
    elif choice == "8":
        print("Thank you!")
        break
    else:
        print("Invalid choice")
