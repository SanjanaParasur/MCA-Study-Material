class Bank:
    def __init__(self, balance):
        self.balance = balance

    def withdraw(self, amount):
        try:
            if amount <= 0 or amount > self.balance:
                raise ValueError("Invalid amount or insufficient balance")

            self.balance -= amount
            print("Remaining Balance:", self.balance)

        except ValueError as e:
            print(e)


b = Bank(5000)
b.withdraw(6000)