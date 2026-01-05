class Account:
    def __init__(self, acc_no, name, balance=0):
        self.acc_no = acc_no
        self.name = name
        self.balance = balance
        self.transactions = []

    def deposit(self, amount):
        if amount <= 0:
            print("Deposit amount must be positive ")
            return
        self.balance += amount
        self.transactions.append(f"+{amount}")
        print("Deposit successful ")

    def withdraw(self, amount):
        if amount <= 0:
            print("Withdrawal amount must be positive ")
            return
        if amount > self.balance:
            print("Insufficient balance ")
            return
        self.balance -= amount
        self.transactions.append(f"-{amount}")
        print("Withdrawal successful ")

    def show_details(self):
        print(f"\nAccount No: {self.acc_no}")
        print(f"Name      : {self.name}")
        print(f"Balance   : {self.balance}")

    def show_transactions(self):
        if not self.transactions:
            print("No transactions found.")
            return
        print("Transaction History:")
        for t in self.transactions:
            print(t)


class Bank:
    def __init__(self):
        self.accounts = {}
        self.next_acc_no = 1001

    def create_account(self):
        name = input("Enter account holder name: ").strip()
        try:
            balance = float(input("Enter initial deposit: "))
            if balance < 0:
                raise ValueError
        except ValueError:
            print("Invalid amount ")
            return

        acc = Account(self.next_acc_no, name, balance)
        self.accounts[self.next_acc_no] = acc
        print(f"Account created successfully  Account No: {self.next_acc_no}")
        self.next_acc_no += 1

    def get_account(self):
        try:
            acc_no = int(input("Enter account number: "))
            return self.accounts.get(acc_no)
        except ValueError:
            return None

    def menu(self):
        while True:
            print("""
1. Create Account
2. Deposit
3. Withdraw
4. Check Balance
5. Transaction History
6. Exit
""")
            choice = input("Choose an option: ").strip()

            if choice == "1":
                self.create_account()

            elif choice == "2":
                acc = self.get_account()
                if not acc:
                    print("Account not found ")
                    continue
                amount = float(input("Enter deposit amount: "))
                acc.deposit(amount)

            elif choice == "3":
                acc = self.get_account()
                if not acc:
                    print("Account not found ")
                    continue
                amount = float(input("Enter withdrawal amount: "))
                acc.withdraw(amount)

            elif choice == "4":
                acc = self.get_account()
                if not acc:
                    print("Account not found ")
                    continue
                acc.show_details()

            elif choice == "5":
                acc = self.get_account()
                if not acc:
                    print("Account not found ")
                    continue
                acc.show_transactions()

            elif choice == "6":
                print("Thank you for using the banking system ")
                break

            else:
                print("Invalid choice ")


if __name__ == "__main__":
    bank = Bank()
    bank.menu()
