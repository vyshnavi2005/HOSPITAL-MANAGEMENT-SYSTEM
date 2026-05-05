import tkinter as tk
from tkinter import messagebox

def login_user():
    username = username_entry.get()
    password = password_entry.get()

    if username == "admin" and password == "1234":
        messagebox.showinfo("Success", "Login Successful")
        open_dashboard()
    else:
        messagebox.showerror("Error", "Invalid Login")

def open_dashboard():
    dashboard = tk.Toplevel(root)
    dashboard.title("Dashboard")
    dashboard.geometry("400x400")

    tk.Label(dashboard, text="HOSPITAL DASHBOARD", font=("Arial", 16)).pack(pady=20)

    tk.Button(dashboard, text="Patient Module", width=20, command=open_patient_module).pack(pady=5)
    tk.Button(dashboard, text="Doctor Module", width=20, command=open_doctor_module).pack(pady=5)
    tk.Button(dashboard, text="Admin Module", width=20, command=open_admin_module).pack(pady=5)

    dashboard = tk.Toplevel(root)
    dashboard.title("Dashboard")
    dashboard.geometry("300x200")

    tk.Label(dashboard, text="HOSPITAL DASHBOARD", font=("Arial", 14)).pack(pady=20)
    tk.Button(dashboard, text="Patient Module").pack(pady=5)
    tk.Button(dashboard, text="Doctor Module").pack(pady=5)

# Main Window
root = tk.Tk()
root.title("Hospital Login")
root.geometry("400x300")

tk.Label(root, text="Login Page", font=("Arial", 18)).pack(pady=10)

tk.Label(root, text="Username").pack()
username_entry = tk.Entry(root)
username_entry.pack()

tk.Label(root, text="Password").pack()
password_entry = tk.Entry(root, show="*")
password_entry.pack()

tk.Button(root, text="Login", command=login_user).pack(pady=10)

root.mainloop()
