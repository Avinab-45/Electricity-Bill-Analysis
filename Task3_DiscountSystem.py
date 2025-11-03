x = int(input("Enter number of units consumed: "))
y = x - 100
z = x - 200
if x <= 100:
    bill = (100 * 0)
    print(f"0-100 units = No Charges.")
elif x <= 200:
    bill = (100 * 0) + (y * 5)
    print(f"0-100 units = No Charges.")
    print(f"101-200 units {y} x 5 = {bill}.")
else:
    bill = (100 * 0) + (y * 5) + (z * 10)
    print(f"0-100 units charge: No Charges.")
    print(f"101-200 units {y} x 5 = {y * 5}.")
    print(f">200 units charge: {z} x 10 = {z * 10}.")
print(f"Total amount before any adjustments = {bill}.")
if x <= 150:
    print("\"Low Consumption- Eco-Friendly User.\"")
elif x <= 200:
    print("\"Average Consumption- Moderate User\"")
else:
    print("\"HIGH CONSUMPTION-ENERGY EFFICIENCY ALERT!\"")
    dis = bill * 0.1
    final_bill = bill - dis
    print(f"Discount Applied= {dis}")
    print(f"Total amount after discount = {final_bill}")