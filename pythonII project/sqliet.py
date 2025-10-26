import sqlite3
import tkinter as tk
from tkinter import messagebox

conn = sqlite3.connect('employee.db')
cursor = conn.cursor()
cursor.execute('''
CREATE TABLE IF NOT EXISTS employeees(
    id INTEGER PRIMARY KEY AUTOINCREMENT,
    name Text not NULL,
    age INTEGER NOT NULL,
    email TEXT NULL
)
''')

# xogta hada aan abuure aa database-ka lagu shubi doonaa
conn.commit()

def insert_employee(name, age, email):
    cursor.execute('INSERT INTO EMPLOYEES (name, age, email) VALUES(?,?,?)', (name , age , email))
    conn.commit()

def get_employees():
    cursor.execute('SELECT * FROM EMPLOYEES')
    # conn.commit()
    return cursor.fetchall()

def add_employee():
    name = name_entry.get()
    age = age_entry.get()
    email = email_entry.get()
    if name and age.isdigit() and email:
        insert_employee(name,int(age),email)
        # messagebox.showinfo(title= "Success", message="Employee added successfully")
        name_entry.delete(first=0 , last= tk.END)
        age_entry.delete(first=0 , last= tk.END)
        email_entry.delete(first=0 ,last= tk.END)
        show_employees()
    else:
        messagebox.showerror(title='Error', message='please enter a name ,age and emale')

def show_employees():
    user_list.delete(first=0 , last= tk.END)
    employees = get_employees()
    for employee in employees:
        user_list.insert(tk.END , f"{employee[0]}. {employee[1]} - {employee[2]} years ago - {employee[3]}")

form = tk.Tk();
form.geometry('500x400');
form.title('Employee Information');

# lebal1 kaa iska leh
label = tk.Label(form, text ='Name').grid(row=0 , column=0 , padx=10 , pady=5);
name_entry=tk.Entry(form);
name_entry.grid(row=0 , column=1);

# lebel2 gaa leh
label2 =tk.Label(form, text='Age').grid(row=1 , column=0 , padx=10 , pady=5);
age_entry = tk.Entry(form);
age_entry.grid(row=1 , column=1);

# lebel 3 gaa leh
lebel3 = tk.Label(form, text='Email').grid(row=2 , column=0 , padx=10 , pady=5);
email_entry = tk.Entry(form);
email_entry.grid(row=2 , column=1);

# button-kaa leh
btnAction = tk.Button(form, text='Add User', command= add_employee ).grid(row=3 , column=0 ,columnspan=2 , padx=10 , pady=5);
user_list = tk.Listbox(form,width=50);
user_list.grid(row=4 , column=0 , columnspan=2 , padx=10 , pady=10);

# run-gareyn tii waaye
show_employees()
form.mainloop();
conn.close()