import random

class BankAccount:
    def __init__(self, account_number=1567790):
        if account_number is 1567790:
            self.account_number = str(random.randint(100000, 999999))  # Generate random account number if not provided
        else:
            self.account_number = account_number
        self.balance = 0.0

    def deposit(self, amount):
        if amount <= 0:
            raise ValueError("Deposit amount must be positive.")
        self.balance += amount
        print(f"Deposited ${amount:.2f} to account {self.account_number}. New balance: ${self.balance:.2f}")

    def withdraw(self, amount):
        if amount <= 0:
            raise ValueError("Withdrawal amount must be positive.")
        if amount > self.balance:
            raise ValueError("Insufficient funds for withdrawal.")
        self.balance -= amount
        print(f"Withdrew ${amount:.2f} from account {self.account_number}. New balance: ${self.balance:.2f}")

    def check_balance(self):
        return self.balance

    def transfer(self, other_account, amount):
        if not isinstance(other_account, BankAccount):
            raise ValueError("The recipient must be a BankAccount instance.")
        if amount <= 0:
            raise ValueError("Transfer amount must be positive.")
        if amount > self.balance:
            raise ValueError("Insufficient funds for transfer.")
        self.balance -= amount
        other_account.balance += amount
        print(f"Transferred ${amount:.2f} from account {self.account_number} to account {other_account.account_number}.")
        print(f"Account {self.account_number} balance: ${self.balance:.2f}")
        print(f"Account {other_account.account_number} balance: ${other_account.balance:.2f}")

# Demonstration
if __name__ == "__main__":
    # Create two bank accounts
    acc1 = BankAccount("12345")
    acc2 = BankAccount("67890")
    
    # Deposit money into acc1
    acc1.deposit(1000.00)
    
    # Withdraw money from acc1
    acc1.withdraw(200.00)
    
    # Check balance of acc1
    print(f"Balance of account {acc1.account_number}: ${acc1.check_balance():.2f}")
    
    # Transfer money from acc1 to acc2
    acc1.transfer(acc2, 300.00)
    
    # Check balances after transfer
    print(f"Final balance of account {acc1.account_number}: ${acc1.check_balance():.2f}")
    print(f"Final balance of account {acc2.account_number}: ${acc2.check_balance():.2f}")
    
    # Example of error handling
    try:
        acc1.withdraw(1000.00)  # Attempt to withdraw more than balance
    except ValueError as e:
        print(f"Error: {e}")
    
    try:
        acc1.deposit(-50.00)  # Attempt negative deposit
    except ValueError as e:
        print(f"Error: {e}")