import FreeSimpleGUI as sg
import sqlite3

connection = sqlite3.connect("registration.db")
cursor = connection.cursor()

cursor.execute("""
CREATE TABLE IF NOT EXISTS custom(
                id INTEGER PRIMARY KEY AUTOINCREMENT,
                name TEXT NOT NULL,
                phone TEXT NOT NULL,
                event TEXT NOT NULL
                )
""")

connection.commit()

cursor.execute("""
CREATE TABLE IF NOT EXISTS halls(
                id INTEGER PRIMARY KEY AUTOINCREMENT,
                hall TEXT NOT NULL,
                capacity INTEGER NOT NULL,
                price$ INTEGER NOT NULL
                )
""")
connection.commit()

cursor.execute("""
DROP TABLE IF EXISTS booking
""")
connection.commit()

cursor.execute("""
CREATE TABLE IF NOT EXISTS booking(
                id INTEGER PRIMARY KEY AUTOINCREMENT,
                date TEXT NOT NULL,
                time TEXT NOT NULL,
                custom_id INTEGER NOT NULL,
                hall_id INTEGER NOT NULL,
                payment TEXT NOT NULL,
                FOREIGN KEY (custom_id) REFERENCES custom(id),
                FOREIGN KEY (hall_id) REFERENCES halls(id)

                )
""")
connection.commit()
connection.close()



######################################## Reagistration custom ##################################

def Custom_registration():
    layout1 = [
        [sg.Column([
            [sg.Text("Name", font=("poppins",15, ), background_color="#e3f2fd", text_color="black",), sg.InputText(key="-NAME-", font=("popins",15),size=(25,0))],
            [sg.Text("Phone", font=("poppins",15), background_color="#e3f2fd", text_color="black"), sg.Input(key="-PHONE-", font=("popins",15),size=(25,0))],
            [sg.Text("Event", font=("poppins",15), background_color="#e3f2fd", text_color="black"), sg.InputText(key="-EVENT-", font=("popins",15),size=(25,0))],
            [
                sg.Button("Save", font=("poppins",10), size=(10,0),  button_color="#303f9f", pad=(10,0)),
                sg.Button("Exit", font=("poppins",10), size=(10,0), button_color="#303f9f" )
            ]
        ],
        element_justification="center",
        justification="center",
        expand_x=True,
        background_color="#e3f2fd",
        pad=(0,50)
        ),
    ]]

    window2 = sg.Window("custom", layout1, resizable=True, size=(500,400), background_color="#e3f2fd")
    while True:
        event, values = window2.read()
        if event == sg.WINDOW_CLOSED or event == "Exit":
            break
        elif event == "Save":
            name = values["-NAME-"]
            phone = values["-PHONE-"]
            event_name = values["-EVENT-"]

            if not name or not phone or not event_name:
                sg.popup("Fadlan buuxi dhamaan meelaha!")
            elif name.isdigit():
                sg.popup("Magaca sax ma aha!")
            elif len(name) < 3:
                sg.popup("Magaca waa inuu ka yaraadaa 3 xaraf!")
            elif event_name.isdigit():
                sg.popup("Magaca dhacdada sax ma aha!")
            elif len(event_name) < 3:
                sg.popup("Magaca dhacdada waa inuu ka yaraadaa 3 xaraf!")
            elif not phone.isdigit():
                sg.popup("Lambarka telefoonka sax ma aha!")
            elif not ((phone.startswith("061") and len(phone) == 10) or
                        (phone.startswith("61") and len(phone) == 9) or
                        (phone.startswith("077") and len(phone) == 10) or
                        (phone.startswith("77") and len(phone) == 9)):
                sg.popup("Lambarka telefoonka sax ma aha!")
            else:
                # Save to database
                connection = sqlite3.connect("registration.db")
                cursor = connection.cursor()
                cursor.execute("INSERT INTO custom (name,phone,event) values(?,?,?)",(name,phone,event_name))
                connection.commit()
                connection.close()
                sg.popup("Waxaa la keydiyey!")
                # Clear the input fields
                window2["-NAME-"].update("")
                window2["-PHONE-"].update("")
                window2["-EVENT-"].update("")

    window2.close()


############################################# Hall registration #############################################

