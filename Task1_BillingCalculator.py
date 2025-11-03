x = int(input("Enter number of units consumed: "))
if x <= 100:
    print("No unit charges.")
elif x <= 200:
    print(f"Your Electricity bill is = {x * 5}.")
else:
    print(f"Your Electricity bill is= {x * 100}.")