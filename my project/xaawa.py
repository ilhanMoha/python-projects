import pandas as pd
from datetime import datetime

customers = []

def add_new_customers():
    try:
        name = input("Customer name: ").strip()
        number = input("Enter your number: ").strip()
        if not number.isdigit():
            raise ValueError("Lambarka taleefanka waa inuu noqdaa tiro kaliya.")

        age = input("Enter your age: ").strip()
        if not age.isdigit():
            raise ValueError("Da'da waa inay noqotaa tiro sax ah.")

        sex = input("Enter your sex (Female/Male): ").strip().capitalize()
        if sex not in ["Female", "Male"]:
            raise ValueError("Fadlan dooro jinsiga saxda ah (Female/Male).")

        room_type = input("Nooca Qolka (Single/Couple/Family): ").strip().capitalize()
        if room_type not in ["Single", "Couple", "Family"]:
            raise ValueError("Fadlan dooro 'Single', 'Couple', ama 'Family'.")

        check_in_date = input("Enter check-in date (YYYY-MM-DD): ").strip()
        datetime.strptime(check_in_date, "%Y-%m-%d")  # Hubi qaabka taariikhda

        check_out_date = input("Enter check-out date (YYYY-MM-DD): ").strip()
        datetime.strptime(check_out_date, "%Y-%m-%d")  # Hubi qaabka taariikhda

        room_num = input("Lambarka Qolka: ").strip()
        if not room_num.isdigit():
            raise ValueError("Lambarka qolka waa inuu noqdaa tiro sax ah.")

        if any(customer['Room Number'] == room_num for customer in customers):
            raise ValueError("Qolkan waa la isticmaalay. Fadlan dooro mid kale.")

        customers.append({
            "Name": name,
            "Number": number,
            "Age": int(age),
            "Sex": sex,
            "Room Type": room_type,
            "Check in Date": check_in_date,
            "Check out Date": check_out_date,
            "Room Number": room_num,
        })
        print("The new customer has been registered successfully.")
    except ValueError as e:
        print(f"Error: {e}")

def view_all_customers():
    if not customers:
        print("There are no customers.")
    else:
        for index, customer in enumerate(customers, start=1):
            print(f"{index}. Name: {customer['Name']}, Room Type: {customer['Room Type']}, "
                  f"Room Number: {customer['Room Number']}, Check-in Date: {customer['Check in Date']}, "
                  f"Check-out Date: {customer['Check out Date']}")

def main():
    while True:
        print("\n--- Customer Service ---")
        print("1. Add new customer")
        print("2. View all customers")
        print("3. Exit")
        choice = input("Choose an option (1-3): ").strip()
        if choice == "1":
            add_new_customers()
        elif choice == "2":
            view_all_customers()
        elif choice == "3":
            print("Exiting program. Goodbye!")
            break
        else:
            print("Please choose a valid option.")

if __name__ == "_main_":
    main()