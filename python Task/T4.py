import tkinter as tk
from tkinter import messagebox

class MyApp:
    def __init__(self):
        self.window = tk.Tk()
        self.window.title("Welcome to My App")
        self.window.geometry("400x300")

        self.top_frame = tk.Frame(self.window, bg="lightblue", height=100)
        self.top_frame.pack(fill="both", expand=True)

        self.label = tk.Label(self.top_frame, text="Welcome to Python GUI Programming!")
        self.label.pack(pady=10)

        self.middle_frame = tk.Frame(self.window, bg="lightgreen", height=100)
        self.middle_frame.pack(fill="both", expand=True)

        self.press_button = tk.Button(self.middle_frame, text="Press Me!", command=self.button_clicked)
        self.press_button.pack(pady=10)

        self.bottom_frame = tk.Frame(self.window, bg="lightgray", height=100)
        self.bottom_frame.pack(fill="both", expand=True)

        self.ok_button = tk.Button(self.bottom_frame, text="OK", command=self.ok_clicked)
        self.ok_button.pack(pady=10)

        self.window.mainloop()

    def button_clicked(self):
        messagebox.showinfo("Message", "You pressed the button!")

    def ok_clicked(self):
        messagebox.showinfo("Info", "You pressed OK!")

app = MyApp()
