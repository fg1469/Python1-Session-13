'''

Challenge: Implement error handling to ensure that the length and width entered by the user are positive numbers.

=============================
Input: Ask the user to enter the length and width of a rectangle.
Processing: Calculate the area of the rectangle using the formula: Area = Length * Width.
Output: Display the calculated area of the rectangle.

'''

##################
# Input
####################


# Prompt the user to enter the length
length = float(input("Enter the length of the rectangle: "))


# Ask the user to enter the width
width = float(input("Enter the width of the rectangle: "))


##################
# Input
####################

# calculate the area of the rectangle
area = ( float(length) * width )


###############
# OUTPUT
#############

print(f"The calculated area of the rectangle is: {area} units.")
