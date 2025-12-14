


'''
Challenge: Optimize the function to handle large input numbers efficiently.

=====================================================
Description: Develop a function called is_prime that takes a positive integer as input and returns True if it is a prime number, and False otherwise.

'''

# ====================================

print("Is positive integer a prime number?: ")
number = input("Enter a number: ")

def is_prime(n):
    # validate input
    if not n.isdigit() or int(n) < 1:
        print("Function particularly takes positive integers.")
        return

    n = int(n)

    if n < 2:
        print("False")
        return

    i = 2
    while i * i <= n:
        if n % i == 0:
            print("False")
            return
        i = i + 1

    print("True")


# call / run the 'function'
is_prime(number)