import tkinter as tk


root = tk.Tk()
root.title("Listbox példa")
root.geometry("250x200")


label = tk.Label(root, text="label")
label.pack(pady=10)



elemek = ["Alma", "Banán", "Cseresznye", "Dinnye", "Szőlő"]

listbox = tk.Listbox(root)

for item in elemek:

    listbox.insert(tk.END, item)

listbox.pack(pady=10)

def on_listbox_select(event):

    selection = listbox.curselection()

    if selection:

        index = selection[0]
        selected_text = listbox.get(index)
        label.config(text=selected_text)


listbox.bind("<<ListboxSelect>>", on_listbox_select)


root.mainloop()