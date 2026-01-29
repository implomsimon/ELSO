import tkinter as tk

def onclick():
    print("cigany")

root = tk.Tk()
root.title("nemtommiez")

button=tk.Button(root, text="Kattints ide", command=onclick)
button.pack(padx=20,pady=20)
root.mainloop()