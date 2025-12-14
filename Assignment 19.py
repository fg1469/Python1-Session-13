

'''
Challenge: Implement the sorting algorithm without using any built-in sorting functions.

====================================
Description: Develop a function called sort_list that takes a list of numbers as input and returns a new list containing
 the same elements sorted in ascending order.
'''


def sort_list(ascorder):
    number = len(ascorder)

    for x in range(number):
        for y in range(0, number - x - 1):

            if ascorder[y] > ascorder[y + 1]:
                ascorder[y], ascorder[y + 1] = ascorder[y + 1], ascorder[y]

    return ascorder

example_list = [102, 64, 36, 20, 15, 33, 6, 0, 8, 00]
ascending_order = sort_list(example_list)
print("Sorted List: ", ascending_order)
