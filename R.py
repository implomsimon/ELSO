import tkinter as tk
from tkinter import messagebox, filedialog
 
root = tk.Tk()
root.title("WRT54GZ-eu")
root.geometry("250x200")
 
 
 
menu_bar = tk.Menu(root)
 
file_menu = tk.Menu(menu_bar, tearoff=0)
file_menu.add_command(label="New", command=lambda: messagebox.showinfo("New", "Új fájl létrehozva"))
file_menu.add_command(label="Open", command=lambda: filedialog.askopenfilename(title="Fájl megnyitása"))
file_menu.add_separator()
file_menu.add_command(label="Exit", command=root.quit)
 
menu_bar.add_cascade(label="File", menu=file_menu)
root.config(menu=menu_bar)
 
 
 
label = tk.Label(root, text="", anchor="w", justify="left")
label.pack(anchor="w", padx=10, pady=10)
 
elemek = ["DHCP", "Static IP", "PPPoE", "PPTP", "L2ZP", "Telstra Cable"]
 
listbox = tk.Listbox(root)
for item in elemek:
    listbox.insert(tk.END, item)
 
listbox.pack(anchor="w", padx=5, pady=5)
 
def on_listbox_select(event):
    selection = listbox.curselection()
    if selection:
        index = selection[0]
        selected_text = listbox.get(index)
        label.config(text=selected_text)
 
listbox.bind("<<ListboxSelect>>", on_listbox_select)
 
root.mainloop()