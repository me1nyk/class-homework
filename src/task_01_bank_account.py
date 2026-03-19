class BankAccount:

    def __init__(self, owner, balance=0):
        self.owner = owner
        self.balance = float(balance)
        self.transactions = []

    def deposit(self, amount):
        if amount <= 0:
            raise ValueError("Amount must be positive")

        self.balance += amount
        self.transactions.append(amount)

    def withdraw(self, amount):
        if amount <= 0:
            raise ValueError("Amount must be positive")
        if amount > self.balance:
            raise ValueError("Insufficient funds")

        self.balance -= amount
        self.transactions.append(-amount)

    def get_transaction_count(self):
        return len(self.transactions)

    def get_balance(self):
        return self.balance

    def __str__(self):
        return f"Account[owner={self.owner}, balance={int(self.balance)}]"