class BankAccount:
    def __init__(self, balance):
        self.__balance = balance

    def deposit(self, amount):
        # if amount > 0:
        self.__balance += amount
        print(f"Deposited: ${amount}")
        # else:
        # print("Deposit amount must be positive.")

    def withdraw(self, amount):
        # if 0 < amount <= self.__balance:
        self.__balance -= amount
        print(f"Withdrawn: ${amount}")
        # else:
            # print("Invalid withdrawal amount.")

    def get_balance(self):
        return self.__balance

account = BankAccount(500)
account.deposit(200)
account.withdraw(100)
print(f"Current Balance: ${account.get_balance()}")


