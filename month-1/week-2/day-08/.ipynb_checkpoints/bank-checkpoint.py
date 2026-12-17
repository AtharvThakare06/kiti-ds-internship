class BankAccount:
    def __init__(self, owner, balance=0):
        self.owner = owner
        self.balance = balance
        self.transaction_history = []
        if balance > 0:
            self.transaction_history.append(f"Opening balance: +{balance}")

    def deposit(self, amount):
        if amount <= 0:
            print("Deposit amount must be positive.")
            return
        self.balance += amount
        self.transaction_history.append(f"Deposited: +{amount} | Balance: {self.balance}")
        print(f"Successfully deposited {amount}. New balance: {self.balance}")

    def withdraw(self, amount):
        if amount <= 0:
            print("Withdrawal amount must be positive.")
            return
        if amount > self.balance:
            print(f"Insufficient funds! Available balance: {self.balance}")
            return
        self.balance -= amount
        self.transaction_history.append(f"Withdrew: -{amount} | Balance: {self.balance}")
        print(f"Successfully withdrew {amount}. New balance: {self.balance}")

    def statement(self):
        print(f"\n--- Account Statement for {self.owner} ---")
        if not self.transaction_history:
            print("No transactions yet.")
        else:
            for item in self.transaction_history:
                print(item)
        print(f"Current Balance: {self.balance}")
        
    def __repr__(self):
        return f"BankAccount(owner='{self.owner}', balance={self.balance})"

from datetime import datetime

class SavingsAccount(BankAccount):
    intrest_rate = 0.035 
    max_widrawal = 3

    def __init__(self, owner, balance=0):
        super().__init__(owner, balance)
        self.withdrawals = 0
        self.last_withdrawal = (datetime.now().year, datetime.now().month)

    def _reset_if_new_month(self):
        current_month = (datetime.now().year, datetime.now().month)
        if current_month != self.last_withdrawal:
            self.withdrawals = 0
            self.last_withdrawal = current_month

    def withdraw(self, amount):
        self._reset_if_new_month()

        if self.withdrawals >= self.max_widrawal:
            print(
                f"Monthly withdrawal limit ({self.max_widrawal}) reached. \nPlease wait until next month.")
            return

        previous_balance = self.balance
        super().withdraw(amount)

        if self.balance < previous_balance:
            self.withdrawals += 1
            remaining = self.max_widrawal - self.withdrawals
            print(f"Withdrawals remaining this month: {remaining}")

    def add_interest(self):
        monthly_interest = round(self.balance * (self.intrest_rate / 12), 2)
        if monthly_interest <= 0:
            print("No interest to add (balance must be positive).")
            return
        self.balance += monthly_interest
        self.transaction_history.append(
            f"Interest added (3.5%): +{monthly_interest} | Balance: {self.balance}"
        )
        print(f"Interest of {monthly_interest} added. New balance: {self.balance}")

    def __repr__(self):
        return (f"SavingsAccount(owner='{self.owner}', balance={self.balance}, \nrate={self.intrest_rate * 100:.1f}%)")
