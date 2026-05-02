class ATM:
    def __init__(self, name, balance, pin):
        self.name = name
        self.__balance = balance
        self.__pin = pin

    def check_balance(self, entered_pin):
        if entered_pin == self.__pin:
            print("Balance:", self.__balance)
        else:
            print("Wrong PIN ❌")

    def deposit(self, amount):
        self.__balance += amount
        print("Amount deposited successfully")

    def withdraw(self, amount, entered_pin):
        if entered_pin == self.__pin:
            if amount <= self.__balance:
                self.__balance -= amount
                print("Withdraw successful")
            else:
                print("Insufficient balance ❌")
        else:
            print("Wrong PIN ❌")


# 👉 OBJECT CREATED HERE
user = ATM("Shifa", 10000, 1234)

# 👉 USING OBJECT
user.check_balance(1234)
user.deposit(2000)
user.withdraw(3000, 1234)