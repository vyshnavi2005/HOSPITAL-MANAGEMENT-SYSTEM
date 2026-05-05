import tkinter as tk
from tkinter import ttk
import json

def open_doctor():
    win = tk.Toplevel()
    win.title("Doctors")

    tree = ttk.Treeview(win, columns=("Name","Specialization"), show="headings")
    tree.heading("Name", text="Name")
    tree.heading("Specialization", text="Specialization")
    tree.pack(fill="both", expand=True)

    data = json.load(open("data.json"))
    for d in data["doctors"]:
        tree.insert("", "end", values=(d["name"], d["specialization"]))