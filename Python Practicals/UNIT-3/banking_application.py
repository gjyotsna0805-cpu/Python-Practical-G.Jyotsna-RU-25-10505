
# Multi-Account Banking Application

class BankAccount:

    # Class variables
    total_accounts = 0
    interest_rate = 0.05

    def __init__(self, name, account_number, balance):

        if not self.validate_account_number(account_number):
            raise ValueError("Invalid account number!")

        if balance < 0:
            raise ValueError("Initial balance cannot be negative.")

        self.name = name
        self._account_number = account_number
        self.__balance = balance

        self.transaction_history = []

        BankAccount.total_accounts += 1

        self.transaction_history.append(
            "Account created with balance Rs. " + str(balance)
        )

    # Deposit money
    def deposit(self, amount):

        if amount <= 0:
            print("Deposit amount must be positive.")
            return

        self.__balance += amount

        self.transaction_history.append(
            "Deposited Rs. " + str(amount)
        )

        print("Deposit successful!")
        print("Current Balance:", self.__balance)

    # Withdraw money
    def withdraw(self, amount):

        if amount <= 0:
            print("Withdrawal amount must be positive.")
            return

        if amount > self.__balance:
            print("Insufficient balance! Overdraft not allowed.")
            return

        self.__balance -= amount

        self.transaction_history.append(
            "Withdrawn Rs. " + str(amount)
        )

        print("Withdrawal successful!")
        print("Current Balance:", self.__balance)

    # Transfer money between accounts
    def transfer(self, receiver, amount):

        if receiver is self:
            print("Cannot transfer to the same account.")
            return

        if amount <= 0:
            print("Transfer amount must be positive.")
            return

        if amount > self.__balance:
            print("Insufficient balance for transfer.")
            return

        self.__balance -= amount
        receiver.__balance += amount

        self.transaction_history.append(
            "Transferred Rs. " + str(amount) +
            " to " + receiver._account_number
        )

        receiver.transaction_history.append(
            "Received Rs. " + str(amount) +
            " from " + self._account_number
        )

        print("Transfer successful!")

    # Display account details
    def display_account(self):

        print("\n========== ACCOUNT DETAILS ==========")
        print("Name:", self.name)
        print("Account Number:", self._account_number)
        print("Balance: Rs.", self.__balance)
        print("Interest Rate:", BankAccount.interest_rate * 100, "%")

    # Display transaction history
    def show_history(self):

        print("\n========== TRANSACTION HISTORY ==========")

        for transaction in self.transaction_history:
            print(transaction)

    # Apply interest
    def apply_interest(self):

        interest = self.__balance * BankAccount.interest_rate

        self.__balance += interest

        self.transaction_history.append(
            "Interest credited: Rs. " + str(round(interest, 2))
        )

        print("Interest credited: Rs.", round(interest, 2))

    # Class method to update interest rate
    @classmethod
    def update_interest_rate(cls, new_rate):

        if new_rate < 0:
            print("Interest rate cannot be negative.")
            return

        cls.interest_rate = new_rate / 100

        print("Interest rate updated successfully!")

    # Static method to validate account number
    @staticmethod
    def validate_account_number(account_number):

        return (
            account_number.isdigit()
            and 6 <= len(account_number) <= 12
        )


# Main program

accounts = {}

while True:

    print("\n========== BANKING APPLICATION ==========")
    print("1. Create Account")
    print("2. Deposit Money")
    print("3. Withdraw Money")
    print("4. Transfer Money")
    print("5. View Account")
    print("6. Transaction History")
    print("7. Update Interest Rate")
    print("8. Apply Interest")
    print("9. Total Accounts")
    print("10. Exit")

    choice = input("Enter your choice: ")

    try:

        if choice == "1":

            name = input("Enter account holder name: ")
            account_number = input("Enter account number: ")

            if account_number in accounts:
                print("Account number already exists.")
                continue

            balance = float(input("Enter initial balance: "))

            account = BankAccount(
                name, account_number, balance
            )

            accounts[account_number] = account

            print("Account created successfully!")

        elif choice == "2":

            number = input("Enter account number: ")

            if number in accounts:
                amount = float(input("Enter deposit amount: "))
                accounts[number].deposit(amount)
            else:
                print("Account not found!")

        elif choice == "3":

            number = input("Enter account number: ")

            if number in accounts:
                amount = float(input("Enter withdrawal amount: "))
                accounts[number].withdraw(amount)
            else:
                print("Account not found!")

        elif choice == "4":

            sender_number = input("Enter sender account number: ")
            receiver_number = input("Enter receiver account number: ")

            if sender_number not in accounts:
                print("Sender account not found!")

            elif receiver_number not in accounts:
                print("Receiver account not found!")

            else:
                amount = float(input("Enter transfer amount: "))

                accounts[sender_number].transfer(
                    accounts[receiver_number], amount
                )

        elif choice == "5":

            number = input("Enter account number: ")

            if number in accounts:
                accounts[number].display_account()
            else:
                print("Account not found!")

        elif choice == "6":

            number = input("Enter account number: ")

            if number in accounts:
                accounts[number].show_history()
            else:
                print("Account not found!")

        elif choice == "7":

            rate = float(input("Enter new interest rate (%): "))

            BankAccount.update_interest_rate(rate)

        elif choice == "8":

            number = input("Enter account number: ")

            if number in accounts:
                accounts[number].apply_interest()
            else:
                print("Account not found!")

        elif choice == "9":

            print("Total Accounts Created:", BankAccount.total_accounts)

        elif choice == "10":

            print("Thank you for using our banking system!")
            break

        else:
            print("Invalid choice! Please select from 1 to 10.")

    except ValueError as e:
        print("Invalid input:", e)

    except Exception as e:
        print("Unexpected error:", e)
