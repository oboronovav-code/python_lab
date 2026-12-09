class Wallet:
    def __init__(self, owner, balance=0):
        self.owner = owner
        self.balance = balance

    def deposit(self, amount):
        if amount > 0:
            self.balance += amount
            print(f"+ {amount}")
        else:
            print("На рахунок можна покласти лише додадню суму грошей.")

    def withdraw(self, amount):
        if 0 < amount <= self.balance:
            self.balance -= amount
            print(f"- {amount}")
        else:
            print("З рахунку можна зняти лише додадню суму грошей або ту, яка не перевищує баланс.")

    def info(self):
        print(f"{self.owner}: баланс {self.balance}")

acc1 = Wallet("Ivan", 1000)
acc2 = Wallet("Olha", 700)

acc1.deposit(500)     
acc1.withdraw(300)    
acc1.withdraw(2000)   
acc1.deposit(-100)    


acc2.withdraw(200)   
acc2.deposit(100)     
acc2.withdraw(0)       

acc1.info()
acc2.info()
