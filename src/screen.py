import tkinter as tk
from tkinter import messagebox

def show_me():
    messagebox.showinfo("DMC","Devil May Cry es un Juegazo")
    
window = tk.Tk()
window.title("Muejejejejeje")

labial = tk.Label(window, text="!hello word¡")
labial.pack(pady=10)

botonon = tk.Button(window, text="tocame muejejej", command=show_me)
botonon.pack(pady=10)
    
window.mainloop()