'''
Challenge: Use a loop structure to compare characters from both ends of the string to determine whether it is a palindrome.

===================================
Description: Write a program that prompts the user to enter a string and then checks whether it is a palindrome. A palindrome is a word, phrase, number, or other sequence of characters that reads the same forward and backward.
'''
# ✅ Clean Improved Version (Fixing Your Code)

print("Please enter your string:")
user_input = input("Enter your string: ")
# convert input to list
chars = list(user_input)

is_palindrome = True
charcount = len(chars)

# loop only through half
for i in range(charcount // 2):
    if chars[i] != chars[charcount - 1 - i]:
        is_palindrome = False
        break

if is_palindrome:
    print("This string is a palindrome.")
else:
    print("This is not a palindrome.")



# ✅ Example Version That Clearly Demonstrates the Loop Logic
text = input("Enter a string: ")

left = 0
right = len(text) - 1

tf_palindrome = True

# Compare characters from both ends
while left < right:
    if text[left] != text[right]:
        tf_palindrome = False
        break

    left = left + 1
    right = right - 1

if tf_palindrome:
    print("It is a palindrome.")
else:
    print("Not a palindrome.")







