# Name: YOUR NAME | Roll No: YOUR ROLL NO | Unit: 3 | Question: 3.1
"""Multi-account banking system demonstrating encapsulation and class methods."""

class BankAccount:
    total_accounts = 0
    interest_rate = 0.04

    def __init__(self, account_number, opening_balance=0.0):
        if not self.validate_account_number(account_number):
            raise ValueError("Account number must contain 6-16 digits.")
        if opening_balance < 0: raise ValueError("Opening balance cannot be negative.")
        self._account_number = account_number
        self.__balance = float(opening_balance)
        self.history = []
        BankAccount.total_accounts += 1
        self.history.append(f"Account opened with ₹{opening_balance:.2f}")

    @staticmethod
    def validate_account_number(number):
        return number.isdigit() and 6 <= len(number) <= 16

    @classmethod
    def update_interest_rate(cls, rate):
        if rate < 0: raise ValueError("Interest rate cannot be negative.")
        cls.interest_rate = rate

    def deposit(self, amount):
        if amount <= 0: raise ValueError("Deposit must be positive.")
        self.__balance += amount
        self.history.append(f"Deposited ₹{amount:.2f}")
        return self.__balance

    def withdraw(self, amount):
        if amount <= 0: raise ValueError("Withdrawal must be positive.")
        if amount > self.__balance: raise ValueError("Overdraft protection: insufficient funds.")
        self.__balance -= amount
        self.history.append(f"Withdrew ₹{amount:.2f}")
        return self.__balance

    def transfer(self, target, amount):
        if target is self: raise ValueError("Cannot transfer to the same account.")
        self.withdraw(amount)
        target.deposit(amount)
        self.history.append(f"Transferred ₹{amount:.2f} to {target._account_number}")
        target.history.append(f"Received ₹{amount:.2f} from {self._account_number}")

    def balance(self):
        return self.__balance

def main():
    accounts = {}
    while True:
        print("\n1 Create 2 Deposit 3 Withdraw 4 Transfer 5 Balance 6 History")
        print("7 Update interest 8 Account count 0 Exit")
        choice = input("Choice: ").strip()
        try:
            if choice == "0": break
            elif choice == "1":
                number = input("New 6-16 digit account number: ")
                accounts[number] = BankAccount(number, float(input("Opening balance: ")))
                print("Account created.")
            elif choice in {"2", "3", "5", "6"}:
                number = input("Account number: ")
                account = accounts[number]
                if choice == "2": account.deposit(float(input("Amount: ")))
                elif choice == "3": account.withdraw(float(input("Amount: ")))
                elif choice == "5": print("Balance: ₹", account.balance())
                else: print(*account.history, sep="\n")
            elif choice == "4":
                source, target = input("Source account: "), input("Target account: ")
                accounts[source].transfer(accounts[target], float(input("Amount: ")))
                print("Transfer completed.")
            elif choice == "7":
                BankAccount.update_interest_rate(float(input("New annual rate (e.g. 0.05): ")))
                print("Interest rate:", BankAccount.interest_rate)
            elif choice == "8": print("Total accounts:", BankAccount.total_accounts)
            else: print("Invalid choice.")
        except (ValueError, KeyError) as exc: print("Error:", exc)

if __name__ == "__main__":
    main()
