class Laptop:
    def __init__(self, brand, model, price):
        self.brand = brand
        self.model = model
        self.price = price

    def show_info(self):
        print(f"Laptop Brand: {self.brand}")
        print(f"Model: {self.model}")
        print(f"Price: ${self.price}")


my_Laptop = Laptop(brand= "hp", model= "pavilion 15", price= "$270")
my_Laptop.show_info()