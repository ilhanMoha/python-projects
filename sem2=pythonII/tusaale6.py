import tkinter

class MyGUI:
    def __init__(self):
        self.main_window = tkinter.Tk()

        self.var1 = tkinter.IntVar()
        self.var2 = tkinter.IntVar()

        self.check1 = tkinter.Checkbutton(self.main_window, text='Python', variable=self.var1)
        self.check2 = tkinter.Checkbutton(self.main_window, text='Java', variable=self.var2)

        self.check1.pack()
        self.check2.pack()

        tkinter.mainloop()

if __name__ == '__main__':
    my_gui = MyGUI()