def Halls_registration():
    layout2 = [
        [sg.Column([
            [sg.Text("Hall name", font=("poppins",15 ), background_color="#e3f2fd", text_color="black"), sg.InputText(key="-HALLNAME-", font=("poppins",10),size=(30,0))],
            [sg.Text("Capacity", font=("poppins",15),background_color="#e3f2fd", text_color="black"), sg.InputText(key="-TAKE-", font=("poppins",10), size=(30,0))],
            [sg.Text("Price $", font=("poppins",15),background_color="#e3f2fd", text_color="black"), sg.InputText(key="-PRICE-", font=("poppins",10), size=(30,0))],
            [sg.Button("Save",button_color="#303f9f", size=(10,0), font=("poppins",10)), sg.Button("Exit",button_color="#303f9f", size=(10,0), font=("poppins",10))],
        ],
        element_justification="center",
        expand_x=True,
        background_color="#e3f2fd",
        pad=(0,50)
        ),
    ]]

    window3 = sg.Window("Halls", layout2, resizable=True, size=(500,400),background_color="#e3f2fd")
    while True:
        event, values = window3.read()
        if event == sg.WINDOW_CLOSED or event == "Exit":
            break
        if event == "Save":
            hall_name = values["-HALLNAME-"]
            capacity = values["-TAKE-"]
            price = values["-PRICE-"]

            if not hall_name or not capacity or not price:
                sg.popup("Fadlan buuxi dhamaan meelaha!")
            elif not hall_name.isalnum():
                sg.popup("Magaca hallka sax ma aha!")
            elif len(hall_name) < 6:
                sg.popup("Magaca hallka waa inuu ka yaraadaa 6 xaraf!")
            elif not capacity.isdigit():
                sg.popup("Lambarka capacity-ga sax ma aha!")
            elif not price.isdigit():
                sg.popup("Qiimaha sax ma aha!")
            else:
                capacity = int(capacity)
                price = int(price)
                if capacity < 20:
                    sg.popup("Capacity-ga aad gelisay waa yar!")
                elif capacity > 500:
                    sg.popup("Capacity-ga aad gelisay waa weyn!")
                elif price < 100:
                    sg.popup("Qiimaha aad gelisay waa yar!")
                elif price > 10000:
                    sg.popup("Qiimaha aad gelisay waa weyn!")
                else:
                    # Save to database
                    connection = sqlite3.connect("registration.db")
                    cursor = connection.cursor()
                    cursor.execute("INSERT INTO halls (hall,capacity,price$) values(?,?,?)",(hall_name,capacity,price))
                    connection.commit()
                    connection.close()
                    sg.popup("Hall-ka waa la keydiyey!")
                    # Clear the input fields
                    window3["-HALLNAME-"].update("")
                    window3["-TAKE-"].update("")
                    window3["-PRICE-"].update("")

    window3.close()

###################################### Hall Table ############################################

def hall_table():
    connection = sqlite3.connect("registration.db")
    cursor = connection.cursor()
    cursor.execute("SELECT* FROM halls")
    our_hall = cursor.fetchall()
    connection.close()

    layout = [
        [sg.Column([
            [sg.Text("Hall data", font=("poppins",15,"bold"), text_color="black", background_color="#e3f2fd")],
            [sg.Table(
                values=our_hall,
                headings= ["ID","Hall name","Capacity","Price$"] ,
                enable_events=True,
                auto_size_columns=True,
                justification="left",
                key="-HALLTABLE-",
            )],
            [sg.Button("Exit",button_color="#303f9f", font=("poppins",10))]
        ],
        justification="center",
        element_justification="center"
        )]
    ]

    hall_table = sg.Window("hall table",layout, resizable=True, size=(500,400))
    while True:
        event, values = hall_table.read()
        if event == sg.WINDOW_CLOSED or event == "Exit":
            break

    hall_table.close()


def select_hallid():
    connection = sqlite3.connect("registration.db")
    cursor = connection.cursor()
    cursor.execute("SELECT* FROM halls")
    halls = cursor.fetchall()
    connection.close()
    return halls

def select_custid():
    connection = sqlite3.connect("registration.db")
    cursor = connection.cursor()
    cursor.execute("SELECT* FROM custom")
    customer  = cursor.fetchall()
    connection.close()
    return customer

##########################################  Booking ###########################################

