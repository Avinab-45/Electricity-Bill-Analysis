season = input("Enter season (summer/winter): ").lower()
time_of_day = input("Enter time of day (peak/off-peak): ").lower()
units = int(input("Enter total units consumed: "))

if season == "summer":
    base_rate = 10
else:
    base_rate = 5
if time_of_day == "peak":
    base_rate+=2
else:
    base_rate+=0

total_bill = units*base_rate

predicted_units = int(units*1.1)
predicted_bill = predicted_units*base_rate

if units<=150:
    tip = "Great job! Keep conserving energy. Try using LED lights."
elif units<=250:
    tip = "Good usage, but switch off devices when not in use."
else:
    tip = "High usage detected! Consider using energy-efficient appliances."

print("\n -----ADVANCED BILLING SYSTEM-----")
print(f"Season:{season.capitalize()}")
print(f"Time of day:{time_of_day.capitalize()}")
print(f"Units consumed:{units}")
print(f"Applied Rate per unit: ₹{base_rate}")
print(f"Total Bill: ₹{total_bill}")
print(f"Predicted Next Month Units: {predicted_units}")
print(f"Predicted Next Month Bill: ₹{predicted_bill}")
print(f"Energy Tip: {tip}")
