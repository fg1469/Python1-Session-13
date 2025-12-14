
# Assignment 17 - Draft


'''
Challenge: Optimize the function to handle large input lists efficiently.

==============================
Description: Develop a function called find_common_elements that takes two lists
as input and returns a new list containing elements that are common to both input lists.
'''


def find_common_elements(list1, list2):
    return list(set(list1)) & set(list2)


index_1 = []
index_2 = []

while True:
    index_item_1 = input("Enter an item (or type 'oneday' to finish): ")
    if index_item_1.lower() == "oneday":
        break
    index_1.append(index_item_1)

print(index_1)

while True:
    index_item_2 = input("Enter an item (or type 'oneday' to finish): ")
    if index_item_2.lower() == "oneday":
        break
    index_2.append(index_item_1)

print(index_2)

towards_1 = len(index_1)
towards_2 = len(index_2)

if towards_1 > towards_2:
    a = int(towards_1)
elif towards_1 < towards_2:
    b = int(towards_2)

for i in range(a - 1):
    if not index_item_1.isalpha() and index_item_2.isalpha():
        print("Items are not common.")
    elif not index_item_1.isnumeric() and index_item_2.isnumeric():
        print("Items are not common.")
    elif not index_item_1.isalnum() and index_item_2.isalnum():
        print("Items are not common.")
    else:
        result = find_common_elements(index_1, index_2)
for i in range(b - 1):
    if not index_item_1.isalpha() and index_item_2.isalpha():
        print("Items are not common.")
    elif not index_item_1.isnumeric() and index_item_2.isnumeric():
        print("Items are not common.")
    elif not index_item_1.isalnum() and index_item_2.isalnum():
        print("Items are not common.")
    else:
        result = find_common_elements(index_1, index_2)

result = find_common_elements(index_1, index_2)
print(result)

# ========================================================================================================

'''
How would you implement the Bubble Sort Algorithm in Python to sort a list of numbers in ascending order?
Give an example
'''


def bubbles(array):
    number = len(array)

    # we will be creating a nested loop to do the bubble sorting for the elements
    for i in range(number):
        for j in range(0, number - i - 1):
            # here we will be doing the swaps for elements
            if array[j] > array[j + 1]:
                array[j], array[j + 1] = array[j + 1], array[j]

    return array

list_testing = [90, 64, 34, 25, 12, 22, 11]
sorted_list = bubbles(list_testing)

print("Sorted List: ", sorted_list)

