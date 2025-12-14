
'''Challenge: Implement error handling to ensure that the user enters a positive integer for the age.

==================================
Input: Prompt the user to enter their age.
Processing: Classify the age into different categories:
Under 18: Minor
18-65: Adult
Above 65: Senior citizen
Output: Display the category based on the entered age.'''

# Ask the user to enter their age
age_input = input("Enter your age: ")

# check if the input is the number and not an empty string
if age_input.isdigit():
    age = int(age_input)

    if age > 0:

        # check the classifications
        if age < 18:
            print("Minor")
        elif 18 <= age <= 65:
            print("Adult")
        else:
            print("Senior Citizen")
    else:
        print("Error: Age must be positive integer")
else:
    print("Error: Invalid Input! Please enter a positive integer")

number = 10

if number > 0:
    print("The number is positive")
else:
    print("The number is negative.")

name = " Lizza "

if name == " Liza ":
    print("Hello,", name)

else:
    print("Hello,", name)
    print("Couldn't find the name")

number = 8

if number > 0:
    print("Positive")
elif number < 0:
    print("Negative")
else:
    print("Zero")

number = -10
if number > 0:
    print("Positive")
elif number == 0:
    print("Zero")
else:
    print("Negative")

age = 45


if age > 12 and age < 65:
    print("You get a free entry")
else:
    print("You will have to pay")

    age = 10


if age > 12 or age < 65:
    print("You get a free entry")
else:
    print("You will have to pay")


def greet():
    print("Hello class, hopefully you can enjoy this session today")
    print("End of Execution")

def hello():
    print("It's just a hello function simple!")


