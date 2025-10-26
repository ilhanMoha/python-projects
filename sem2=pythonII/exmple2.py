
class BankAccount:

    def __init__(self, balance):
        self.__balance = balance

    def deposit(self, amount):
        self.__balance += amount

    def get_balance(self):
        return self.__balance

account = BankAccount(600)
account.deposit(400)
account.deposit(1000)
print(account.get_balance())

account2=BankAccount(600)
account2.deposit(400)
print(account2.get_balance())