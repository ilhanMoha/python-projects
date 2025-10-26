# import tkinter
# class tusaale3:
#     def __init__(self):

#         self.frm = tkinter.Tk()
#         self.frm.geometry('400x300')
#         self.frm.title('python GUI tusaale3 with Frame Container')

#         self.top_frame = tkinter.Frame(self.frm)
#         self.buttom_frame = tkinter.Frame(self.frm)

#         self.label1 =tkinter.Label(self.top_frame, text='Label1')
#         self.label2 =tkinter.Label(self.top_frame, text='Label2')
#         self.label3 =tkinter.Label(self.top_frame, text='Label3')

#         self.button1 =tkinter.Button(self.buttom_frame, text='Button1')
#         self.button2 =tkinter.Button(self.buttom_frame, text='Button2')
#         self.button3 =tkinter.Button(self.buttom_frame, text='Button3')

#         self.top_frame.pack()
#         self.buttom_frame.pack()

#         self.label1.pack(side='left')
#         self.label2.pack(side='left')
#         self.label3.pack(side='left')

#         self.button1.pack(side='left')
#         self.button2.pack(side='left')
#         self.button3.pack(side='left')
#         self.frm.mainloop()

# my_gui=tusaale3()

import tkinter

class MyGUI:
    def __init__(self):
        self.main_window = tkinter.Tk()  # Creates the main window

        self.top_frame = tkinter.Frame(self.main_window)
        # Creates a frame to hold widgets
        # self.main_window is the parent widget

        self.bottom_frame = tkinter.Frame(self.main_window)
        # Creates another frame below the first one

        self.label1 = tkinter.Label(self.top_frame, text='Top Label 1')
        # Creates a Label inside top_frame

        self.label2 = tkinter.Label(self.top_frame, text='Top Label 2')
        # Creates another Label inside top_frame

        self.label1.pack(side='left')  # Places label1 inside the top_frame to the left
        self.label2.pack(side='left')  # Places label2 inside the top_frame to the left

        self.top_frame.pack()  # Places top_frame inside the main window
        self.bottom_frame.pack()  # Places bottom_frame inside the main window

        tkinter.mainloop()  # Runs the event loop

if __name__ == '__main__':
    my_gui = MyGUI()  # Runs the GUI
