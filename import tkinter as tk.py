import tkinter as tk

root = tk.Tk()

root.title("Egyszerű Tkinter példa")

root.geometry("400x100") 


label = tk.Label(root, text="label", font="Arial")
label.pack(pady=10)

def change_label_text():

    label.config(text="Button")


button = tk.Button(root, text="Változtasd meg", command=change_label_text)
button.pack()

root.mainloop()