from tkinter import *
from tkinter import messagebox

root=Tk()
root.title("boro")
def zsa():
    print("Szia!/Hi!")
    print("Viszlát!/Bye!")


def cig():
    any = messagebox.showinfo("12 P","GOAT")


bori1=Button(root,text="Gomb1",command=cig())
bori1.place(x=50, y=50)

bori2=Button(root,text="Gomb2",command=cig())
bori2.place(x=100, y=100)

bori3=Button(root,text="Gomb3",command=cig())
bori3.place(x=150, y=150)


root.mainloop()

