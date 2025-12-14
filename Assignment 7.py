


'''
Challenge: Handle cases where the user enters non-numeric input for the year and provide appropriate error messages.

===============================================
Input: Prompt the user to enter a year.
Processing: Determine whether the entered year is a leap year or not. A leap year is divisible by 4 but not by 100 unless it is also divisible by 400.
Output: Display whether the entered year is a leap year or not.
'''
from unicodedata import digit

# Ask the user to enter a year
year_input = input("Please enter a year: ")

if year_input.isnumeric():
    y = int(year_input)

    quotient_a = y / 4
    quotient_c = y / 100
    quotient_b = y / 400


    def has_decimals(quotient_c):
        return quotient_c % 1 != 0

    # check if the user entered a year divisible by '4' and '400'.
    if quotient_a.is_integer() and quotient_b.is_integer():
        print("Year is a leap year.")
    elif quotient_b.is_integer():
        print("Year is a leap year.")

    elif quotient_b.is_integer() and has_decimals != 0:
        print("Year is a leap year .")
    else:
        print("Year is not.")


elif year_input.isalpha() or year_input.isalnum():
            print("Error: The input is non-numeric")



