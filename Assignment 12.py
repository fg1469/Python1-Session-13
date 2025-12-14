


'''
Challenge: Use nested loop structures to print the pattern efficiently and neatly. Allow the user to specify the character used for the pattern.

=========================================
Description: Develop a program that prompts the user to enter the number of rows for a pattern and then prints a pattern of asterisks (*) in the form of a right triangle.
'''

user_input = input("How many rows does your triangle have? :")
row = int(user_input)

user_input_2 = input("Specify the character you want to use: ")

row_0 = 1

for _ in range(row):
    if row >= 1:
        print(str(user_input_2)*row_0)
        row_0 = row_0 + 1
