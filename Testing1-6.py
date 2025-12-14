# Main Menu Loop
# -------------------------------
def main():
    print("========= Market Inventory System =========")
    print("1. Add Item")
    print("2. Update Item")
    print("3. View Inventory")
    print("4. Remove Item")
    print("5. Search by Category")
    print("6. Exit")
    print("===========================================")

    choice = input("Choose an option (1-6): ")

    # Inventory List (each item in a dictionary)
    inventory = [ ]

    def add_item():
        name = input("Enter an item name: ")
        price = float(input("Enter item name: "))
        quantity = int(input("Enter item quantity: "))
        category = input("Enter item category: ")

        item = {
            "name": name,
            "price": price,
            "quantity": quantity,
            "category": category
        }

        inventory.append(item)
        print(f"\n Item '{name}' added successfully!\n")

    if choice == "1":
        add_item()
    elif choice == "2":
        update_item()
    elif choice == "3":
        view_inventory()
    elif choice == "4":
        remove_item()
    elif choice == "5":
        search_by_category()
    elif choice == "6"
        print("\nExiting program. Goodbye!")
        break
    else:
        print("\nx Invalid choice. Try again.\n") .


# Run the system
main()
