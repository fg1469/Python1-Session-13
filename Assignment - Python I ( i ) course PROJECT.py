

'''
Project
|You are tasked with creating a simple inventory management system for a market. The system should allow users to add, update, view, and remove items from the inventory. Each item in the inventory will have a name, price, quantity, and category.

Functionality:

Add Item: Create a function add_item that allows users to add a new item to the inventory. Users should input the name, price, quantity, and category of the item.

Update Item: Implement a function update_item that allows users to update the details of an existing item in the inventory. Users should be able to update the price, quantity, and category of the item.

View Inventory: Develop a function view_inventory that displays all items in the inventory along with their details (name, price, quantity, and category).

Remove Item: Create a function remove_item that allows users to remove an item from the inventory based on its name.

Search by Category: Implement a function search_by_category that allows users to search for items in the inventory based on their category. The function should display all items belonging to the specified category.

Project Structure:

Define a list inventory to store the items in the market inventory. Each item should be represented as a dictionary with keys for name, price, quantity, and category.

Implement the functions add_item, update_item, view_inventory, remove_item, and search_by_category to manage the inventory.

Create a main loop to interact with the user. The loop should prompt the user to choose from various options such as adding, updating, viewing, removing items, or searching by category.
'''

# Project

    # ========= Market Inventory System =========
    # 1. Add Item
    # 2. Update Item
    # 3. View Inventory
    # 4. Remove Item
    # 5. Search by Category
    # 6. Exit
#   ===============================================
#   Choose an option (1-6): 1
#   Enter item name: Tomatos
#   Enter item price: 1
#   Enter item quantity: 20
#   Enter item category: Veggie

# Item 'Tomatos' added successfully!

    # ========= Market Inventory System =========
    # 1. Add Item
    # 2. Update Item
    # 3. View Inventory
    # 4. Remove Item
    # 5. Search by Category
    # 6. Exit
#   ===============================================
#   Choose an option (1-6): 1
#   Enter item name: Bananas
#   Enter item price: 0.50
#   Enter item quantity: 200
#   Enter item category: Fruits

# Item 'Bananas' added successfully!

    # ========= Market Inventory System =========
    # 1. Add Item
    # 2. Update Item
    # 3. View Inventory
    # 4. Remove Item
    # 5. Search by Category
    # 6. Exit
#   ===============================================
#   Choose an option (1-6): 3

# ---------- Inventory Items ---------
#   Name: Tomatos
#   Price: 1
#   Quantity: 20
#   Category: Veggie
# --------------------------------------
#   Name: Bananas
#   Price: 0.50
#   Quantity: 200
#   Category: Fruits
# --------------------------------------

    # ========= Market Inventory System =========
    # 1. Add Item
    # 2. Update Item
    # 3. View Inventory
    # 4. Remove Item
    # 5. Search by Category
    # 6. Exit
#   ===============================================
#   Choose an option (1-6): 5
#   Enter category to search: Fruits

# Items in category 'Fruits':
# - Bananas (Price: $0.5; Qty: 200)

   # ========= Market Inventory System =========
    # 1. Add Item
    # 2. Update Item
    # 3. View Inventory
    # 4. Remove Item
    # 5. Search by Category
    # 6. Exit
#   ===============================================
#   Choose an option (1-6): 2
#   Enter the name of the item to update: Bananas

#   Item found! Leave blank if no change

#   New price: 1.50
#   New quantity: 200
#   New category: Fruits

# Item 'Bananas' updated successfully!

   # ========= Market Inventory System =========
    # 1. Add Item
    # 2. Update Item
    # 3. View Inventory
    # 4. Remove Item
    # 5. Search by Category
    # 6. Exit
#   ===============================================
#   Choose an option (1-6): 4
#   Enter the name of the item to remove: Bananas

# Item 'Bananas' removed successfully!

   # ========= Market Inventory System =========
    # 1. Add Item
    # 2. Update Item
    # 3. View Inventory
    # 4. Remove Item
    # 5. Search by Category
    # 6. Exit
#   ===============================================
#   Choose an option (1-6): 3

# ---------- Inventory Items ---------
#   Name: Tomatos
#   Price: 1
#   Quantity: 20
#   Category: Veggie
# --------------------------------------

   # ========= Market Inventory System =========
    # 1. Add Item
    # 2. Update Item
    # 3. View Inventory
    # 4. Remove Item
    # 5. Search by Category
    # 6. Exit
#   ===============================================
#   Choose an option (1-6): 6

#   Exiting program. Goodbye!


# Main Menu Loop
# -------------------------------
def main():
    # Inventory List (each item in a dictionary)
    inventory = []

    while True:
        print("========= Market Inventory System =========")
        print("1. Add Item")
        print("2. Update Item")
        print("3. View Inventory")
        print("4. Remove Item")
        print("5. Search by Category")
        print("6. Exit")
        print("===========================================")

        choice = input("Choose an option (1-6): ")

        def add_item():
            name = input("Enter an item name: ")
            price = float(input("Enter item price: "))
            quantity = int(input("Enter item quantity: "))
            category = input("Enter item category: ")

            item = {
                "name": name,
                "price": price,
                "quantity": quantity,
                "category": category
            }

            inventory.append(item)
            print(f"\nItem '{name}' added successfully!\n")

        def update_item():
            name = input("Enter the name of the item to update: ")

            for item in inventory:
                if item["name"].lower() == name.lower():
                    print("\nItem found! Leave blank if no change.")

                    new_price = input("New price: ")
                    new_quantity = input("New quantity: ")
                    new_category = input("New category: ")

                    if new_price:
                        item["price"] = float(new_price)
                    if new_quantity:
                        item["quantity"] = int(new_quantity)
                    if new_category:
                        item["category"] = new_category

                    print(f"\nItem '{name}' updated successfully!\n")
                    return

            print("\nItem not found.\n")

        def view_inventory():
            if not inventory:
                print("\nInventory is empty.\n")
                return

            print("\n---------- Inventory Items ---------")
            for item in inventory:
                print(f"Name: {item['name']}")
                print(f"Price: {item['price']}")
                print(f"Quantity: {item['quantity']}")
                print(f"Category: {item['category']}")
                print("--------------------------------------")

        def remove_item():
            name = input("Enter the name of the item to remove: ")

            for item in inventory:
                if item["name"].lower() == name.lower():
                    inventory.remove(item)
                    print(f"\nItem '{name}' removed successfully!\n")
                    return

            print("\nItem not found.\n")

        def search_by_category():
            category = input("Enter category to search: ")
            found = False

            print(f"\nItems in category '{category}':")
            for item in inventory:
                if item["category"].lower() == category.lower():
                    print(f"- {item['name']} (Price: ${item['price']}; Qty: {item['quantity']})")
                    found = True

            if not found:
                print("No items found in this category.")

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
        elif choice == "6":
            print("\nExiting program. Goodbye!")
            break
        else:
            print("\nInvalid choice. Try again.\n")


# Run the system
main()
