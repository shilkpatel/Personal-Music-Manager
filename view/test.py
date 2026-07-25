import tkinter as tk
import os
from tkinter import Label
class testWindow():
    def __init__(self):
        #Create UI in init block
        self.root=tk.Tk()
        listbox = tk.Listbox(self.root)
        listbox.pack()
        for i in os.listdir("C:\\Users\\User\\Music\\music folder"):
            listbox.insert(tk.END,i)
        self.root.mainloop()
        
    