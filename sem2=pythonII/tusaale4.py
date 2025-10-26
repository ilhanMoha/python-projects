import tkinter

class MyGUI:
    def __init__(self):
        self.main_window = tkinter.Tk()  # Creates the main window

        self.label = tkinter.Label(self.main_window, text='Enter your name:')
        # Creates a Label widget

        self.entry = tkinter.Entry(self.main_window)
        # Creates an Entry widget for user input

        self.button = tkinter.Button(self.main_window, text='Submit', command=self.show_name)
        # Creates a button that calls show_name() when clicked

        self.label.pack()  # Places the label inside the window
        self.entry.pack()  # Places the entry field inside the window
        self.button.pack()  # Places the button inside the window

        tkinter.mainloop()  # Runs the GUI event loop

    def show_name(self):
        name = self.entry.get()  # Retrieves the text from the Entry widget
        print("Entered Name:", name)  # Prints the entered name in the terminal

if __name__ == '__main__':
    my_gui = MyGUI()
