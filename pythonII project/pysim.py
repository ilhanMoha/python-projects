import sqlite3
import FreeSimpleGUI as sg
import re
conn = sqlite3.connect("event_data.db")
cursor = conn.cursor()
cursor.execute("""
    CREATE TABLE IF NOT EXISTS custom_registration (
        id INTEGER PRIMARY KEY AUTOINCREMENT,
        name TEXT,
        phone TEXT,
        event TEXT
    )
""")
conn.commit()
conn.close()
# Lists to store data
customers = []
halls = []
bookings = []

# Tab 1: Customer
customer_layout = [
    [sg.Text("Customer NAME"), sg.InputText(key="cust_name")],
    [sg.Text("Phone"), sg.Input(key="cust_phone")],
    [sg.Text("Email"), sg.Input(key="cust_email")],
    [sg.Text("Event Type"), sg.Input(key="cust_type")],
    [sg.Button("Save Customer"), sg.Button("View Customers")]
]

# Tab 2: Halls
halls_layout = [
    [sg.Text("Hall ID"), sg.Input(key="hall_id")],
    [sg.Text("Name"), sg.Input(key="hall_name")],
    [sg.Text("Capacity"), sg.Input(key="hall_capacity")],
    [sg.Text("Price"), sg.Input(key="hall_price")],
    [sg.Button("Save Hall"), sg.Button("View Halls")]
]

# Tab 3: Booking
booking_layout = [
    [sg.Text("Booking ID"), sg.Input(key="book_id")],
    [sg.Text("Customer ID"), sg.Input(key="book_cust_id")],
    [sg.Text("Hall ID"), sg.Input(key="book_hall_id")],
    [sg.Text("Date"), sg.Input(key="book_date")],
    [sg.Text("Time"), sg.Input(key="book_time")],
    [sg.Text("Payment"), sg.Input(key="book_payment")],
    [sg.Button("Save Booking"), sg.Button("View Bookings")]
]

# Window layout
layout = [
    [sg.TabGroup([[
        sg.Tab("Customer", customer_layout),
        sg.Tab("Halls", halls_layout),
        sg.Tab("Booking", booking_layout)
    ]])],
    [sg.Text("", key="msg", size=(50, 1), text_color='white', background_color='gray')],
    [sg.Multiline("", key="output", size=(70, 10))],
    [sg.Button("Exit")]
]

window = sg.Window("Event Management System", layout)

# Validation functions
def is_number(val): return val.isdigit()
def is_text(val): return val.isalpha()
def is_email(email): return re.match(r"[^@]+@[^@]+\.[^@]+", email)

# Event loop
while True:
    event, values = window.read()
    if event in (sg.WIN_CLOSED, "Exit"):
        break

    msg = ""
    if event == "Save Customer":
        cid, phone, email, etype = values["cust_name"], values["cust_phone"], values["cust_email"], values["cust_type"]
        if not (is_text(cid) and is_number(phone) and is_email(email) and etype.isalpha()):
            msg = "❌ Fadlan gali xog sax ah ee Customer."
        else:
            customers.append({"Name": cid, "Phone": phone, "Email": email, "Type": etype})
            msg = "✅ Customer saved."

    elif event == "View Customers":
        out = "📋 Customers:\n"
        for c in customers:
            out += f"{c}\n"
        window["output"].update(out)

    elif event == "Save Hall":
        hid, name, cap, price = values["hall_id"], values["hall_name"], values["hall_capacity"], values["hall_price"]
        if not (is_number(hid) and name.isalpha() and is_number(cap) and is_number(price)):
            msg = "❌ Fadlan gali xog sax ah ee Hall."
        else:
            halls.append({"ID": hid, "Name": name, "Capacity": cap, "Price": price})
            msg = "✅ Hall saved."

    elif event == "View Halls":
        out = "🏛️ Halls:\n"
        for h in halls:
            out += f"{h}\n"
        window["output"].update(out)

    elif event == "Save Booking":
        bid = values["book_id"]
        cid = values["book_cust_id"]
        hid = values["book_hall_id"]
        date = values["book_date"]
        time = values["book_time"]
        payment = values["book_payment"]
        if not (is_number(bid) and is_number(cid) and is_number(hid) and date and time and is_number(payment)):
            msg = "❌ Fadlan gali xog sax ah ee Booking."
        else:
            bookings.append({
                "ID": bid, "CustomerID": cid, "HallID": hid,
                "Date": date, "Time": time, "Payment": payment
            })
            msg = "✅ Booking saved."

    elif event == "View Bookings":
        out = "🗓️ Bookings:\n"
        for b in bookings:
            out += f"{b}\n"
        window["output"].update(out)

    window["msg"].update(msg)

window.close()
