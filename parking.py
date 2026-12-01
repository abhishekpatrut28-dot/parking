vehicle = input("Enter vehicle type: ").lower()
duration = int(input("Enter parking hours: "))

if vehicle == "2-wheeler" or vehicle == "two-wheeler":
    rate = 20

elif vehicle == "4-wheeler" or vehicle == "four-wheeler":
    rate = 50

elif vehicle == "heavy vehicle":
    rate = 100

else:
    rate = 0
    print("Invalid vehicle type")

fee = rate * duration

print("Vehicle Type:", vehicle)
print("Parking Duration:", duration)
print("Total Parking Fee: Rs.", fee)