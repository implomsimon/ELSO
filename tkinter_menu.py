import tkinter as tk
from tkinter import filedialog, messagebox
 
# Ablak létrehozása
root = tk.Tk()
root.title("Notepad++")
root.geometry("300x250")
 
# Főmenü létrehozása
menu = tk.Menu(root)
root.config(menu=menu)
 
# --- File menü ---
filemenu = tk.Menu(menu, tearoff=0)
menu.add_cascade(label="File", menu=filemenu)
filemenu.add_command(label="New")
filemenu.add_command(label="Open")
filemenu.add_command(label="Save")
filemenu.add_separator()
filemenu.add_command(label="Exit", command=root.quit)
 
# --- Setup menü (feltételezett, későbbi bővítéshez) ---
setupmenu = tk.Menu(menu, tearoff=0)
menu.add_cascade(label="Setup", menu=setupmenu)
setupmenu.add_command(label="Network Settings")
setupmenu.add_command(label="Device Settings")
 
# --- Settings menü ---
settingsmenu = tk.Menu(menu, tearoff=0)
menu.add_cascade(label="Settings", menu=settingsmenu)
 
settingsmenu.add_command(label="Preferences...")
settingsmenu.add_command(label="Style Configurator...")
settingsmenu.add_command(label="Shortcut Mapper...")
 
# Import almenü
importmenu = tk.Menu(settingsmenu, tearoff=0)
settingsmenu.add_cascade(label="Import", menu=importmenu)
importmenu.add_command(label="Import Plugin(s)...")
importmenu.add_command(label="Import Style Theme(s)...")
 
settingsmenu.add_separator()
settingsmenu.add_command(label="Edit Popup Context Menu...")
 
# --- Run menü ---
runmenu = tk.Menu(menu, tearoff=0)
menu.add_cascade(label="Run", menu=runmenu)
 
runmenu.add_command(label="Run...")
runmenu.add_separator()
runmenu.add_command(label="Get PHP help")
runmenu.add_command(label="Wikipwdia search")
runmenu.add_command(label="Open selected file in new instance")
runmenu.add_separator()
runmenu.add_command(label="Modify Shortcut / Delete Command...")
 
# --- Help menü (feltételezett) ---
helpmenu = tk.Menu(menu, tearoff=0)
menu.add_cascade(label="Help", menu=helpmenu)
helpmenu.add_command(label="Help Topics")
helpmenu.add_command(label="About")
 
 
# Fő eseményciklus indítása
root.mainloop()