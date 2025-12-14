


'''
Challenge: Handle negative exponents efficiently.

====================================
Description: Develop a function named power that takes two integers, base and exponent, as input and returns base raised to the power of exponent.

'''

#Challenege:
def power(base, exponent):
    if exponent < 0:
        base = 1 / base
        exponent = -exponent

    result = 1

    for _ in range(exponent):
        result *= base

    return result
print(power(5, 2))
# ====================================

def power(base, exponent):
    return base ** exponent

def power1(base, exponent):
    return pow(base, exponent)

print("This is the manual execution:")
print("Power: ", power(2, 3))
print("Power: " , power(20,3))

print("This is the pre-built execution:")
print("Power1: ", power1(2, 3))
print("Power1: ", power1(20, 3))