def Booking_event():
    halls = select_hallid()
    display_hallid = [f"ID: {hall[0]} | Hall: {hall[1]} | Capacity: {hall[2]} | Price: {hall[3]}" for hall in halls]

    customer = select_custid()
    display_custid = [f"ID: {cust[0]} | name: {cust[1]} | phone: {cust[2]} | event: {cust[3]}" for cust in customer]

    layout3 = [
        [sg.Column([
            [
                sg.Text("Date", font=("poppins",15),background_color="#e3f2fd", text_color="black"),
                sg.Input(key="-DATE-", font=("poppins",10))
            ],
            [
                sg.CalendarButton("Pick Date", target="-DATE-",
                                format="%Y-%m-%d", font=("poppins",10),button_color="#303f9f")
            ],
            [
                sg.Text("Time",font=("poppins",15),background_color="#e3f2fd", text_color="black"),
                sg.Input(key="-TIME-", font=("poppins",10))
            ],
            [
                sg.Text("Hall ID",font=("poppins",15),background_color="#e3f2fd", text_color="black"),
                sg.Combo(values=display_hallid, key="-HALL_COMBO-", font=("poppins",10), readonly=True)
            ],
            [
                sg.Text("Cust ID",font=("poppins",15),background_color="#e3f2fd", text_color="black"),
                sg.Combo(values=display_custid, key="-CUST_COMBO-", font=("poppins",10), readonly=True)
            ],
            [
                sg.Radio("Paid",group_id="payment",key="-PAID-",default=True),
                sg.Radio("Unpaid", group_id="payment",key="-UNPAID-")
            ],
            [
                sg.Button("Book",font=("poppins",10), button_color="#303f9f", size=(10,0)),
                sg.Button("Exit",font=("poppins",10), button_color="#303f9f", size=(10,0))
            ]
        ],
        justification="center",
        element_justification="center",
        pad=(50,50),
        expand_x=True,
        background_color="#e3f2fd"
        )]
    ]

    window4 = sg.Window("Booking", layout3,resizable=True, size=(500,600), background_color="#e3f2fd")
    while True:
        event, values = window4.read()
        if event == sg.WINDOW_CLOSED or event == "Exit":
            break
        elif event == "Book":
            date = values["-DATE-"]
            time = values["-TIME-"]
            hall_id = values["-HALL_COMBO-"]
            cust_id = values["-CUST_COMBO-"]

            if not date or not time or not hall_id or not cust_id:
                sg.popup("Fadlan buuxi dhamaan meelaha!")
            elif not time.replace(":", "").isdigit() or len(time.split(":")) != 2:
                sg.popup("Waqtiga sax ma aha! (Tusaale: 14:30)")
            else:
                payment_status = "Paid" if values["-PAID-"] else "Unpaid"
                selected_hall = hall_id.split("|")[0].split(":")[1].strip()
                selected_cust = cust_id.split("|")[0].split(":")[1].strip()

                # Save to database
                connection = sqlite3.connect("registration.db")
                cursor = connection.cursor()
                cursor.execute("INSERT INTO booking (date,time,hall_id,custom_id,payment) values(?,?,?,?,?)",
                (date, time, selected_hall, selected_cust, payment_status))
                connection.commit()
                cursor.execute("SELECT * FROM booking")
                data = cursor.fetchall()
                print("Xogta ku jirta booking table:")
                connection.close()
                sg.popup("Waa la keydiyey!")
                # Clear the input fields
                window4["-DATE-"].update("")
                window4["-TIME-"].update("")
                window4["-HALL_COMBO-"].update("")
                window4["-CUST_COMBO-"].update("")

    window4.close()



###################################### Booking Table ############################################

def booking_table():
    connection = sqlite3.connect("registration.db")
    cursor = connection.cursor()
    cursor.execute("""
        SELECT
            b.id,
            b.date,
            b.time,
            c.name as custom_name,
            h.hall as hall_name,
            b.payment
        FROM booking b
        JOIN custom c ON b.custom_id = c.id
        JOIN halls h ON b.hall_id = h.id
    """)
    booked_data = cursor.fetchall()
    connection.close()

    layout = [
        [sg.Column([
            [sg.Text("Booking data", font=("poppins",15,"bold"), text_color="black", background_color="#e3f2fd")],
            [sg.Table(
                values=booked_data,
                headings=["ID","Date","Time","Custom Name","Hall Name","Payment"],
                enable_events=True,
                auto_size_columns=True,
                justification="left",
                key="-BOOKINGTABLE-"
            )],
            [sg.Button("Exit",button_color="#303f9f", font=("poppins",10))]
        ],
        justification="center",
        element_justification="center",
        background_color="#e3f2fd"
        )]
    ]

    booking_table = sg.Window("Booking table",layout, resizable=True, size=(600,400),background_color="#e3f2fd")
    while True:
        event, values = booking_table.read()
        if event == sg.WINDOW_CLOSED or event == "Exit":
            break

    booking_table.close()



