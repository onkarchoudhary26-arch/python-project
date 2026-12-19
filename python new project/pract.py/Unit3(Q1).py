#Multi-Account Banking Application
#Classes, Constructors, Encapsulation & Class Variables

class BankAccount:
    total_accounts = 0
    interest_rate = 4.0

    def __init__(self, acc_no, name, balance=0):
        self._account_number = acc_no
        self.name = name
        self.__balance = balance
        self.history = []
        BankAccount.total_accounts += 1

    @staticmethod
    def validate_account(acc_no):
        return acc_no.isdigit() and len(acc_no) == 10

    @classmethod
    def update_interest(cls, rate):
        if rate < 0:
            print("Invalid interest rate!")
            return
        cls.interest_rate = rate
        print("Interest rate updated!")

    def deposit(self, amount):
        if amount <= 0:
            print("Invalid amount!")
            return

        self.__balance += amount
        self.history.append(f"Deposited Rs. {amount}")
        print("Deposit Successful!")

    def withdraw(self, amount):
        if amount <= 0:
            print("Invalid amount!")
        elif amount > self.__balance:
            print("Insufficient Balance!")
        else:
            self.__balance -= amount
            self.history.append(f"Withdrawn Rs. {amount}")
            print("Withdrawal Successful!")

    def transfer(self, other, amount):
        if amount <= 0:
            print("Invalid amount!")
        elif amount > self.__balance:
            print("Insufficient Balance!")
        elif self == other:
            print("Cannot transfer to same account!")
        else:
            self.__balance -= amount
            other.__balance += amount

            self.history.append(f"Transferred Rs. {amount} to {other.name}")
            other.history.append(f"Received Rs. {amount} from {self.name}")

            print("Transfer Successful!")

    def display(self):
        print("Account Number:", self._account_number)
        print("Name:", self.name)
        print("Balance: Rs.", self.__balance)

    def show_history(self):
        if not self.history:
            print("No transactions found!")
        else:
            for transaction in self.history:
                print(transaction)


accounts = {}

while True:
    print("\n===== BANK MANAGEMENT SYSTEM =====")
    print("1. Create Account")
    print("2. Deposit")
    print("3. Withdraw")
    print("4. Transfer")
    print("5. Account Details")
    print("6. Transaction History")
    print("7. Update Interest Rate")
    print("8. Total Accounts")
    print("9. Exit")

    try:
        choice = int(input("Enter choice: "))

        if choice == 1:
            acc = input("Enter 10-digit account number: ")

            if not BankAccount.validate_account(acc):
                print("Invalid Account Number!")
                continue

            if acc in accounts:
                print("Account Already Exists!")
                continue

            name = input("Enter name: ")
            balance = float(input("Enter initial balance: "))

            if balance < 0:
                print("Balance cannot be negative!")
                continue

            accounts[acc] = BankAccount(acc, name, balance)
            print("Account Created Successfully!")

        elif choice == 2:
            acc = input("Enter account number: ")

            if acc in accounts:
                amount = float(input("Enter amount: "))
                accounts[acc].deposit(amount)
            else:
                print("Account Not Found!")

        elif choice == 3:
            acc = input("Enter account number: ")

            if acc in accounts:
                amount = float(input("Enter amount: "))
                accounts[acc].withdraw(amount)
            else:
                print("Account Not Found!")

        elif choice == 4:
            sender = input("Enter sender account: ")
            receiver = input("Enter receiver account: ")

            if sender in accounts and receiver in accounts:
                amount = float(input("Enter amount: "))
                accounts[sender].transfer(accounts[receiver], amount)
            else:
                print("Account Not Found!")

        elif choice == 5:
            acc = input("Enter account number: ")

            if acc in accounts:
                accounts[acc].display()
            else:
                print("Account Not Found!")

        elif choice == 6:
            acc = input("Enter account number: ")

            if acc in accounts:
                accounts[acc].show_history()
            else:
                print("Account Not Found!")

        elif choice == 7:
            rate = float(input("Enter new interest rate: "))
            BankAccount.update_interest(rate)

        elif choice == 8:
            print("Total Accounts:", BankAccount.total_accounts)
            print("Interest Rate:", BankAccount.interest_rate, "%")

        elif choice == 9:
            print("Thank You!")
            break

        else:
            print("Invalid Choice!")

    except ValueError:
        print("Invalid Input! Please enter valid numbers.")