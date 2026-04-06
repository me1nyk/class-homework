# Concepts: class definition, __init__, instance attributes, instance methods, __str__


class BankAccount:
    """
    A simple bank account.

    Instance Attributes:
        owner (str): The account holder's name.
        balance (float): The current balance. Defaults to 0.
        transactions (list): All transaction amounts recorded so far.
            Deposits are stored as positive numbers.
            Withdrawals are stored as negative numbers.

    Methods to implement:
        __init__(self, owner, balance=0)
            Store owner and balance. Initialize transactions as an empty list.

        deposit(self, amount)
            Add amount to balance and append it to transactions.
            Raise ValueError("Amount must be positive") if amount <= 0.

        withdraw(self, amount)
            Subtract amount from balance and append -amount to transactions.
            Raise ValueError("Amount must be positive") if amount <= 0.
            Raise ValueError("Insufficient funds") if amount > current balance.

        get_transaction_count(self)
            Return the total number of transactions recorded.

        get_balance(self)
            Return the current balance.

        __str__(self)
            Return a string in this exact format (use actual values):
            "Account[owner=Olena, balance=1000]"
    """

    def __init__(self, owner, balance=0):
        # YOUR CODE HERE
        self.owner = owner
        self.balance = balance
        self.transactions = []

    def deposit(self, amount):
        # YOUR CODE HERE
        if amount <= 0:
            raise ValueError("Amount must be positive")

        self.balance = self.balance + amount
        self.transactions.append(amount)

    def withdraw(self, amount):
        # YOUR CODE HERE
        if amount <= 0:
            raise ValueError("Amount must be positive")
        if amount > self.balance:
            raise ValueError("Insufficient funds")
        self.balance = self.balance - amount
        self.transactions.append(-amount)


    def get_transaction_count(self):
        # YOUR CODE HERE
        return len(self.transactions)

    def get_balance(self):
        # YOUR CODE HERE
        return self.balance

    def __str__(self):
        # YOUR CODE HERE
        return  f"Account[owner={self.owner}, balance={self.balance}]"
