"""P10: Calculate item totals, delivery, discount, and payable bill."""
count = int(input("Number of different items: "))
if count <= 0: raise ValueError("Enter at least one item.")
subtotal = 0.0
for i in range(count):
    price = float(input(f"Item {i + 1} unit price: "))
    quantity = int(input(f"Item {i + 1} quantity: "))
    if price < 0 or quantity <= 0: raise ValueError("Price must be >= 0 and quantity > 0.")
    subtotal += price * quantity
delivery = float(input("Delivery charge: "))
discount_percent = float(input("Discount percentage (0-100): "))
if delivery < 0 or not 0 <= discount_percent <= 100:
    raise ValueError("Invalid delivery charge or discount.")
discount = subtotal * discount_percent / 100
print(f"Subtotal: {subtotal:.2f}")
print(f"Discount: {discount:.2f}")
print(f"Delivery: {delivery:.2f}")
print(f"Amount payable: {subtotal - discount + delivery:.2f}")
