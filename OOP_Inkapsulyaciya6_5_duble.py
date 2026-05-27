class SecureWallet:
    def __init__(self, owner, initial_balance=0):
        self.__owner = owner
        self.__balance = initial_balance

    @property
    def owner(self):
        return self.__owner
    
    @property
    def balance(self):
        return self.__balance
    
    def deposit(self, amount):
        if amount > 0:
            self.__balance += amount
            return f"Name: {self.owner}\tDeposited: {amount} Balance: {self.balance}"
        
    def withdraw(self, amount):
        if amount <= 0:
            return f"Error! Withdraw amount must be positive!"
        elif amount > self.balance:
            return f"Not enough balance. Current balance: {self.balance}"
        else:
            self.__balance -= amount
            return f"Name: {self.owner}\tWithdrawn: {amount} Balance: {self.balance}"
        
    def transfer(self, amount, target_wallet):
        if amount <= 0:
            return "Error: Transfer amount must be positive!"
        if amount > self.balance:
            return f"Error: Not enough funds. Current balance: {self.balance}"
        
        self.withdraw(amount)
        target_wallet.deposit(amount)
        return f"Successfully transferred {amount} to {target_wallet.owner}"
    
    def get_info(self):
        return f"Name: {self.owner}\tBalance: {self.balance}"
    

wallet1 = SecureWallet("Alex")
wallet2 = SecureWallet("Bob", 5000)
wallet3 = SecureWallet("Petya", 8000)
wallet4 = SecureWallet("Danya", 10000)

print(wallet1.deposit(6000))
print(wallet2.deposit(2000))
print(wallet3.withdraw(7000))
print(wallet4.withdraw(1000))

print(wallet1.transfer(6000, wallet2))
print(wallet3.transfer(1000, wallet1))

print(wallet1.get_info())
print(wallet2.get_info())
print(wallet3.get_info())
print(wallet4.get_info())
