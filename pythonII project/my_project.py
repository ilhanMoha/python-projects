import FreeSimpleGUI as sg

sg.theme("LightGreen")



def Custom_registration():
    entries = []  # List to store all user data
    layout1 = [
        [sg.VPush()],
        [sg.Push(), sg.Column([
            [sg.Text("Name:", text_color="blue"), sg.InputText(key="-NAME-")],
            [sg.Text("Phone:"), sg.Input(key="-PHONE-")],
            [sg.Text("Event:"), sg.InputText(key="-EVENT-")],
            [sg.Button("Save", button_color=("white", "green")), sg.Button("Clear"), sg.Button("Delete"), sg.Button("Edit")],
            [sg.Text("Registered Users:"), sg.Listbox(values=[], key="-VIEW-", size=(30, 5))],
            [sg.Text("", key="-COUNT-")]
        ],
        element_justification="center"),
        sg.Push()],
        [sg.VPush()]
    ]

    window2 = sg.Window("custom", layout1, resizable=True, size=(500,400))
    while True:
        event, values = window2.read()
        if event == sg.WINDOW_CLOSED:
            break

        elif event == "Save":
            name = values["-NAME-"]
            phone = values["-PHONE-"]
            event_name = values["-EVENT-"]

            if not name or not phone or not event_name:
                sg.popup("Fadlan buuxi dhamaan meelaha.")
            elif name.isdigit() or len(name) < 3:
                sg.popup("Magaca sax ma aha.")
            elif not phone.isdigit() or not (phone.startswith("061") and len(phone) == 10 or phone.startswith("61") and len(phone) == 9):
                sg.popup("Lambarka telefoonka sax ma aha.")
            elif event_name.isdigit() or len(event_name) < 3:
                sg.popup("Magaca dhacdada sax ma aha.")
            else:
                # Save the data
                entries.append({"name": name, "phone": phone, "event": event_name})
                window2["-VIEW-"].update([f"{d['name']} - {d['phone']} - {d['event']}" for d in entries])
                window2["-COUNT-"].update(f"Waxaa diiwaan gashay: {len(entries)}")
                window2["-NAME-"].update("")
                window2["-PHONE-"].update("")
                window2["-EVENT-"].update("")

        elif event == "Clear":
            window2["-NAME-"].update("")
            window2["-PHONE-"].update("")
            window2["-EVENT-"].update("")

        elif event == "Delete":
            selected = values["-VIEW-"]
            if selected:
                selected_text = selected[0]
                # Find and remove the matching entry
                entries = [entry for entry in entries if f"{entry['name']} - {entry['phone']} - {entry['event']}" != selected_text]
                window2["-VIEW-"].update([f"{d['name']} - {d['phone']} - {d['event']}" for d in entries])
                window2["-COUNT-"].update(f"Waxaa diiwaan gashay: {len(entries)}")

        elif event == "Edit":
            selected = values["-VIEW-"]
            if selected:
                selected_text = selected[0]
                # Find the matching entry
                for entry in entries:
                    if f"{entry['name']} - {entry['phone']} - {entry['event']}" == selected_text:
                        window2["-NAME-"].update(entry['name'])
                        window2["-PHONE-"].update(entry['phone'])
                        window2["-EVENT-"].update(entry['event'])
                        # Remove the old entry
                        entries.remove(entry)
                        window2["-VIEW-"].update([f"{d['name']} - {d['phone']} - {d['event']}" for d in entries])
                        window2["-COUNT-"].update(f"Waxaa diiwaan gashay: {len(entries)}")
                        break

def Halls_registration():
    halls = []  # List to store hall data
    layout2 = [
        [sg.VPush()],
        [sg.Push(), sg.Column([
            [sg.Text("Hall Name:"), sg.InputText(key="-HALLNAME-")],
            [sg.Text("Capacity:"), sg.InputText(key="-TAKE-")],
            [sg.Text("Price:"), sg.InputText(key="-PRICE-")],
            [sg.Button("Submit", button_color=("white", "green"))],
            [sg.Text("Registered Halls:"), sg.Listbox(values=[], key="-SEL-", size=(30,10))],
            [sg.Text("", key="-HALL_STATUS-")]
        ], element_justification="center"),
        sg.Push()],
        [sg.VPush()]
    ]

    window3 = sg.Window("Halls", layout2, resizable=True, size=(500,400))
    while True:
        event, values = window3.read()
        if event == sg.WINDOW_CLOSED:
            break
        if event == "Submit":
            hall_name = values["-HALLNAME-"]
            capacity = values["-TAKE-"]
            price = values["-PRICE-"]

            if not hall_name or not capacity or not price:
                sg.popup("Fadlan buuxi dhamaan meelaha.")
            elif not hall_name.isalnum() or len(hall_name) < 6:
                sg.popup("Magaca hallka sax ma aha.")
            elif not capacity.isdigit():
                sg.popup("Lambarka capacity-ga sax ma aha.")
            elif not price.isdigit():
                sg.popup("Qiimaha sax ma aha.")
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
                    # Save the hall data
                    halls.append({"name": hall_name, "capacity": capacity, "price": price})
                    window3["-SEL-"].update([f"{h['name']} - Capacity: {h['capacity']} - Price: ${h['price']}" for h in halls])
                    window3["-HALL_STATUS-"].update(f"Waxaa diiwaan gashay: {len(halls)} halls")
                    window3["-HALLNAME-"].update("")
                    window3["-TAKE-"].update("")
                    window3["-PRICE-"].update("")

def Booking_event():
    layout3 = [
        [sg.VPush()],
        [sg.Push(), sg.Column([
            [sg.Text("Date:"), sg.Input(key="-DATE-"), sg.CalendarButton("Pick Date", target="-DATE-", format="%Y-%m-%d")],
            [sg.Text("Time:"), sg.Input(key="-TIME-")],
            [sg.Button("Book", button_color=("white", "green"))],
            [sg.Text("", key="-BOOKING_STATUS-")]
        ], element_justification="center"),
        sg.Push()],
        [sg.VPush()]
    ]

    window4 = sg.Window("Booking", layout3, resizable=True, size=(500,400))
    while True:
        event, values = window4.read()
        if event == sg.WINDOW_CLOSED:
            break
        if event == "Book":
            date = values["-DATE-"]
            time = values["-TIME-"]

            if not date or not time:
                sg.popup("Fadlan buuxi dhamaan meelaha.")
            else:
                # Here you would typically save the booking
                window4["-BOOKING_STATUS-"].update("Booking successful!")
                window4["-DATE-"].update("")
                window4["-TIME-"].update("")

layout = [
    [sg.Button("Custom"), sg.Button("Halls"), sg.Button("Booking")]

]

window1 = sg.Window("Event management", layout,resizable=True, size=(500,400))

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
    elif event == sg.WINDOW_CLOSED:
        break

window1.close()