x = int(input("Enter number of units consumed by Consumer A: "))
y = int(input("Enter number of units consumed by Consumer B: "))
a = x - 100
b = x - 200
c = y - 100
d = y - 200
if x <= 100:
    bill1 = (100 * 0)
    print("No Charges for User A.")
elif x <= 200:
    bill1 = (100 * 0) + (a * 5)
    print(f"Charges for User A= {bill1}.")
else:
    bill1 = (100 * 0) + (a * 5) + (b * 10)
    print(f"Charges for User A= {bill1}.")
if x <= 150:
    print("\"Low Consumption- Eco-Friendly User.\"")
elif x <= 200:
    print("\"Average Consumption- Moderate User\"")
else:
    print("\"HIGH CONSUMPTION-ENERGY EFFICIENCY ALERT!\"")
    dis1 = bill1 * 0.1
    final_bill1 = bill1 - dis1
    print(f"Discount Applied= {dis1}")
    print(f"Total amount for User A after discount = {final_bill1}")

if y <= 100:
    bill2 = (100 * 0)
    print("No Charges for User B.")
elif y <= 200:
    bill2 = (100 * 0) + (c * 5)
    print(f"Charges of User B= {bill2}.")
else:
    bill2 = (100 * 0) + (c * 5) + (d * 10)
    print(f"Charges of User B= {bill2}.")
if y <= 150:
    print("\"Low Consumption- Eco-Friendly User.\"")
elif y <= 200:
    print("\"Average Consumption- Moderate User\"")
else:
    print("\"HIGH CONSUMPTION-ENERGY EFFICIENCY ALERT!\"")
    dis2 = bill2 * 0.1
    final_bill2 = bill2 - dis2
    print(f"Discount Applied= {dis2}")
    print(f"Total amount for User B after discount = {final_bill2}")

print("\n\t COMPARISON REPORT")

if x > y:
    diff1 = bill1 - bill2
    print(f"The difference between the original bills of two users is {diff1}.")
elif x < y:
    diff2 = bill2 - bill1
    print(f"The difference between the original bills of two users is {diff2}.")
else:
    print("Both the users have the same bill.")
if x>y:
    p = ((x - y)/y)*100
    print(f"User B consumes {p}% more than User A")
elif x<y:
    q = ((y - x)/x)*100
    print(f"User A consumes {q}% more than User B")
else:
    print("Both the users consume same units.")