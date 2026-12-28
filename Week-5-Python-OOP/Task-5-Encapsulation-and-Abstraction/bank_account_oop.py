from abc import ABC, abstractmethod

class BankAccount(ABC):
    def __init__(self, holder, opening_balance):
        self.holder = holder
        self.__balance = opening_balance  # Private attribute

    def get_balance(self):
        return self.__balance

    def deposit(self, amount):
        if amount > 0:
            self.__balance += amount
            print(f"INR {amount:.2f} deposited.")
        else:
            print("Deposit must be greater than zero.")

    def withdraw(self, amount):
        if amount <= 0:
            print("Withdrawal must be greater than zero.")
        elif amount > self.__balance:
            print("Insufficient balance.")
        else:
            self.__balance -= amount
            print(f"INR {amount:.2f} withdrawn.")

    @abstractmethod
    def account_type(self):
        pass

    def display_summary(self):
        print(f"Holder: {self.holder}")
        print(f"Account: {self.account_type()}")
        print(f"Balance: INR {self.get_balance():.2f}")

class SavingsAccount(BankAccount):
    def account_type(self):
        return "Savings Account"

account = SavingsAccount("Prasann", 5000)
account.display_summary()
account.deposit(1500)
account.withdraw(2000)
account.withdraw(10000)
account.display_summary()
