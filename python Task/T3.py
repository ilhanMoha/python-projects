import tkinter as tk
from tkinter import messagebox

class MyApp:
    def __init__(self):
        self.window = tk.Tk()
        self.window.title("Welcome to My App")
        self.window.geometry("400x300")

        self.label = tk.Label(self.window, text="Welcome to Python GUI Programming!")
        self.label.pack(pady=20)

        self.button = tk.Button(self.window, text="Press Me!", command=self.button_clicked)
        self.button.pack(pady=10)

        self.window.mainloop()

    def button_clicked(self):
        messagebox.showinfo("Message", "You pressed the button!")


app = MyApp()
