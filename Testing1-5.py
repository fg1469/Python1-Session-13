

try:
    result = 10 / 0

except:
    print("You can't divide by zero")

try:
    number = int("Hello")

except ValueError:
        print("That is not a valid number! Try again")


try:
    number = int(input("Enter a number:"))
    result = 10 / number

except ValueError:
    print("Please enter a valid number!")

except ZeroDivisionError:
    print("Number can't be divided by zero")

else:
    print("Success... Results:", result)

finally:
    print("Program Finished Executing!")



'''
Challenge: Optimize the function to handle large input lists efficiently.

==============================
Description: Develop a function called find_common_elements that takes two lists
as input and returns a new list containing elements that are common to both input lists.
'''

# Draft for : Assignment 17 : :

def find_common_elements(list1, list2):
    return list(set(list1)) & set(list2)

abdul = [1, 2, 3, 4, 5, 6]
Generated = [10, 5, 6, 8, 28, 50]

items = []

while True:
    item = input("Enter an item (or type 'done' to finish): ")
    if item.lower() == "done":
        break
    items.append(item)

print(items)

index_count = len(list1)

for i in range():
    if not




result = find_common_elements(abdul, Generated)
print(result)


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
# - Bananas (Price: $0.5. Qty: 200)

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






