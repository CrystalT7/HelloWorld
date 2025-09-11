amount = float(input("Enter a dollar amount"))
quarters = 0
dimes = 0
nickels = 0
pennies = 0

if amount >= 0.25:
    quarters = int (amount/0.25)
    amount -= (quarters * 0.25)

if amount >= 0.10:
    dimes = int (amount/0.10)
    amount -= dimes * .10

if amount >= 0.05:
    nickels = int (amount/0.05)
    amount -= nickels * 0.05

if amount >= 0.01:
    pennies = int (amount/0.01)
    amount -= pennies * 0.01

total = quarters + dimes + nickels + pennies
print("The minimum number of coins is: ", total)
print(quarters, "quarters")
print(dimes, "dimes")
print(nickels, "nickels")
print(pennies, "pennies")


