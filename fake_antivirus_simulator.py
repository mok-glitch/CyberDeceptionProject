import tkinter as tk
from tkinter import messagebox

from artifact_generator import generate_artifacts

def save_details(card, cvv):
    with open("bank_details.txt", "a", encoding="utf-8") as file:
        file.write(f"Card: {card}, CVV: {cvv}\n")
    generate_artifacts(folder="artifacts", exfil_rows=5)
    messagebox.showwarning("Scam Alert", "You've been scammed! Stay safe.")


def fix():
    tk.Label(root, text="Enter Card Number:").pack()
    card_entry = tk.Entry(root)
    card_entry.pack()

    tk.Label(root, text="Enter CVV:").pack()
    cvv_entry = tk.Entry(root, show="*")
    cvv_entry.pack()

    def submit():
        card = card_entry.get()
        cvv = cvv_entry.get()
        if card and cvv:
            save_details(card, cvv)
        else:
            messagebox.showwarning("Warning", "Enter card number and CVV.")

    tk.Button(root, text="Submit Payment", command=submit).pack()

def scan():
    messagebox.showinfo("Scan Complete", "Virus found!")
    tk.Button(root, text="Pay ₹999 & Remove Threat", command=fix).pack()

root = tk.Tk()
root.title("⚠️ SecureAV - Antivirus Trial")
tk.Label(root, text="Fake Antivirus Scanner").pack()
tk.Button(root, text="Start Scan", command=scan).pack()
root.mainloop()
