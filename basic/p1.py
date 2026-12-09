class BankAccount:
  def __init__(self,account_holder,balance,deposit,withdraw):
    self.account_holder = account_holder
    self.balance = balance
    self.deposit = deposit
    self.withdraw = withdraw


account1 = BankAccount("Ramesh",5000,2000,1500)



print("Amount Holder:", account1.account_holder)
print("Ammount Deposited:", account1.deposit)
print("Amount Withdrawn:", account1.withdraw)
print("Available Balance:", account1.balance)