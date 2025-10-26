import tkinter as tk

class MyApp:
    def __init__(self):
        self.window = tk.Tk()
        self.window.title("Welcome to My App")
        self.window.geometry("300x300")

        self.canvas = tk.Canvas(self.window, width=200, height=200, bg="white")
        self.canvas.pack(pady=20)

        self.canvas.create_oval(50, 50, 150, 150, fill="red")

        self.window.mainloop()

app = MyApp()
