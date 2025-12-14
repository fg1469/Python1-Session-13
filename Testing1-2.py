def greet():
    print("Hello class, hopefully you can enjoy this session today")
    print("End of Execution")

def hello():
    print("It's just a hello function simple!")

greet()

print("Outside of Function")

hello()
def multiply(number1, number2):
    results = number1 + number2
    return results
    print(results)

print("The stored number is: ", multiply(10,250))

def power(base, exponent):

    result = 1

    for _ in range(exponent):
        result *= base

    return result

print(power(-4, -3))
