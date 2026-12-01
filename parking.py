vehicle_no = input("Enter vehicle number: ")
vehicle = input("Enter vehicle type: ")
duration = int(input("Enter parking hours: "))

if vehicle.lower() == "two-wheeler":
    rate = 20
elif vehicle.lower() == "four-wheeler":
    rate = 50
elif vehicle.lower() == "heavy vehicle":
    rate = 100
else:
    rate = 0

print("Vehicle Number:", vehicle_no)
print("Total Fee:", rate * duration)