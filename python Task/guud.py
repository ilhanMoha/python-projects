# ASS1
import tkinter
class ASS1:
    def _init_(self):
        self.window = tkinter.Tk()
        self.window.title("Welcome to my app")
        self.window.mainloop()
my_ASS1 = ASS1()
#
# # ASS2

class ASS2:
    def _init_(self):
        self.window = tkinter.Tk()
        self.window.title("Welcome to my app")
        self.lbl = tkinter.Label(self.window, text="Welcome to python GUI programming!")
        self.lbl.pack()
        self.window.mainloop()
my_ASS2 = ASS2()
#
# ASS3
from tkinter import messagebox
class ASS3:
    def _init_(self):
        self.window = tkinter.Tk()
        self.window.title("Welcome to my app")
        self.lbl = tkinter.Label(self.window, text="Welcome to python GUI programming!")
        self.btn = tkinter.Button(self.window, text="Press Me!", command=self.click_me)
        self.lbl.pack()
        self.btn.pack()
        self.window.mainloop()

    def click_me(self):
            messagebox.showinfo('Info', 'you pressed the button' )

my_ASS3 = ASS3()

# # ASS4

class ASS4:
    def _init_(self):
        self.window = tkinter.Tk()
        self.frame1 = tkinter.Frame(self.window, bg='red', width=200, height=100)
        self.frame2 = tkinter.Frame(self.window, bg='green', width=200, height=100)
        self.frame3 = tkinter.Frame(self.window, bg='blue', width=200, height=100)
        self.frame1.pack()
        self.frame2.pack()
        self.frame3.pack(side = 'bottom')
        self.btn = tkinter.Button(self.window, text="OK")
        self.btn.pack()

        self.window.mainloop()
my_ASS4 = ASS4()

# # ASS5

#
class ASS5:
    def _init_(self):
        self.window = tkinter.Tk()
        self.window.geometry('200x100')
        self.window.title('radiobutton')
        self.lbl = tkinter.Label(self.window, text="Enter your favorite color:")
        self.lbl.pack()
        self.entry1 = tkinter.Entry(self.window)
        self.entry1.pack()
        self.window.mainloop()


my_ASS5 = ASS5()

# # ASS6

#
class ASS6:
    def _init_(self):
        self.window = tkinter.Tk()
        self.mode = tkinter.StringVar()
        self.light_radio = tkinter.Radiobutton(self.window, text='light Mode', variable= self.mode, value="light")
        self.dark_radio = tkinter.Radiobutton(self.window, text='Dark Mode', variable= self.mode, value="dark")
        self.light_radio.pack()
        self.dark_radio.pack()
        self.window.mainloop()
my_ASS6 = ASS6()

# # ASS7

class ASS7:
    def _init_(self):
        self.window = tkinter.Tk()
        self.apple = tkinter.Checkbutton(self.window, text='APPLE')
        self.banana = tkinter.Checkbutton(self.window, text='Banana')
        self.grapes = tkinter.Checkbutton(self.window, text='Grapes')
        self.apple.pack()
        self.banana.pack()
        self.grapes.pack()
        self.window.mainloop()
my_ASS7 = ASS7()

# # ASS8

class ASS8:
    def _init_(self):
        self.window = tkinter.Tk()
        self.canvas = tkinter.Canvas(self.window, width=200, height=200)
        self.canvas.create_oval(50, 50, 150, 150, fill='red')
        self.canvas.pack()
        self.window.mainloop()
my_ASS8 = ASS8()