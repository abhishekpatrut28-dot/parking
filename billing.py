products = []
prices = []

print("Enter details for 5 purchased items (Shoes, Clothes, Smartphone, Smart Watch, Bluetooth Speaker):")

for i in range(5):
    name = input(f"Enter product {i + 1} name: ").strip()
    price = float(input(f"Enter price for {name} (Rs.): "))
    products.append(name)
    prices.append(price)

total_amount = sum(prices)

print("\n--- Purchase Summary ---")
for name, price in zip(products, prices):
    print(f"{name:<20} : Rs. {price:.2f}")
print("-" * 35)
print(f"Total Amount         : Rs. {total_amount:.2f}")