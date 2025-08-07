import uuid
import json
from datetime import datetime
from typing import List, Dict


class Customer:
    """Represents a bank customer."""

    def __init__(self, name: str):
        self.name = name
        self.customer_id = str(uuid.uuid4())


class BankAccount:
    """Represents a bank account."""

    def __init__(self, customer: Customer):
        self.customer = customer
        self.account_id = str(uuid.uuid4())
        self.balance = 0.0
        self.transactions: List[Dict] = []

    def deposit(self, amount: float) -> None:
        if amount <= 0:
            raise ValueError("Deposit amount must be positive.")
        self.balance += amount
        self._log_transaction("DEPOSIT", amount)

    def withdraw(self, amount: float) -> None:
        if amount <= 0:
            raise ValueError("Withdrawal amount must be positive.")
        if amount > self.balance:
            raise ValueError("Insufficient balance.")
        self.balance -= amount
        self._log_transaction("WITHDRAW", amount)

    def check_balance(self) -> float:
        return self.balance

    def _log_transaction(self, txn_type: str, amount: float) -> None:
        self.transactions.append(
            {
                "type": txn_type,
                "amount": amount,
                "timestamp": datetime.now().isoformat(),
            }
        )

    def get_transaction_history(self) -> List[Dict]:
        return self.transactions

    def to_dict(self) -> Dict:
        return {
            "customer_name": self.customer.name,
            "customer_id": self.customer.customer_id,
            "account_id": self.account_id,
            "balance": self.balance,
            "transactions": self.transactions,
        }


def save_accounts_to_file(accounts: List[BankAccount], filename: str) -> None:
    data = [acc.to_dict() for acc in accounts]
    with open(filename, "w") as f:
        json.dump(data, f, indent=4)


def main():
    accounts = []

    while True:
        print(
            "\n1. Create Account\n2. Deposit\n3. Withdraw\n4. Check Balance\n5. View Transactions\n6. Save & Exit"
        )
        choice = input("Enter your choice: ")

        if choice == "1":
            name = input("Enter customer name: ")
            customer = Customer(name)
            account = BankAccount(customer)
            accounts.append(account)
            print(f"Account created successfully! Account ID: {account.account_id}")

        elif choice in ["2", "3", "4", "5"]:
            acc_id = input("Enter your account ID: ")
            account = next((a for a in accounts if a.account_id == acc_id), None)

            if not account:
                print("Account not found.")
                continue

            if choice == "2":
                try:
                    amount = float(input("Enter amount to deposit: "))
                    account.deposit(amount)
                    print(
                        f"Deposited ₹{amount:.2f}. New balance: ₹{account.check_balance():.2f}"
                    )
                except ValueError as e:
                    print(f"Error: {e}")

            elif choice == "3":
                try:
                    amount = float(input("Enter amount to withdraw: "))
                    account.withdraw(amount)
                    print(
                        f"Withdrew ₹{amount:.2f}. New balance: ₹{account.check_balance():.2f}"
                    )
                except ValueError as e:
                    print(f"Error: {e}")

            elif choice == "4":
                print(f"Current balance: ₹{account.check_balance():.2f}")

            elif choice == "5":
                for txn in account.get_transaction_history():
                    print(txn)

        elif choice == "6":
            save_accounts_to_file(accounts, "accounts_data.json")
            print("Accounts saved. Goodbye!")
            break

        else:
            print("Invalid choice. Try again.")


if __name__ == "__main__":
    main()
