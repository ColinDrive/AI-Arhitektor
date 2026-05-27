class BankAccount:
    def __init__(self, owner, balance=1000):
        self.__owner = owner
        self.__balance = balance

    @property
    def balance(self):
        return self.__balance
    
    def deposit(self, amount):
        if amount > 0:
            self.__balance += amount
            return f"Deposited: {amount}. New balance: {self.__balance}"
        else:
            return "Error: Deposit amount must be positive!"
        
    def withdraw(self, amount):
        if amount <= 0:
            return f"Error! Withdraw amount must be positive!"
        elif amount > self.__balance:
            return f"Not enough balance. Current balance: {self.__balance}"
        else:
            self.__balance -= amount
            return f"Withdrawn: {amount}. New balance: {self.__balance}"
        
    def get_info(self):
        return f"Name: {self.__owner}\tBalance: {self.balance}"
    
alex = BankAccount("Alex")

alex.deposit(800)
alex.withdraw(500)

print(alex.get_info())