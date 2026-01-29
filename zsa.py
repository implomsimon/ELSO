import tkinter as tk
from tkinter import ttk

# Alapbeállítások
FONT_LABEL = ("Arial", 12)
FONT_ENTRY = ("Arial", 12)

root = tk.Tk()
root.title("Területszámítás – Három pont koordinátái")
root.geometry("400x350")

# Keret a mezőknek
frame = ttk.Frame(root, padding=20)
frame.pack(expand=True)

# Címkék és beviteli mezők
labels = [
    "1. pont X koordináta (0–9 999 999):",
    "1. pont Y koordináta (0–9 999 999):",
    "2. pont X koordináta (0–9 999 999):",
    "2. pont Y koordináta (0–9 999 999):",
    "3. pont X koordináta (0–9 999 999):",
    "3. pont Y koordináta (0–9 999 999):"
]

entries = []

for i, text in enumerate(labels):
    lbl = ttk.Label(frame, text=text, font=FONT_LABEL)
    lbl.grid(row=i, column=0, sticky="w", pady=4)

    entry = ttk.Entry(frame, font=FONT_ENTRY, width=20)
    entry.grid(row=i, column=1, pady=4)
    entries.append(entry)

# Saját név a jobb alsó sarokban
nev_label = ttk.Label(root, text="Készítette: ChatGPT", font=("Arial", 9))
nev_label.place(relx=1.0, rely=1.0, anchor="se", x=-5, y=-5)

root.mainloop()