import tkinter as tk

class MyApp:
    def __init__(self):
        self.window = tk.Tk()
        self.window.title("Welcome to My App")
        self.window.geometry("400x300")


        self.window.mainloop()

app = MyApp()
