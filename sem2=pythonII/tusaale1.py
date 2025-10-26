# import tkinter

# class MyGUI:

#     def __init__(self):

#         self.main_window = tkinter.Tk()

#         # Creates the main window

#         self.label = tkinter.Label(self.main_window, text='Hello, Tkinter!')

#         # Creates a Label widget and assigns it to self.label
#         # self.main_window is the parent widget where the label will be placed
#         # text='Hello, Tkinter!' sets the text that appears in the label

#         self.label.pack()

#         # The pack() method places the label inside the main window.
#         # Without pack(), the widget will not be displayed.

#         tkinter.mainloop()  # Runs the event loop to keep the window open

# if __name__ == '__main__':

#     my_gui = MyGUI()

#     # Creates an instance of MyGUI and starts the GUI


import tkinter

class tusaale1:
    def __init__(self):
        self.app = tkinter.Tk()
        self.app.geometry('400x300')
        self.app.title('python GUI tusaale1 with label widget')
        self.lbl = tkinter.Label(self.app , text= 'Label 1')
        self.lbl.pack()
        self.app.mainloop()

my_gui2 =tusaale1()