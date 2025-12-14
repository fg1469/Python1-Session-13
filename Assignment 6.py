print("Hello Class")

'''
Challenge: Allow the user to choose from multiple currency pairs and implement appropriate error handling for invalid currency inputs.

==============================================
Input: Ask the user to enter an amount in one currency (e.g., USD).
Processing: Convert the amount to another currency (e.g., EUR) using a fixed exchange rate.
Output: Display the converted amount in the target currency.
'''

# The input section solution is below

currency_usd = float(input("Enter the amount in currency (USD) : "))

# Calculate  the amount to another currency (EUR) using a fixed exchange rate. | Processing below
currency_euro =  currency_usd / 1.16

# Output below
print("The converted amount in the target currency is:", currency_euro)