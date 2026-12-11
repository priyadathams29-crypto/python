"""P41: Dictionary-based contact directory with add/search/update/remove."""
contacts={}
while True:
    print("\n1.Add 2.Search 3.Update 4.Remove 5.List 6.Exit")
    choice=input("Choice: ").strip()
    if choice=="1":
        name=input("Name: ").strip(); phone=input("Phone: ").strip()
        if not name or not phone: print("Name and phone are required.")
        else: contacts[name]=phone; print("Saved.")
    elif choice=="2":
        name=input("Name to search: ").strip(); print(contacts.get(name,"Contact not found."))
    elif choice=="3":
        name=input("Existing name: ").strip()
        if name not in contacts: print("Contact not found.")
        else: contacts[name]=input("New phone: ").strip(); print("Updated.")
    elif choice=="4":
        name=input("Name to remove: ").strip()
        if contacts.pop(name,None) is None: print("Contact not found.")
        else: print("Removed.")
    elif choice=="5":
        for name,phone in sorted(contacts.items()): print(name,phone)
    elif choice=="6": break
    else: print("Invalid choice.")
