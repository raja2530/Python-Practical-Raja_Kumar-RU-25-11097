# Name: Raja Kumar Bhagat
# Erp ID: 11097
# Unit: 3
# Question Number: 3.1 - Multi-Account Banking Application
from datetime import datetime


class BankAccount:
    total_accounts = 0            # class variable
    interest_rate = 4.0           # class variable (% per annum)

    def __init__(self, account_number, holder, opening_balance=0.0):
        if not BankAccount.is_valid_account_number(account_number):
            raise ValueError("Account number must be exactly 6 digits.")
        if opening_balance < 0:
            raise ValueError("Opening balance cannot be negative.")
        self._account_number = account_number      # protected
        self.holder = holder
        self.__balance = float(opening_balance)    # private
        self.transactions = []
        BankAccount.total_accounts += 1
        self._record("OPEN", opening_balance)

    # ----- helpers -----
    def _record(self, kind, amount):
        stamp = datetime.now().strftime("%Y-%m-%d %H:%M:%S")
        self.transactions.append(f"{stamp} | {kind:<12} | {amount:>10.2f} | Bal: {self.__balance:>10.2f}")

    @property
    def account_number(self):
        return self._account_number

    @property
    def balance(self):
        return self.__balance

    # ----- operations -----
    def deposit(self, amount):
        if amount <= 0:
            raise ValueError("Deposit amount must be positive.")
        self.__balance += amount
        self._record("DEPOSIT", amount)

    def withdraw(self, amount):
        if amount <= 0:
            raise ValueError("Withdrawal amount must be positive.")
        if amount > self.__balance:                       # overdraft protection
            raise ValueError(f"Overdraft protection: insufficient funds (balance {self.__balance:.2f}).")
        self.__balance -= amount
        self._record("WITHDRAW", amount)

    def transfer(self, other, amount):
        if other is self:
            raise ValueError("Cannot transfer to the same account.")
        if amount <= 0:
            raise ValueError("Transfer amount must be positive.")
        if amount > self.__balance:
            raise ValueError("Overdraft protection: insufficient funds for transfer.")
        self.__balance -= amount
        other.__balance += amount
        self._record(f"TRF TO {other._account_number}", amount)
        other._record(f"TRF FROM {self._account_number}", amount)

    def add_interest(self):
        interest = self.__balance * BankAccount.interest_rate / 100
        self.__balance += interest
        self._record("INTEREST", interest)
        return interest

    @classmethod
    def update_interest_rate(cls, new_rate):
        if new_rate < 0:
            raise ValueError("Interest rate cannot be negative.")
        cls.interest_rate = new_rate

    @staticmethod
    def is_valid_account_number(number):
        return isinstance(number, str) and number.isdigit() and len(number) == 6

    def __str__(self):
        return f"[{self._account_number}] {self.holder:<15} Balance: {self.__balance:>12.2f}"


accounts = {}


def get_account(prompt):
    number = input(prompt).strip()
    if number not in accounts:
        raise ValueError("Account not found.")
    return accounts[number]


def read_amount(prompt):
    return float(input(prompt))


def main():
    while True:
        print("\n===== BANK MENU =====")
        print("1.Create 2.Deposit 3.Withdraw 4.Transfer 5.Statement 6.Add interest")
        print("7.Update interest rate 8.List accounts 0.Exit")
        ch = input("Choice: ").strip()
        try:
            if ch == "1":
                num = input("New 6-digit account number: ").strip()
                if num in accounts:
                    raise ValueError("Account number already exists.")
                accounts[num] = BankAccount(num, input("Holder name: ").strip(),
                                            read_amount("Opening balance: "))
                print("  Account created.")
            elif ch == "2":
                get_account("Account no: ").deposit(read_amount("Amount: "))
                print("  Deposit successful.")
            elif ch == "3":
                get_account("Account no: ").withdraw(read_amount("Amount: "))
                print("  Withdrawal successful.")
            elif ch == "4":
                src = get_account("From account: ")
                dst = get_account("To account  : ")
                src.transfer(dst, read_amount("Amount: "))
                print("  Transfer successful.")
            elif ch == "5":
                acc = get_account("Account no: ")
                print(acc)
                print("\n".join(acc.transactions))
            elif ch == "6":
                print(f"  Interest credited: {get_account('Account no: ').add_interest():.2f}")
            elif ch == "7":
                BankAccount.update_interest_rate(read_amount("New rate (%): "))
                print(f"  Rate is now {BankAccount.interest_rate}%")
            elif ch == "8":
                print(f"Total accounts: {BankAccount.total_accounts} | Rate: {BankAccount.interest_rate}%")
                for acc in accounts.values():
                    print(" ", acc)
            elif ch == "0":
                break
            else:
                print("  Invalid choice.")
        except ValueError as err:
            print(f"  Error: {err}")


if __name__ == "__main__":
    main()
