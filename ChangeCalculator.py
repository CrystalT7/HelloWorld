amount = float(input("Enter a dollar amount: "))
quarters = 0
dimes = 0
nickels = 0
pennies = 0

amount = round(amount,2)

if amount >= 0.25:
    quarters = int(amount / 0.25)
    amount -= round(quarters * 0.25,2)

if amount >= 0.10:
    dimes = int(amount / 0.10)
    amount -= round(dimes * 0.10,2)

if amount >= 0.05:
    nickels = int(amount / 0.05)
    amount -= round(nickels * 0.05,2)

if amount >= 0.01:
    pennies = int(amount / 0.01)
    amount -= round(pennies * 0.01,2)

total = quarters + dimes + nickels + pennies
print("The minimum number of coins is: ", total)
print(quarters, "quarters")
print(dimes, "dimes")
print(nickels, "nickels")
print(pennies, "pennies")


