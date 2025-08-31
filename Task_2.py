# The program that converts inches to centimeters until the user inputs a negative value.

while True:

# Ask a user to input a value in inches
    inches = float(input("Enter value in inches (Negative to quit): "))

# Check whether the input is negative, if so break the loop to end the program
    if inches < 0:
        print("Negative value entered. Program Ended.")
        break

# Convert inches to centimeters
centimeters = inches * 2.54

# Result output
print(f"{inches} inches is equals to {centimeters} centimeters. \n")