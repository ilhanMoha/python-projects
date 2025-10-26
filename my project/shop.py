import pandas as pd

# Akhri faylka Excel
file = pd.read_excel('tijaabo.xlsx')

# Add a product
def add_product():
    name = input("Enter product name: ")
    price = float(input("Enter product price: "))
    quantity = int(input("Enter product quantity: "))

    global file
    # Ku dar xog cusub faylka DataFrame
    new_product = {'name': name, 'Price': price, 'Quantity': quantity}
    file = pd.concat([file, pd.DataFrame([new_product])], ignore_index=True)
    # Dib ugu qor faylka Excel
    file.to_excel('tijaabo.xlsx',index=False)
    print("Product added successfully.")
def remove_product():
    name = input("Enter product name to remove: ")

    global file
    if name in file['name'].values:
        file = file[file['name'] != name]  # Ka saar safka ku jira magacaas
        file.to_excel('tijaabo.xlsx', index=False)
        print(f"Product '{name}' removed successfully.")
    else:
        print("Product not found.")

# Update stock
def update_stock():
    name = input("Enter product name to update: ")

    global file
    if name in file['name'].values:
        new_quantity = int(input("Enter new stock quantity: "))
        file.loc[file['name'] == name, 'Quantity'] += new_quantity

        # Dib ugu qor faylka Excel
        file.to_excel('tijaabo.xlsx', index=False)
        print("Stock updated successfully.")
    else:
        print("Product not found.")

def sell_product():
    name = input("Enter product name to sell: ")

    global file
    if name in file['name'].values:
        sell_quantity = int(input("Enter quantity to sell: "))
        current_quantity = file.loc[file['name'] == name, 'Quantity'].values[0]

        if sell_quantity > current_quantity:
            print("Not enough stock to complete the sale.")
        else:
            file.loc[file['name'] == name, 'Quantity'] -= sell_quantity
            file.to_excel('tijaabo.xlsx', index=False)
            print(f"Sold {sell_quantity} of {name} successfully.")
    else:
        print("Product not found.")

# Display products
def display_products():
    global file
    print(file)

# Menu
while True:
    print("\nMenu:")
    print("1. Add Product")
    print("2. remove Product")
    print("3. Update Stock")
    print("4. sell Products")
    print("5. Display Products")
    print("6. Exit")

    choice = input("Enter your choice: ")
    if choice == '1':
        add_product()
    elif choice == '2':
        remove_product()
    elif choice == '3':
        update_stock()
    elif choice == '4':
        sell_product()
    elif choice == '5':
        display_products()
    elif choice == '6':
        break
    else:
        print("Invalid choice. Please try again.")