# try:
#     balance = 1000
#     amount = int(input("Enter amount to withdraw: "))

#     if amount > balance:
#         raise ValueError("Insufficient balance.")
#     else:
#         balance -= amount
#         print("Withdrawal successful! Remaining balance:", balance)

# except ValueError as e:
#     print("Error:", e)

# finally:
#     print("Thanks for using our ATM service.")
try:
    a = int(input("Enter numerator: "))
    b = int(input("Enter denominator: "))
    print("Result:", a / b)

except ZeroDivisionError:
    print("Error: Cannot divide by zero!")

except ValueError:
    print("Error: Please enter valid numbers!")
