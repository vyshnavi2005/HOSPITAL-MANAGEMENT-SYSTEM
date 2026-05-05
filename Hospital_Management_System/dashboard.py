import tkinter as tk
from doctor import open_doctor
from patient import open_patient
from appointment import open_appointment
from billing import open_billing
from pharmacy import open_pharmacy
from lab import open_lab
from discharge import open_discharge
from insurance import open_insurance

def open_dashboard():
    win = tk.Tk()
    win.title("Dashboard")
    win.geometry("400x500")

    win.lift()
    win.attributes('-topmost', True)
    win.after(100, lambda: win.attributes('-topmost', False))

    tk.Label(win, text="HOSPITAL SYSTEM", font=("Arial", 16)).pack(pady=10)

    tk.Button(win, text="Doctor", command=open_doctor).pack(pady=5)
    tk.Button(win, text="Patient", command=open_patient).pack(pady=5)
    tk.Button(win, text="Appointments", command=open_appointment).pack(pady=5)
    tk.Button(win, text="Billing", command=open_billing).pack(pady=5)
    tk.Button(win, text="Pharmacy", command=open_pharmacy).pack(pady=5)
    tk.Button(win, text="Lab", command=open_lab).pack(pady=5)
    tk.Button(win, text="Discharge", command=open_discharge).pack(pady=5)
    tk.Button(win, text="Insurance", command=open_insurance).pack(pady=5)

    win.mainloop()