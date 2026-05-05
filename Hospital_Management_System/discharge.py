import tkinter as tk
from tkinter import ttk
import json

def open_discharge():
    win = tk.Toplevel()
    win.title("Discharge")

    tree = ttk.Treeview(win, columns=("Patient","Date","Status"), show="headings")

    tree.heading("Patient", text="Patient")
    tree.heading("Date", text="Date")
    tree.heading("Status", text="Status")

    tree.pack(fill="both", expand=True)

    data = json.load(open("data.json"))

    for d in data["discharge"]:
        tree.insert("", "end", values=(d["patient"], d["date"], d["status"]))