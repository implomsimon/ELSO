from tkinter import *
root = Tk()
 
Label(root, text="A Boronkay", font=("Arial", 28), fg="white", background="magenta").pack(padx=50, pady=50)
Label(root, text="75", font=("Consolas", 72), fg="blue", background="yellow").pack(padx=150, pady=150)
Label(root, text="éves", font=("Arial", 28), fg="red", background="lightblue").pack(padx=250, pady=250)
 
root.title("12IP első tkiner feladat")
root.geometry("800x600")
 
root.mainloop()