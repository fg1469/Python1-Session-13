# This is a single line of comment
# Hello Everyone



''''
    'dfsfsfsfsf'
    'dffdfdfd'
fsfsfsfdfdfsfdfdfsfdfdfd
'''

# This is a variable. It must be created by being assigned a name via the '=' symbol
jlksdjflkjlksdjflk = 2
print(jlksdjflkjlksdjflk)
username = "[Enter Name]"
name = "David"
age = 100
old_username = username # I assigned my old username to a new variable
username = "DavidO" # The new assigned name is "Davido" for the current username

print(name)
print("Old username is: ", old_username)
print("Current Username is: ", username)

'''Incorrect syntax can cause code to crash: 1233rklfkjd (numbers-letters), ___lkdjflkdf (undercore-string), country-121 (string-dash-integer)'''

# Data Types
# this is how we assign string data types to a variable
string_example = "lkjdkfjldf31561651654"
# this is how we create an int
integer = 2131651
# this is how we create a float
float_num = 2.5
# boolean
boolean = True
# List
my_list = [10, -2.5, "Hello class", False, [1,2,3,4,5]]
print(my_list[1])
print(my_list[3])
# tuples
my_tuple = (10, -2.5, "Hello Class")
print(my_tuple[0])
# dictionaries
my_dictionary = {
    "age" : 100,
    "name" : "Adam",
    "location" : "USA"
    }

# Draft code - Assignment 13 :
print("Please enter your string:")
user_input = input("Enter your string: ")

# convert the input into a list
pal = str(user_input)
little = list(pal)

x = int((len(user_input) - 1))

for _ in little:
    if _ == str(little[x].isalnum()) :
        x= x - 1

        print("This string is a palindrome")

    elif len(list(pal))-1 != str(little[x].isalnum()) :
        print("This is not a palindrome")

#


# ====================================
# Draft code - Assignment 16 :
'''
Challenge: Optimize the function to handle large input numbers efficiently.

=====================================================
Description: Develop a function called is_prime that takes a positive integer as input and returns True if it is a prime number, and False otherwise.

'''
# ====================================
# Draft code - Assignment 16 :


print("Is positive integer a prime number?: ")
number=input("Enter a number: ")


def is_prime():
    if float(number) < 0 or number.isalnum():
        print("Function particularly takes positive integers .")
    while i != 1 or i != number:
        revenant = float((number) / i )

        for i in range(float(number)):
            if (revenant % 1) == 0:
                print("True")
            else:
                print("False")





# ====================================


