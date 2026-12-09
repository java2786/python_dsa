class BankAccount:
    def __init__(self,account_holder,balance):
        self.account_holder = account_holder
        self.balance = balance

    def deposit(self,amount):
        self.balance += amount

    def withdraw(self, amount):
        if amount<=self.balance:
            self.balance-=amount
            return amount
        else:
            print("low balance")
            return 0

    def display_balance(self):
        print("available balance",self.balance)

acc = BankAccount("keshu",1000)
acc.deposit(50)
acc.display_balance()

acc.withdraw(300)
acc.display_balance()

acc.withdraw(800)
acc.display_balance()

