class bank:
    def __init__(self, owner, balance=0):
        self.owner = owner
        self.balance = balance

    def diposit(self, amount):
        self.balance += amount
        return f"diposited {amount}, balance: {self.balance}"
    
    def withdraw(self, amount):
        if amount > self.balance:
            return "Insufficient Balance"
        self.balance -= amount
        return f"withdrawn {amount}, balance: {self.balance}"
    
acc = bank("Alice", 1000)
print(acc.diposit(500))
print(acc.withdraw(200))
print(acc.withdraw(2000))
        