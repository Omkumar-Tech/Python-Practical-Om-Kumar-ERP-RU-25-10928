# Name    : Om Kumar
# Roll No : ERP : RU-25-10928
# Unit    : 3 - Object-Oriented Programming in Python
# Question: 3.1 - Multi-Account Banking Application

"""BankAccount class with encapsulation, class variables, classmethod/staticmethod."""

from datetime import datetime


class BankAccount:
    total_accounts = 0                    # class variable
    interest_rate = 4.0                   # class variable (% per annum)
    MIN_BALANCE = 500                     # overdraft protection limit

    def __init__(self, account_no, holder, opening_balance=0):
        if not BankAccount.is_valid_account_number(account_no):
            raise ValueError("Account number must be exactly 10 digits")
        self._account_no = account_no     # protected
        self.holder = holder
        self.__balance = opening_balance  # private
        self.history = []
        BankAccount.total_accounts += 1
        self._log("OPEN", opening_balance)

    # ---- encapsulated access ----
    @property
    def account_no(self):
        return self._account_no

    @property
    def balance(self):
        return self.__balance

    def _log(self, kind, amount):
        stamp = datetime.now().strftime("%Y-%m-%d %H:%M:%S")
        self.history.append((stamp, kind, amount, self.__balance))

    def deposit(self, amount):
        if amount <= 0:
            raise ValueError("Deposit must be positive")
        self.__balance += amount
        self._log("DEPOSIT", amount)

    def withdraw(self, amount):
        if amount <= 0:
            raise ValueError("Withdrawal must be positive")
        if self.__balance - amount < BankAccount.MIN_BALANCE:
            raise ValueError(f"Overdraft protection: minimum balance Rs.{BankAccount.MIN_BALANCE} required")
        self.__balance -= amount
        self._log("WITHDRAW", amount)

    def transfer(self, other, amount):
        self.withdraw(amount)
        other.deposit(amount)
        self.history[-1] = (self.history[-1][0], f"TRANSFER-OUT to {other.account_no}", amount, self.__balance)
        other.history[-1] = (other.history[-1][0], f"TRANSFER-IN from {self.account_no}", amount, other.balance)

    def apply_interest(self):
        interest = round(self.__balance * BankAccount.interest_rate / 100, 2)
        self.__balance += interest
        self._log("INTEREST", round(interest, 2))

    @classmethod
    def set_interest_rate(cls, rate):
        if rate < 0:
            raise ValueError("Rate cannot be negative")
        cls.interest_rate = rate

    @staticmethod
    def is_valid_account_number(number):
        return isinstance(number, str) and number.isdigit() and len(number) == 10

    def statement(self):
        print(f"\nStatement for {self.holder} ({self._account_no})")
        for stamp, kind, amt, bal in self.history:
            print(f"  {stamp} | {kind:<32} | {amt:>10} | bal {bal:>10}")

    def __str__(self):
        return f"{self.holder} [{self._account_no}] Balance: Rs.{self.__balance:,.2f}"


accounts = {}


def get_account(prompt="Account number: "):
    no = input(prompt).strip()
    if no not in accounts:
        raise KeyError(f"No account found with number {no}")
    return accounts[no]


def amount_input(prompt="Amount: "):
    try:
        return float(input(prompt))
    except ValueError:
        raise ValueError("Amount must be a number")


MENU = """
========== BANK MENU ==========
 1. Create account
 2. Deposit
 3. Withdraw
 4. Transfer
 5. Show account / statement
 6. Apply interest
 7. Change interest rate
 8. List all accounts
 0. Exit
==============================="""


def main():
    while True:
        print(MENU)
        choice = input("Choice: ").strip()
        try:
            if choice == "1":
                no = input("New 10-digit account number: ").strip()
                if no in accounts:
                    raise ValueError("Account already exists")
                name = input("Holder name: ").strip()
                opening = amount_input("Opening balance: ")
                accounts[no] = BankAccount(no, name, opening)
                print("  Account created.")
            elif choice == "2":
                acc = get_account()
                acc.deposit(amount_input())
                print("  Done.", acc)
            elif choice == "3":
                acc = get_account()
                acc.withdraw(amount_input())
                print("  Done.", acc)
            elif choice == "4":
                src = get_account("From account: ")
                dst = get_account("To account  : ")
                src.transfer(dst, amount_input())
                print("  Transfer complete.\n ", src, "\n ", dst)
            elif choice == "5":
                get_account().statement()
            elif choice == "6":
                acc = get_account()
                acc.apply_interest()
                print("  Interest applied.", acc)
            elif choice == "7":
                BankAccount.set_interest_rate(amount_input("New rate (%): "))
                print("  Interest rate is now", BankAccount.interest_rate, "%")
            elif choice == "8":
                for a in accounts.values():
                    print(" ", a)
                print("  Total accounts:", BankAccount.total_accounts)
            elif choice == "0":
                print("Thank you for banking with us.")
                break
            else:
                print("  Invalid choice.")
        except (ValueError, KeyError) as err:
            print("  Error:", err.args[0] if err.args else err)


if __name__ == "__main__":
    main()
