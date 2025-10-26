import pandas as pd

class CoffeeShop:
    def __init__(self):
        self.data = pd.DataFrame(columns=["Magaca Alaabta", "Qiimaha ($)", "Tirada La Iibiyay"])

    def add_sale(self, item_name, price, quantity_sold):
        new_sale = pd.DataFrame([{"Magaca Alaabta": item_name, "Qiimaha ($)": price, "Tirada La Iibiyay": quantity_sold}])
        self.data = pd.concat([self.data, new_sale], ignore_index=True)
        print(f"{item_name}  Iibka cusub ayaa lagu daray.")

    def view_sales(self):
        if self.data.empty:
            print("Ma jiraan wax iib ah oo kaydsan.")
        else:
            print("\nIibka La Diiwaangeliyay:")
            print(self.data)

    def calculate_daily_revenue(self):
        if self.data.empty:
            print("Ma jiraan iib si loo xisaabiyo dakhliga.")
        else:
            self.data["Dakhliga ($)"] = self.data["Qiimaha ($)"] * self.data["Tirada La Iibiyay"]
            daily_revenue = self.data["Dakhliga ($)"].sum()
            print(f"\nDakhliga Maalinlaha ah: ${daily_revenue:.2f}")#Waxay si gaar ah ugu fiican tahay soo bandhigidda qiimaha lacageed, tirada celceliska, ama natiijooyin kale oo u baahan saxnaan sare.



    def clear_sales(self):
        self.data = pd.DataFrame(columns=["Magaca Alaabta", "Qiimaha ($)", "Tirada La Iibiyay"])
        print("Dhammaan xogta iibka waa la tirtiray.")

    def export_to_excel(self):
        if self.data.empty:
            print("Ma jiraan xog si loo geeyo excel.")
        else:
            export_filename = "CoffeeShop.xlsx"
            self.data.to_excel(export_filename, index=False)
            print(f"Xogta si guul ah ayaa loogu diray '{export_filename}'.")

def main():
    shop = CoffeeShop()
    while True:
        print("\nCoffee Shop Management")
        print("1. Ku dar Iib Cusub")
        print("2. Daawo Xogta Iibka")
        print("3. Xisaabi Dakhliga Maalinlaha ah")
        print("4. Tirtir Dhammaan Iibka")
        print("5. Dhoofinta Xogta Excel")
        print("6. Ka bax Nidaamka")
        choice = input("Fadlan dooro: ")

        if choice == '1':
            item_name = input("Magaca alaabta geli: ")
            try:
                price = float(input("Qiimaha alaabta geli ($): "))
                quantity_sold = int(input("Tirada la iibiyay geli: "))
            except ValueError:
                print("Fadlan geli qiime sax ah!")
                continue
            shop.add_sale(item_name, price, quantity_sold)

        elif choice == '2':
            shop.view_sales()

        elif choice == '3':
            shop.calculate_daily_revenue()

        elif choice == '4':
            confirmation = input("Ma hubtaa inaad tirtireyso xogta oo dhan? (Haa/Maya): ").strip().lower()
            if confirmation == "haa":
                shop.clear_sales()
            elif confirmation == "maya":
                print('mahadsanid!')
            else:
                print('wallalo waa qalad jawaabtaadu!')

        elif choice == '5':
            shop.export_to_excel()

        elif choice == '6':
            print("Nabad gelyo! Mahadsanid isticmaalka nidaamka Coffee Shop.")
            break

        else:
            print("Doorasho khaldan, fadlan isku day mar kale.")

if __name__ == "__main__":
    main()
