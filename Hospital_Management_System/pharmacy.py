import tkinter as tk
from tkinter import ttk
import json

def open_pharmacy():
    win = tk.Toplevel()
    win.title("Pharmacy")

    tree = ttk.Treeview(win, columns=("Patient","Medicine","Quantity"), show="headings")

    tree.heading("Patient", text="Patient")
    tree.heading("Medicine", text="Medicine")
    tree.heading("Quantity", text="Quantity")

    tree.pack(fill="both", expand=True)

    data = json.load(open("data.json"))

    for p in data["pharmacy"]:
        tree.insert("", "end", values=(p["patient"], p["medicine"], p["quantity"]))