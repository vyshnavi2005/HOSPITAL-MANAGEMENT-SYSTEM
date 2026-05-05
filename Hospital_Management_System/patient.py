import tkinter as tk
from tkinter import ttk
import json

def open_patient():
    win = tk.Toplevel()
    win.title("Patients")

    tree = ttk.Treeview(win, columns=("Name","Age","Disease"), show="headings")
    tree.heading("Name", text="Name")
    tree.heading("Age", text="Age")
    tree.heading("Disease", text="Disease")
    tree.pack(fill="both", expand=True)

    data = json.load(open("data.json"))
    for p in data["patients"]:
        tree.insert("", "end", values=(p["name"], p["age"], p["disease"]))