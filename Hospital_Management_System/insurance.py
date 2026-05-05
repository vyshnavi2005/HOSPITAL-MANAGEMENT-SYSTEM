import tkinter as tk
from tkinter import ttk
import json

def open_insurance():
    win = tk.Toplevel()
    win.title("Insurance")

    tree = ttk.Treeview(win, columns=("Patient","Provider","Status"), show="headings")

    tree.heading("Patient", text="Patient")
    tree.heading("Provider", text="Provider")
    tree.heading("Status", text="Status")

    tree.pack(fill="both", expand=True)

    data = json.load(open("data.json"))

    for i in data["insurance"]:
        tree.insert("", "end", values=(i["patient"], i["provider"], i["status"]))