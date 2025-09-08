class Account:
    def __init__(self, account_no, balance=0):
        self.account_no = account_no
        self.balance = balance
    
    def deposit(self,amount):
        self.balance += amount
        return f"Deposited {amount}, Balance: {self.balance}"
    
    def withdraw(self, amount):
        if amount > self.balance:
            return "Insufficient Balance"
        self.balance -= amount
        return f"withdraw {amount}, balance: {self.balance}"
    
    def check_balance(self):
        return f"Balance: {self.balance}"
    
acc = Account("ACC1818", 10000)
print(acc.deposit(500))
print(acc.withdraw(300))
print(acc.check_balance())
        