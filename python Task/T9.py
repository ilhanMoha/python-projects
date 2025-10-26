import tkinter as tk
class T9:
    def __init__(self):
        self.form=tk.Tk()
        self.form.geometry('400x300')
        self.form.title('ListBox T')
        self.listbox=tk.Listbox(self.form)
        days=['sabti','axad','isniin','talaado','arbaco','khamiis','jimco']
        for index,day in enumerate(days):
            self.listbox.insert(index,day)
        self.listbox.insert(7,'maalin')
        self.listbox.pack(padx=10 , pady=15)
        self.form.mainloop()

myT=T9()
