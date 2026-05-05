import tkinter as tk
from tkinter import ttk
from db import connect_db

# MAIN APPOINTMENT WINDOW
def open_appointment():
    win = tk.Toplevel()
    win.title("Appointments")
    win.geometry("400x300")

    tk.Label(win, text="Appointments Module", font=("Arial", 14)).pack(pady=10)

    tk.Button(win, text="View Appointments", command=view_appointments).pack(pady=10)
    tk.Button(win, text="Book Appointment", command=book_appointment).pack(pady=10)


# VIEW APPOINTMENTS
def view_appointments():
    win = tk.Toplevel()
    win.title("View Appointments")
    win.geometry("500x300")

    tree = ttk.Treeview(win, columns=("Patient", "Doctor", "Date"), show="headings")
    tree.heading("Patient", text="Patient")
    tree.heading("Doctor", text="Doctor")
    tree.heading("Date", text="Date")
    tree.pack(fill="both", expand=True)

    conn = connect_db()
    cursor = conn.cursor()
    cursor.execute("SELECT patient_name, doctor_name, date FROM appointments")

    for row in cursor.fetchall():
        tree.insert("", tk.END, values=row)


# BOOK APPOINTMENT
def book_appointment():
    win = tk.Toplevel()
    win.title("Book Appointment")
    win.geometry("300x250")

    tk.Label(win, text="Patient Name").pack()
    patient_entry = tk.Entry(win)
    patient_entry.pack()

    tk.Label(win, text="Doctor Name").pack()
    doctor_entry = tk.Entry(win)
    doctor_entry.pack()

    tk.Label(win, text="Date").pack()
    date_entry = tk.Entry(win)
    date_entry.pack()

    def save():
        patient = patient_entry.get()
        doctor = doctor_entry.get()
        date = date_entry.get()

        conn = connect_db()
        cursor = conn.cursor()

        query = "INSERT INTO appointments (patient_name, doctor_name, date) VALUES (%s, %s, %s)"
        cursor.execute(query, (patient, doctor, date))
        conn.commit()

        print("✅ Appointment Booked")
        win.destroy()

    tk.Button(win, text="Save", command=save).pack(pady=10)