import tkinter as tk
from tkinter import ttk
import json

def open_lab():
    win = tk.Toplevel()
    win.title("Lab Module")

    tree = ttk.Treeview(win, columns=("Patient","Test","Result"), show="headings")

    tree.heading("Patient", text="Patient")
    tree.heading("Test", text="Test")
    tree.heading("Result", text="Result")

    tree.pack(fill="both", expand=True)

    data = json.load(open("data.json"))

    for l in data["lab"]:
        tree.insert("", "end", values=(l["patient"], l["test"], l["result"]))
