import tkinter as tk
from tkinter import messagebox
import webbrowser

def openweb():
    webbrowser.open("https://www.boronkay.eu")
def valtozas():

    button1.config(text="másik...")


root = tk.Tk()

root.title("Implom Simonnnnnnnnnn")
root.geometry("800x600")

label = tk.Label(root, text="cigcigcigcigcigc",font="Arial" )
label.pack(pady=10)

button1 = tk.Button(root, text="zsa1", command=valtozas)
button2 = tk.Button(root, text="zsa2", command=openweb)

button1.pack()
button2.pack()

root.mainloop()