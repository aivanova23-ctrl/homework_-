class BankAccount():
    def __init__(self, balance):
        self._balance = balance
    def deposit(self,amount):
        if amount>0:
            self._balance+=amount
    def withdraw(self,amount):
        if self._balance>=amount:
            self._balance-=amount

    def __str__(self):
        return f"balance {self._balance} rub."
bankAccount=BankAccount(0)
bankAccount.deposit(10000000)
print(bankAccount)
