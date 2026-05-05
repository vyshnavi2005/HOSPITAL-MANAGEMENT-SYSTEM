import tkinter as tk
from tkinter import ttk
import json

def open_billing():
    win = tk.Toplevel()
    win.title("Billing")

    tree = ttk.Treeview(win, columns=("Patient","Amount","Status"), show="headings")

    tree.heading("Patient", text="Patient")
    tree.heading("Amount", text="Amount")
    tree.heading("Status", text="Status")

    tree.pack(fill="both", expand=True)

    data = json.load(open("data.json"))

    for b in data["billing"]:
        tree.insert("", "end", values=(b["patient"], b["amount"], b["status"]))