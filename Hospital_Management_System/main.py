import tkinter as tk
from tkinter import messagebox
import json
from dashboard import open_dashboard

def load_users():
    try:
        with open("users.json", "r") as f:
            return json.load(f)
    except:
        return {}

def save_users(data):
    with open("users.json", "w") as f:
        json.dump(data, f)

def login():
    u = user.get()
    p = pwd.get()
    users = load_users()

    if u in users and users[u] == p:
        messagebox.showinfo("Success", "Login Successful")
        open_dashboard()
    else:
        messagebox.showerror("Error", "Invalid")

def signup():
    u = user.get()
    p = pwd.get()
    users = load_users()

    users[u] = p
    save_users(users)
    messagebox.showinfo("Success", "Account Created")

root = tk.Tk()
root.title("Login")

tk.Label(root, text="Username").pack()
user = tk.Entry(root)
user.pack()

tk.Label(root, text="Password").pack()
pwd = tk.Entry(root, show="*")
pwd.pack()

tk.Button(root, text="Login", command=login).pack(pady=5)
tk.Button(root, text="Signup", command=signup).pack(pady=5)

root.mainloop()