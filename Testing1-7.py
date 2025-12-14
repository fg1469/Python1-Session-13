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

#   ====================================================================================================================
#   ====================================================================================================================

# Assignment 17 - Draft No. 2 (II)

def find_common_elements(list1, list2):
    return list((set(list1)) & set(list2))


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
    index_2.append(index_item_2)

print(index_2)


if len(index_2) > len(index_1) :
            for j in index_2:
                for i in index_1:
                    if not i.isalpha and i.is_integer and i.isdigit and j.isalpha and j.is_integer and j.isdigit:
                        print(" No elements are common to both input lists.")

if len(index_1) > len(index_2):
        for i in index_1:
            for j in index_2:
                if not i.isalpha and i.is_integer and i.isdigit and j.isalpha and j.is_integer and j.isdigit:
                    print(" No elements are common to both input lists.")


result = find_common_elements(index_1, index_2)
print(result)

#   ====================================================================================================================
#   ====================================================================================================================

# Assignment 17 - Draft No. 3 (III)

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
    index_2.append(index_item_2)

print(index_2)


    if len(index_2) <= len(index_1):
        pass
    else:
        for j in index_2:
            for i in index_1:
                if not i.isalpha and i.is_integer and i.isdigit and j.isalpha and j.is_integer and j.isdigit:
                    print(" No elements are common to both input lists.")

if len(index_1) > len(index_2) :
        for i in index_1:
            for j in index_2:
                if not i.isalpha and i.is_integer and i.isdigit and j.isalpha and j.is_integer and j.isdigit:
                    print(" No elements are common to both input lists.")


result = find_common_elements(index_1, index_2)
print(result)

#   ====================================================================================================================
#   ====================================================================================================================

# Assignment 17 - Solution (Key)

# Efficient and clear implementations

def fast_common(list1, list2):
    """
    Fastest approach for large lists.
    Returns a list of unique elements common to both lists (order not guaranteed).
    Time complexity: O(n + m) average (set creation + intersection).
    """
    return list(set(list1) & set(list2))


def ordered_common(list1, list2):
    """
    Preserve order from list1: return elements that appear in both lists,
    in the order they appear in list1, without duplicates.
    Time complexity: O(n + m).
    """
    set2 = set(list2)          # O(m)
    seen = set()               # to avoid duplicates in output
    result = []
    for item in list1:         # O(n)
        if item in set2 and item not in seen:
            result.append(item)
            seen.add(item)
    return result


# Example input loop that normalizes whitespace and optionally lowercases input:
def collect_input(prompt="Enter an item (or type 'oneday' to finish): ", normalize_case=False):
    items = []
    while True:
        s = input(prompt).strip()
        if s.lower() == "oneday":
            break
        if normalize_case:
            s = s.lower()
        if s != "":
            items.append(s)
    return items


if __name__ == "__main__":
    index_1 = collect_input(normalize_case=False)
    print("List 1:", index_1)

    index_2 = collect_input(normalize_case=False)
    print("List 2:", index_2)

    # Use the fast set-based intersection
    result_fast = fast_common(index_1, index_2)
    print("Common elements (unique, order not guaranteed):", result_fast)

    # Use the ordered version if order matters
    result_ordered = ordered_common(index_1, index_2)
    print("Common elements (preserve order from list1):", result_ordered)

    # If you want a single message when there are no common elements:
    if not result_fast:
        print("No elements are common to both input lists.")

#   ====================================================================================================================
#   ====================================================================================================================


# Assignment 17 ( TRIAL ) :


'''
Challenge: Optimize the function to handle large input lists efficiently.

==============================
Description: Develop a function called find_common_elements that takes two lists
as input and returns a new list containing elements that are common to both input lists.
'''


def find_common_elements(list1, list2):
    return list((set(list1)) & set(list2))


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
    index_2.append(index_item_2)

print(index_2)


if len(index_2) > len(index_1) :
            for j in index_2:
                for i in index_1:
                    if not i.isalpha and i.is_integer and i.isdigit and j.isalpha and j.is_integer and j.isdigit:
                        print(" No elements are common to both input lists.")

if len(index_1) > len(index_2):
        for i in index_1:
            for j in index_2:
                if not i.isalpha and i.is_integer and i.isdigit and j.isalpha and j.is_integer and j.isdigit:
                    print(" No elements are common to both input lists.")


result = find_common_elements(index_1, index_2)
print(result)

# Efficient and clear implementations

def find_common_element(list1, list2):
    """
    Fastest approach for large lists.
    Returns a list of unique elements common to both lists (order not guaranteed).
    """
    return list(set(list1) & set(list2))


def ordered_common(list1, list2):
    """
    Preserve order from list1: return elements that appear in both lists,
    in the order they appear in list1, without duplicates.
    """
    set2 = set(list2)          # O(m)
    seen = set()               # to avoid duplicates in output
    result = []
    for item in list1:         # O(n)
        if item in set2 and item not in seen:
            result.append(item)
            seen.add(item)
    return result


# Example input loop that normalizes whitespace and optionally lowercases input:
def collect_input(prompt="Enter an item (or type 'oneday' to finish): ", normalize_case=False):
    items = []
    while True:
        s = input(prompt).strip()
        if s.lower() == "oneday":
            break
        if normalize_case:
            s = s.lower()
        if s != "":
            items.append(s)
    return items


if __name__ == "__main__":
    index_1 = collect_input(normalize_case=False)
    print("List 1:", index_1)

    index_2 = collect_input(normalize_case=False)
    print("List 2:", index_2)

    # Use the fast set-based intersection
    result_find = find_common_elements(index_1, index_2)
    print("Common elements (unique, order not guaranteed):", result_find)

    # Use the ordered version if order matters
    result_ordered = ordered_common(index_1, index_2)
    print("Common elements (preserve order from list1):", result_ordered)

    # If you want a single message when there are no common elements:
    if not result_find:
        print("No elements are common to both input lists.")

#   ====================================================================================================================
#   ====================================================================================================================



#   ====================================================================================================================
#   ====================================================================================================================



