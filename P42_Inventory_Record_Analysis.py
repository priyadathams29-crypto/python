"""P42: Maintain inventory records and compute total stock value."""
inventory={}
while True:
    print("\n1.Add/update item 2.View inventory 3.Total stock value 4.Exit")
    choice=input("Choice: ").strip()
    if choice=="1":
        name=input("Product name: ").strip(); quantity=int(input("Quantity: ")); price=float(input("Unit price: "))
        if not name or quantity<0 or price<0: print("Enter a name and non-negative quantity/price.")
        else: inventory[name]={"quantity":quantity,"price":price}
    elif choice=="2":
        for name,item in inventory.items(): print(name,item["quantity"],f"unit={item['price']:.2f}")
    elif choice=="3":
        print(f"Stock value: {sum(v['quantity']*v['price'] for v in inventory.values()):.2f}")
    elif choice=="4": break
    else: print("Invalid choice.")
