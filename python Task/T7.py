import tkinter as tk
from tkinter import messagebox

class MyApp:
    def __init__(self):
        self.window = tk.Tk()
        self.window.title("Welcome to My App")
        self.window.geometry("300x250")


        self.label = tk.Label(self.window, text="Select your favorite fruits:")
        self.label.pack(pady=10)

        self.apple_var = tk.BooleanVar()
        self.banana_var = tk.BooleanVar()
        self.grapes_var = tk.BooleanVar()

        self.apple_cb = tk.Checkbutton(self.window, text="Apple", variable=self.apple_var)
        self.apple_cb.pack()

        self.banana_cb = tk.Checkbutton(self.window, text="Banana", variable=self.banana_var)
        self.banana_cb.pack()

        self.grapes_cb = tk.Checkbutton(self.window, text="Grapes", variable=self.grapes_var)
        self.grapes_cb.pack()

        self.show_button = tk.Button(self.window, text="Show Selected Fruits", command=self.show_fruits)
        self.show_button.pack(pady=10)

        self.window.mainloop()

    def show_fruits(self):
        selected = []
        if self.apple_var.get():
            selected.append("Apple")
        if self.banana_var.get():
            selected.append("Banana")
        if self.grapes_var.get():
            selected.append("Grapes")

        if selected:
            message = "You selected: " + ", ".join(selected)
        else:
            message = "No fruits selected."

        messagebox.showinfo("Fruit Selection", message)


app = MyApp()
