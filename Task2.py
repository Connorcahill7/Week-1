"""
Portfolio Task - Week 1
By submitting this code you are declaring that all work in this file, other than any provided template code, was written and developed by you independently.
Name: Kieran Cahill 
"""

name = input("What is your name? ")
print(f"Welcome to LeedsBank's savings calculator {name}!")

# Ask the user to input an amount they want to save every month - this should be an integer.
# Validate that they have entered an integer.

while True:
    try:
        saving = int(input(" how much do you want to save each month? "))
        if saving < 0:
            print(" please enter a positive number ")
            continue
        break
    except :
        print(" thats not a valid number please try again. ")

# Calculate the total amount of money they will have saved by the end of the year (amount per month multiplied by 12).
# print this out for the user with a suitable message.

print(f" you will save {saving * 12} per year")


# Calculate the total amount of money including interest (0.8% of the final annual amount) they will have saved in a year.
# print this out in the format £X.XX (to two decimal places).

total = saving * 12
interest_total = total * 1.008
print(f"with interest you will save {interest_total:.2f}")
