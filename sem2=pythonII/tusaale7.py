import tkinter

class MyGUI:
    def __init__(self):
        self.main_window = tkinter.Tk()

        self.canvas = tkinter.Canvas(self.main_window, width=200, height=200)
        self.canvas.create_rectangle(50, 50, 150, 150, fill="blue")
        # Draws a blue rectangle on the canvas

        self.canvas.pack()  # Places the canvas inside the window

        tkinter.mainloop()

if __name__ == '__main__':
    my_gui = MyGUI()
