class BankAccount:
    def __init__(self, acc_no, holder):
        self.acc_no = acc_no
        self.holder = holder
        self.__balance = 0.0  # Private attribute via name mangling

    # Getter method: safely reads private data
    def get_balance(self):
        return self.__balance

    # Setter method: validates before modifying private data
    def set_balance(self, amount):
        if amount < 0:
            raise ValueError("Balance cannot be negative!")
        self.__balance = amount

acc = BankAccount("SB101", "Rohan")
acc.set_balance(15000)
print("Current Balance:", acc.get_balance())
# print(acc.__balance)  --> Raises AttributeError!