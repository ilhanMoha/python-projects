# import tkinter
# import tkinter.messagebox  # Importing messagebox for pop-up dialogs

# class MyGUI:
#     def __init__(self):
#         self.main_window = tkinter.Tk()  # Creates the main application window

#         self.button = tkinter.Button(self.main_window, text='Click Me!', command=self.show_message)
#         # Creates a Button widget
#         # self.main_window is the parent widget
#         # text='Click Me!' is the button label
#         # command=self.show_message connects the button to the show_message function

#         self.button.pack()  # Places the button inside the window

#         tkinter.mainloop()  # Runs the GUI event loop

#     def show_message(self):
#         tkinter.messagebox.showinfo("Response", "Button Clicked!")
#         # Shows a message box when the button is clicked
#         # "Response" is the title of the message box
#         # "Button Clicked!" is the message displayed

# if __name__ == '__main__':
#     my_gui = MyGUI()  # Creates an instance of MyGUI and runs the application

import tkinter
import tkinter.messagebox
class tusaale2:
    def __init__(self):
        self.window=tkinter.Tk()
        self.window.title('python GUI tusaale2 with button widget')
        self.window.geometry('200x100')
        self.button1=tkinter.Button(self.window , text='Click Here' , command= self.showMessage)
        self.button1.pack()
        self.window.mainloop()

    def showMessage():
        tkinter.messagebox.showinfo(title='Message', message='when clicked the button1')

main=tusaale2()