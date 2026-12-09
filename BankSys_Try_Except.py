# ---------- Task 2: Custom exceptions ----------
class InsufficientFundsError(Exception):
    pass

class InvalidAmountError(Exception):
    pass

class AccountNotFoundError(Exception):
    pass


# ---------- Bank class ----------
class Bank:
    def __init__(self):
        self.accounts = {}   # account name -> balance

    def create_account(self, name, balance=0):
        if balance < 0:
            raise InvalidAmountError("Opening balance cannot be negative.")
        self.accounts[name] = balance
        print(f"Account created for {name} with balance {balance}")

    def get_account(self, name):
        if name not in self.accounts:
            raise AccountNotFoundError(f"Account '{name}' does not exist.")
        return self.accounts[name]

    def deposit(self, name, amount):
        self.get_account(name)
        if amount <= 0:
            raise InvalidAmountError("Deposit amount must be positive.")
        self.accounts[name] += amount
        print(f"Deposited {amount}. New balance: {self.accounts[name]}")

    def withdraw(self, name, amount):
        balance = self.get_account(name)
        if amount <= 0:
            raise InvalidAmountError("Withdrawal amount must be positive.")
        if amount > balance:
            raise InsufficientFundsError(
                f"Cannot withdraw {amount}. Balance is only {balance}."
            )
        self.accounts[name] -= amount
        print(f"Withdrew {amount}. New balance: {self.accounts[name]}")

    def check_balance(self, name):
        print(f"{name}'s balance: {self.get_account(name)}")


# ---------- Task 1: Built-in exceptions ----------
print("--- Task 1: Built-in exceptions ---")

try:
    amount = int("abc")          # not a number
except ValueError:
    print("ValueError: Please enter a valid number.")

try:
    result = 100 / 0             # divide by zero
except ZeroDivisionError:
    print("ZeroDivisionError: Cannot divide by zero.")

try:
    data = {"Ravi": 500}
    print(data["Amit"])          # key does not exist
except KeyError:
    print("KeyError: Account key not found.")


# ---------- Task 3: Handling different error scenarios ----------
print("\n--- Task 3: Banking with exception handling ---")
bank = Bank()

try:
    bank.create_account("Ravi", 1000)
    bank.deposit("Ravi", 500)
    bank.withdraw("Ravi", 200)
    bank.check_balance("Ravi")
except Exception as e:
    print("Error:", e)

# Each scenario below raises a different custom exception
tests = [
    lambda: bank.withdraw("Ravi", 5000),   # too much
    lambda: bank.deposit("Ravi", -100),    # negative amount
    lambda: bank.check_balance("Amit"),    # no such account
]

for test in tests:
    try:
        test()
    except InsufficientFundsError as e:
        print("InsufficientFundsError:", e)
    except InvalidAmountError as e:
        print("InvalidAmountError:", e)
    except AccountNotFoundError as e:
        print("AccountNotFoundError:", e)
    finally:
        print("Transaction attempt finished.")