###################################### custom table #####################################

connection = sqlite3.connect("registration.db")
cursor = connection.cursor()
cursor.execute("SELECT* FROM custom")
my_custom = cursor.fetchall()
connection.close()
def custom_table():
    global my_custom
    layout = [
        [sg.Column([
                [sg.Text("Custom data", font=("poppins",15,"bold"), text_color="black", background_color="#e3f2fd")],
                [sg.Table(
                    values=my_custom,
                    headings=["ID","Name","Phone","Event"],
                    auto_size_columns=True,
                    justification="left",
                    key="-CUSTOMTABLE-",
                    enable_events=True
                )],
                [sg.Button("Exit",button_color="#303f9f", font=("poppins",10))]

        ],
        justification="center",
        element_justification="center",
        background_color="#e3f2fd"
        )]
    ]

    custom_window = sg.Window("All Data View", layout, resizable=True,size=(500,400),background_color="#e3f2fd")

    while True:
        event, values = custom_window.read()
        if event == sg.WINDOW_CLOSED or event == "Exit":
            break



    custom_window.close()


############################################ view all data ####################################

def View_data():
    layout = [
        [sg.Column([
            [sg.Text("SAFAARI EVENT DATA",font=("poppins",25,"bold"),background_color="#e3f2fd",text_color="black")],
            [sg.Button("Custom data",font=("poppins",10),button_color="#303f9f",expand_x=True,pad=(0,5))],
            [sg.Button("Hall data",font=("poppins",10),button_color="#303f9f",expand_x=True,pad=(0,5))],
            [sg.Button("Booking data",font=("poppins",10),button_color="#303f9f",expand_x=True,pad=(0,5))],
            [sg.Button("Exit",font=("poppins",10),button_color="#303f9f",pad=(0,5),size=(10,0))]
        ],
        justification="center",
        element_justification="center",
        pad=(0,60),
        background_color="#e3f2fd"
        )]
    ]

    view_window = sg.Window("SAFAARI EVENT DATA",layout,resizable=True,size=(500,400), background_color="#e3f2fd")
    while True:
        event,values = view_window.read()
        if event == sg.WINDOW_CLOSED or event == "Exit":
            break
        elif event == "Custom data":
            view_window.hide()
            custom_table()
            view_window.un_hide()
        elif event == "Hall data":
            view_window.hide()
            hall_table()
            view_window.un_hide()
        elif event == "Booking data":
            view_window.hide()
            booking_table()
            view_window.un_hide()

    view_window.close()


###################################################  main menu  #################################

layout = [

    [sg.Column([
        [sg.Text("SAFAARI HOTEL", font=("poppins", 25, "bold"), background_color="#e3f2fd", text_color="black")],
        [sg.Button("Custom", button_color="#303f9f", expand_x=True, font=("poppins",10,"bold"), pad=(0,0))],
        [sg.Button("Halls", button_color="#303f9f", expand_x=True, font=("poppins",10, "bold"), pad=(0,15)) ],
        [sg.Button("Booking", button_color="#303f9f", expand_x=True, font=("poppins",10, "bold"), pad=(0,0))],
        [sg.Button("View All Data",button_color="#303f9f",expand_x=True, font=("poppins",10, "bold"), pad=(0,15))],
        [sg.Button("Exit",button_color="#303f9f",expand_x=True, font=("poppins",10, "bold"), pad=(0,0))]

    ],
    justification="center",
    element_justification="center",
    pad=(0,60),
    background_color="#e3f2fd"
    )]

]

window1 = sg.Window("Event management", layout,resizable=True, size=(600,500), background_color="#e3f2fd", icon=("images/events.ico"))

while True:
    event, values = window1.read()

    if event == "Custom":
        window1.hide()
        Custom_registration()
        window1.un_hide()
    elif event == "Halls":
        window1.hide()
        Halls_registration()
        window1.un_hide()
    elif event == "Booking":
        window1.hide()
        Booking_event()
        window1.un_hide()
    elif event == "View All Data":
        window1.hide()
        View_data()
        window1.un_hide()
    elif event == sg.WINDOW_CLOSED or "Exit":
        break

window1.close()