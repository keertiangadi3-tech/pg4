balance = float(input("Enter initial account balance: "))
deposit = float(input("Enter deposit amount: "))
balance = balance + deposit
withdraw = float(input("Enter withdraw amount: "))

if withdraw <= balance:
    balance = balance - withdraw
    print("Withdrawal successful")
else:
    print("Insufficient balance")

print("Final account balance:", balance)