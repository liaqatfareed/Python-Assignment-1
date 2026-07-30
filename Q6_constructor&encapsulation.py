class BankAccount:

    def __init__(self, acc_number, balance, holder_name):
        self.__acc_number = acc_number
        self.__balance = balance
        self.holder_name = holder_name

    
    def deposit(self, amount):
        self.__balance = self.__balance + amount
        print("Deposit successful")

    def withdraw(self, amount):

        if amount <= self.__balance:
            self.__balance = self.__balance - amount
            print("Withdraw successful")
        else:
            print("low_balance")

    def get_balance(self):
        return self.__balance

    def display_account_info(self):
        print("Account Holder:", self.holder_name)
        print("Balance:", self.__balance)


account = BankAccount("12345", 10000.0, "Ali")

account.display_account_info()

account.deposit(5000)
account.withdraw(3000)

print("Current Balance:", account.get_balance())

try:
    print(account.__balance)
except AttributeError:
    print("Private balance cannot be accessed directly.")