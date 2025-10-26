import tkinter

class MyGUI:
    def __init__(self):
        self.main_window = tkinter.Tk()

        self.radio_var = tkinter.IntVar()  # Stores the selected radio button value

        self.radio1 = tkinter.Radiobutton(self.main_window, text='Option 1', variable=self.radio_var, value=1)
        self.radio2 = tkinter.Radiobutton(self.main_window, text='Option 2', variable=self.radio_var, value=2)

        self.radio1.pack()
        self.radio2.pack()

        tkinter.mainloop()

if __name__ == '__main__':
    my_gui = MyGUI()
