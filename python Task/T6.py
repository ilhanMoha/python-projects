import tkinter as tk
from tkinter import messagebox

class MyApp:
    def __init__(self):
        self.window = tk.Tk()
        self.window.title("Welcome to My App")
        self.window.geometry("300x250")


        self.label = tk.Label(self.window, text="Choose a display mode:")
        self.label.pack(pady=10)


        self.mode = tk.StringVar(value="Light")


        self.light_radio = tk.Radiobutton(self.window, text="Light Mode", variable=self.mode, value="Light")
        self.light_radio.pack()


        self.dark_radio = tk.Radiobutton(self.window, text="Dark Mode", variable=self.mode, value="Dark")
        self.dark_radio.pack()


        self.show_button = tk.Button(self.window, text="Show Mode", command=self.show_selected_mode)
        self.show_button.pack(pady=10)

        self.window.mainloop()

    def show_selected_mode(self):
        selected = self.mode.get()
        messagebox.showinfo("Selected Mode", f"You selected: {selected} Mode")


app = MyApp()
